"""Cue-anchored Scene base, shared by the scenes.

`fan_short.py` hardcodes its anchors as floats, which was fine for one video that
was never re-narrated. It is not fine here: this video exists because the first
16:9 cut had a factual error baked into it, and fixing that meant regenerating the
TTS, which moved every timestamp. So anchors are **cue indices** - `play_cue(12,
...)` - resolved against the SRT at render time. Regenerate the narration and the
scene follows it instead of silently desyncing.

The trap this whole scheme exists to avoid: sequential `self.wait()` calls
accumulate padding, and the visuals drift out of sync with the narration - 16 s of
drift by the end, in the first attempt at the Short.

The trap *inside* the scheme: `at()` silently does nothing when the clock is
already past the mark. Fading something at the end of its own beat pushes the
clock past the next beat's first cue and desyncs everything after it, with no
error anywhere. `assert_monotone()` is what catches that.
"""
import pathlib
import re

from manim import Scene

CUE_RE = re.compile(
    r"(\d+)\s*\n(\d\d):(\d\d):(\d\d),(\d\d\d)\s*-->\s*(\d\d):(\d\d):(\d\d),(\d\d\d)\s*\n(.*)")


def read_cues(path):
    """[(start_s, end_s, text)] from an SRT, in file order."""
    def sec(h, m, s, ms):
        return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000

    out = []
    for m in CUE_RE.finditer(pathlib.Path(path).read_text("utf-8")):
        g = m.groups()
        out.append((sec(*g[1:5]), sec(*g[5:9]), g[9].strip()))
    if not out:
        raise ValueError(f"no cues parsed from {path}")
    return out


class CueScene(Scene):
    """Scene whose animations are anchored to subtitle cue times.

    Subclasses set `SRT` to a path. Cue numbers are 1-based, exactly as they
    appear in the file, so a mark in the code can be found in the cue sheet.
    """

    SRT = None

    def setup(self):
        self.t = 0.0
        self.cues = read_cues(self.SRT)

    # ---------- cue lookup ----------
    def cue(self, n):
        return self.cues[n - 1][0]

    def cue_end(self, n):
        return self.cues[n - 1][1]

    def narration_end(self):
        """NOT `duration` - Manim's Scene assigns self.duration a float while
        rendering, which shadows a method of that name and fails with
        "'float' object is not callable" only once the render starts."""
        return self.cues[-1][1]

    # ---------- absolute-time primitives ----------
    def wait_t(self, d):
        if d > 1e-3:
            self.wait(d)
            self.t += d

    def at(self, mark):
        self.wait_t(mark - self.t)

    def play_t(self, *anims, run_time=1.0, **kw):
        self.play(*anims, run_time=run_time, **kw)
        self.t += run_time

    def play_at(self, mark, *anims, run_time=1.0, **kw):
        self.at(mark)
        self.play_t(*anims, run_time=run_time, **kw)

    # ---------- cue-indexed forms, the ones scenes should use ----------
    def at_cue(self, n):
        self.at(self.cue(n))

    def play_cue(self, n, *anims, **kw):
        self.play_at(self.cue(n), *anims, **kw)

    def clear_cue(self, n, *mobs, run_time=0.4):
        flat = [m for m in mobs if m is not None]
        if flat:
            from manim import FadeOut
            self.play_cue(n, *[FadeOut(m) for m in flat], run_time=run_time)


def assert_monotone(scene_file, srt, first_method_prefix="b"):
    """Cue anchors must be non-decreasing, or `at()` silently swallows the late ones.

    Beat methods are read in source order because that is also their play order.
    `construct()` is skipped: its trailing at_cue(last) would look like a jump back.
    """
    cues = read_cues(srt)
    src = pathlib.Path(scene_file).read_text("utf-8")
    marks = []
    for beat in re.split(rf"\n    def (?={first_method_prefix}\d+_)", src)[1:]:
        for n in re.findall(r"self\.(?:play_cue|clear_cue|at_cue)\((\d+)", beat):
            i = int(n)
            if not 1 <= i <= len(cues):
                raise AssertionError(f"cue {i} does not exist ({len(cues)} cues)")
            marks.append((i, cues[i - 1][0]))
    bad = [(a, b) for a, b in zip(marks, marks[1:]) if b[1] < a[1]]
    assert not bad, f"cue anchors go backwards: {bad}"
    assert marks, "no cue anchors found - check the method prefix"
    return marks
