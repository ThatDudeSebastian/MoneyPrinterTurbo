"""SRT cue parsing and the anchor-order check - stdlib only, no Manim.

Split out of kit.py so the checks that need no renderer (cue sheets well formed,
anchors non-decreasing) run in CI and in tests without a Manim install.
kit.py re-exports both names, so existing `from kit import ...` keeps working.
"""
import pathlib
import re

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
