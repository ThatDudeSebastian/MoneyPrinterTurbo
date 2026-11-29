# Playbook: making a technical explainer video in this repo

Written after building three versions of the fan/convection video. Every rule
here came from a bug that actually shipped and had to be found by looking at
frames — not from theory. Sections 1-9 are how to build one, section 10 is
how to publish it. Read this before starting the next one.

---

## 1. Which tool does what

MoneyPrinterTurbo is built to assemble **interchangeable stock b-roll**. That
model is actively destructive for technical animation:

- `app/services/video.py:148` shuffles the material list at random.
- `app/services/video.py:545` chops every clip to `max_clip_duration`.

A diagram that has to appear at 26.7 s and stay for 8 s cannot survive that. So
split the job:

| Stage | Tool | Why |
|---|---|---|
| Script, TTS, SRT cues | MoneyPrinterTurbo | Its LLM + Edge TTS + subtitle timing is genuinely good |
| Visuals | Manim (own venv) | Parametric, deterministic, formula-native |
| Mux, BGM, loudness | ffmpeg directly | Full control over what lands in the file |

### The order, end to end

```
idea
 └─ script + TTS + SRT cues            MoneyPrinterTurbo
     └─ REVIEW THE SCRIPT              review.py  <- before you animate anything
         └─ Manim scene anchored to the cues
             └─ python fan_short.py    geometry + cue monotonicity
                 └─ still preview loop manim -s, seconds per iteration
                     └─ ONE full render
                         └─ mux.sh     narration, loudness, no unlicensed bed
                             └─ frame grid from the MUXED file, viewed
                                 └─ build_thumbs.sh
                                     └─ reports/upload/ + UPLOAD.md
```

Review before animating, not after. Every beat is anchored to a cue time, so
changing one spoken word means re-running the TTS, which changes every timestamp,
which re-anchors all ~50 marks. A script defect caught after the render is a
rebuild; caught before, it is an edit.

### Review the script before you animate it

```sh
make review                     # or, from fanvideo/:
python review.py 3_narration.srt fan_short.py ../reports/upload/UPLOAD.md
python review.py 3_narration.srt fan_short.py --strict     # exit 1 on any error
```

Sends the spoken narration, every on-screen LaTeX string, and the published
description to Gemini and asks for defects only: arithmetic that does not check
out, units that do not balance, claims true only under an unstated condition.

Two rules keep it worth running, and both are in the prompt:

- **Every numeric flag must carry its recomputation.** An LLM saying "this is
  wrong" without the arithmetic is noise you cannot act on.
- **An empty findings list is a valid answer.** A reviewer that must find
  something always finds something.

It earned itself on the first run: *"part of that current becomes heat"* - current
is conserved, **power** is dissipated. Real, and unfixable after the fact without
redoing the TTS and re-anchoring every cue. Model and key come from
`config.toml`, so it follows whatever the repo is pointed at.

Its blind spot is what it cannot see: it reads the words and the LaTeX, never the
picture. A correct equation placed on the wrong beat still needs your eyes.

**Run it on the back catalogue too, not just the next script.** Pointed at the
long-form's narration it found a claim that was simply false - 67 W of
evaporative cooling asserted to be *more than* resting skin heat loss, when it is
about 80 % of it. That video was finished, thumbnailed and one click from public.

That one also shows why the gate goes before the render and not after. The claim
was burned into the picture as a caption, not only spoken, so no audio edit could
remove it - and the 16:9 scene file had been lost, so there was nothing to
re-render. A script defect caught before animating is one line; caught after, it
can cost the whole video.

Manim needs its **own** venv (`uv venv .mvenv && uv pip install manim`) plus a
LaTeX install. Do not add it to the project venv — it drags in a large tree and
would pollute the lockfile.

---

## 2. Manim traps that cost real time

### Vertical frames collapse unless you pin both dimensions

Manim keeps `frame_width` fixed and *grows* `frame_height` for a tall aspect. An
8-unit layout ends up squeezed into a band in the middle of a 25-unit frame.

```python
config.frame_height = 8.0
config.frame_width  = 4.5   # 9:16
```

### `move_to()` and `.get_center()` use the BOUNDING BOX, not the axis

This one shipped as a visible bug **twice** — a wobbling fan hub, then three
"symmetric" current arrows that were visibly lopsided.

- A fan with a stand has a bounding box centred *below* the hub, so `move_to`
  puts the box on the mark and leaves the hub somewhere else.
- Three arcs at 0°/120°/240° have a bounding box that is not centred on them, so
  `move_to` slides all three off-axis.
- A 5-blade assembly is 5-fold symmetric, which does **not** imply a centred
  bounding box.

**Rule:** build about `ORIGIN`, then `.shift(center)`. Pass rotation axes around
as explicit coordinates. Use `arc_center=` on arcs. Never let a pivot come from
`.get_center()`.

### Never recompute a pivot inside an updater

```python
# WRONG: a concurrent FadeIn(scale=...) moves the hub every frame, so the
# blades rotate about a moving point and walk off-axis permanently.
blades.add_updater(lambda m, dt: m.rotate(-dt*s, about_point=hub.get_center()))

# RIGHT: fixed coordinate, captured once.
blades.add_updater(lambda m, dt: m.rotate(-dt*s, about_point=axis))
```

Also: **do not scale a group while something inside it is spinning.** Use a plain
`FadeIn`, not `FadeIn(mob, scale=0.85)`.

### Never `ReplacementTransform` between two `Text` objects

It interpolates *glyph outlines*, so one word melts through several frames of
letter-shaped nonsense before becoming the next. It reads as AI-generated. Use a
crossfade:

```python
def swap(a, b, shift=0.08):
    return AnimationGroup(FadeOut(a, shift=UP*shift), FadeIn(b, shift=UP*shift))
```

`Write()` is fine on `MathTex` (drawing an equation looks deliberate) and wrong
on a headline (drawing letters stroke by stroke looks cheap). Fade headlines in.

### Nothing static in a moving assembly

The motor cross-section had a bare `Dot` for a shaft, and the rotor's updater was
cleared at 11.29 s - six seconds before its beat ended. Both read as broken: a
frozen rotor under a caption about dissipating heat looks like the render hung.

- Give a moving assembly at least **two** things turning at **different** rates.
  One rate reads as a spinning picture; two read as a mechanism. A ball cage
  orbits at half shaft speed for equal race radii - use the real ratio, it costs
  nothing and it is what sells the part.
- A rotationally symmetric part carries **no** sense of direction. Ten identical
  rotor bars at 2.4 rad/s repeat visually every 0.26 s and read as jitter. One
  bar in an accent colour fixes it.
- Stop updaters at the **beat boundary**, immediately before the fade - never
  mid-beat.

### Legibility beats realism at 1080 wide

First bearing: 8 balls, correct proportions, packed tight against the outer race.
At full resolution they smeared into one grey ring, and the keyway - a thin line
through the centre - vanished into the dark fill.

Second: 6 fat balls with daylight between them, an `Annulus` in the background
colour so they sit on their own ground instead of on the rotor fill, and the
keyway as a solid block **on the inner-race rim**. A mark at the rim is readable
when it moves; a spoke through the centre is not.

Under ~150 px, cut element count and raise contrast until it reads. Nobody counts
the balls.

### Ramp rates with a ValueTracker

An updater with a hard-coded speed can only be on or off, and toggling it
mid-beat is what produced the frozen rotor. One tracker drives every rate:

```python
omega = ValueTracker(0.0)                     # attach at 0: nothing moves yet
rotor.add_updater(lambda m, dt: m.rotate(-dt * omega.get_value(), about_point=C))
balls.add_updater(lambda m, dt: m.rotate(-dt * omega.get_value() * 0.5, about_point=C))
...
self.play_at(8.20, omega.animate.set_value(2.4), run_time=1.6,
             rate_func=rate_functions.ease_out_sine)
```

Attaching at `omega=0` also satisfies the "never scale a group while something
inside it spins" rule for free - the `FadeIn(scale=...)` finishes before the ramp.

### Render at 60 fps

30 fps looks visibly steppy on rotating geometry. `--fps 60`.

### Iterate on a still, not on a render

The biggest time saver found so far. A full 88 s render at 60 fps is ~3 minutes;
a single frame is ~10 seconds:

```sh
python -m manim render -r 1080,1920 -s --disable_caching -o preview preview.py MotorPreview
```

Write the preview scene so it **imports the real primitives** from the scene file
- never a copy, or you tune a shape that is not the one that ships. Get the
geometry right on stills, then do exactly one full render.

---

## 3. Timing: anchor everything to subtitle cues

Sequential `self.wait()` calls accumulate padding, and the visuals drift out of
sync with the narration — 16 s of drift by the end, in the first attempt.

```python
def play_at(self, mark, *anims, run_time=1.0, **kw):
    self.at(mark)                 # wait until the absolute cue time
    self.play_t(*anims, run_time=run_time, **kw)
```

Read the cue times straight out of `subtitle.srt` and anchor each beat to one.

**The trap in this scheme:** fading something at the *end* of its own beat pushes
the internal clock past the next beat's first cue, and `at()` silently does
nothing when it is already late — desyncing everything after it. When an element
must outlive its beat (an equation held longer), stash it on `self` and fade it
**inside the following beat**, at a mark that fits between two of that beat's own
anchors.

Verify with a script: extract every `play_at`/`clear_at` mark and assert the list
is non-decreasing.

---

## 4. Layout for 9:16

Fixed bands, so nothing can collide by accident:

```python
TITLE_Y = 3.30    # headline
CARD_Y  = 1.20    # diagram or photo
FORM_Y  = -1.05   # formula
CAP_Y   = -2.05   # one-line caption
SUB_TOP = -2.60   # keep clear if burning in captions
SAFE_W  = 3.95    # nothing wider
```

Route **every** text object through a width clamp — text silently runs off the
frame edge otherwise, and 12 elements did:

```python
def fit(mob, w=SAFE_W):
    if mob.width > w:
        mob.scale_to_fit_width(w)
    return mob
```

Compose rows with `VGroup(...).arrange(RIGHT)` rather than hand-placed `x`
coordinates. `"50 W in"` and `"50 W heat"` at fixed x collided with their own
arrow; arranged, they cannot.

**Hold equations at least ~3.5 s.** 1.2 s is unreadable. Assume the viewer has
never seen the symbol before.

### Never hand-place a y coordinate

Two elements at fixed `y` will eventually collide. This shipped five times in the
video, then twice more in the thumbnails, where heat wiggles at a fixed `y` ran
straight through a headline in one crop and off the frame edge in the other.

Anchor to another element's box - `next_to`, `to_edge`, `arrange`. When a
position genuinely has to be computed, solve it from the neighbours rather than
typing a number:

```python
lo = eq.get_top()[1] + 0.28 + 1.5 * R       # fan_unit spans [c - 1.5R, c + R]
hi = claim.get_bottom()[1] - 0.20 - wig_h - R
fan = _fan(R, [0, (lo + hi) / 2, 0])
```

Then leave the check behind. Fifteen lines catch the whole class:

```python
for i, a in enumerate(parts):
    for b in parts[i + 1:]:
        ox = min(a.get_right()[0], b.get_right()[0]) - max(a.get_left()[0], b.get_left()[0])
        oy = min(a.get_top()[1],   b.get_top()[1])   - max(a.get_bottom()[1], b.get_bottom()[1])
        assert ox < margin or oy < margin, "collision"
```

### Do not name a Scene method `duration`

Manim's `Scene` assigns `self.duration` a float while rendering, which shadows a
method of that name. Every static check passes and it dies with `'float' object
is not callable` only once frames start - after the LaTeX warm-up, so you wait for
it. `narration_end()` in `kit.py` is that name renamed.

### `config` is global and applied at import

There is a second, nastier version of this since the layout moved to CCDS: the
module's own paths live in `fanvideo/config.py`, and `from manim import *`
binds `config` to Manim's settings object. **Import names, never the module** -
`import config` shadows Manim's and `config.frame_width = 4.5` then silently
writes to the wrong object.

`fan_short.py` pins `config.frame_width = 4.5` at module level. Import it from a
16:9 scene and that pin follows, squashing the frame. `-r` is already parsed into
`config` by the time your module is imported, so derive the frame from the pixel
aspect instead of hard-coding it:

```python
config.frame_height = 8.0
config.frame_width = 8.0 * config.pixel_width / config.pixel_height
```

---

## 5. Captions

Two text layers saying the same thing is the default failure mode: the scene
draws its own terse labels ("but copper resists") *and* the full 42-cue narration
gets burned in underneath. It looks cluttered and flickers.

Pick one:

- **Scene labels only** (what the fan video ships with) — cleanest, but a muted
  viewer loses the numbers.
- **Scene labels + ~12 long-held cues** (4–10 s each, condensed prose, not the
  transcript). Kept at `data/raw/3_captions-12.srt` as a starting point.

If burning in with libass:

- The ASS canvas for an SRT is **384×288**, so `FontSize` is in those units —
  multiply by ~6.67 for a 1920-tall frame. `FontSize=11` ≈ 73 px.
- `MarginV` is in the same units. `MarginV=14` ≈ 93 px from the bottom.
- **Do not set `WrapStyle=2`** — it disables auto-wrap and long lines run off
  both edges. Write one line per cue and let libass wrap it.
- Use plain ASCII prose. `Δ`, `ṁ`, `½` are a font-coverage gamble; the real
  symbols are already on screen in LaTeX anyway.

---

## 6. Audio

Edge TTS returns **mono 24 kHz** and mixes quiet (−9 dB peak). Normalise:

```
amix=inputs=2:duration=first,aresample=44100,loudnorm=I=-14:TP=-1.5:LRA=11
-c:a aac -b:a 192k -ar 44100 -ac 2
```

−14 LUFS is the YouTube target. A BGM bed, *if* you use one at all, sits under
the narration at `volume=0.09` without fighting it - but read the next rule
first, because the default is no bed.

### Do not ship a bed you cannot license

`resource/songs/output*.mp3` ship with MoneyPrinterTurbo with **no metadata and
no license file anywhere in `resource/`**. Provenance is uncheckable, and a
Content ID match takes 100 % of that video's revenue automatically. `mux.sh`
therefore defaults to **no BGM**. In order of preference:

1. **No music.** Measure before assuming you need it - if the narration has no
   real gaps, a bed fills nothing and is pure risk:
   ```sh
   ffmpeg -i out.mp4 -af silencedetect=noise=-50dB:d=0.5 -f null -
   ```
   The fan Short: zero gaps over 0.5 s, 37 gaps of 0.3-0.5 s (breaths). No music.
2. **YouTube Audio Library** (Studio -> Audio library). Free, claim-free by
   definition, needs a sign-in but **not** a subscription. "Creator Music" is a
   separate paid marketplace - different thing, easy to confuse.
3. Everything else carries real claim risk. Kevin MacLeod / Incompetech tracks
   are registered in Content ID by his distributor and get claimed even with
   correct CC-BY attribution; for public-domain classical the composition is free
   but the *recording* usually is not.

### Verify loudness, do not assume it

```sh
ffmpeg -i out.mp4 -af ebur128 -f null -      # want I close to -14 LUFS
```

---

## 7. Verify by looking at frames — every time

This is the single highest-value habit here. It caught, in order: 4 black
frames, 16 s of drift, the collapsed vertical frame, 12 clipped text elements, 5
animation collisions, captions overflowing the frame, and both off-axis geometry
bugs. None were visible in the render logs, which all reported success.

```sh
for t in 1.5 13.0 22.0 31.5 ...; do
  ffmpeg -v error -ss $t -i out.mp4 -vframes 1 -vf scale=270:480 f_$n.png -y
done
ffmpeg -i "f_%02d.png" -filter_complex "tile=4x3:padding=3" grid.png -y
```

Then **actually open the grid.**

Five rules learned the hard way:

1. **Sample the muxed file, not just the render.** The caption overflow existed
   only after mux and was invisible in the Manim output.
2. **Leave a runnable geometry check.** `python fan_short.py` spins the blades
   through all frames and asserts the axis never moves. Tolerances matter: a
   5-fold shape's bounding box is genuinely off-centre, and Manim draws arcs as
   Béziers whose control points sit ~4e-4 outside the true circle. Assert
   against `1e-3`, not `0`, or the check fails on correct geometry.
3. **Hunt dead frames with `blackdetect`, then confirm with your eyes.**

```sh
ffmpeg -i out.mp4 -vf "blackdetect=d=0.25:pic_th=0.98:pix_th=0.10" -an -f null -
```

The 16:9 rebuild had four: 1.6 s, 3.9 s, 2.3 s and one cue showing nothing but a
bare hatch line. All one bug - a beat cleared on cue N while the next beat opened
on cue N+1, so the whole of cue N played over an empty frame. **Clear on the cue
the next beat opens on, not the one before it**; the outgoing fade and the
incoming one overlap and the gap disappears.

`blackdetect` over-reports on a dark palette: at `pic_th=0.98` a frame carrying
only a title and a formula still counts as black, and it claimed 22 s when 9 s
was real. Use it to find candidates, then pull those frames and look. Never
delete a beat on the filter's word alone.

4. **Crop full-res on whatever changed.** A 270 px grid tile shows *that* an
   element is present and tells you nothing about whether it reads. The reworked
   bearing looked fine in the grid and was indistinct mush at full size. Pull a
   `crop=560:560:x:y` of the changed region every time.
5. **`ffprobe` the output; do not trust the exit path.** One mux printed a
   complete x264 stats block and then `Conversion failed!`; an identical rerun
   was clean and never reproduced it. Unexplained. Probe duration, dimensions and
   stream codecs after every mux.

---

## 8. Config and environment gotchas

| Symptom | Cause | Fix |
|---|---|---|
| `edge_tts stream timed out after 30s` | Default too short for long scripts | `edge_tts_timeout = 180` under `[app]` |
| "failed to synthesize audio" | `-V2` voice suffix routes to **paid** Azure Speech (`voice.py:295`) | Drop the `-V2` |
| `429 RESOURCE_EXHAUSTED`, `limit: 0` | Gemini free tier grants zero Pro quota. A consumer Google AI Pro subscription gives **no** API quota | Use a flash model |
| `gemini-2.5-*` returns 404 | "No longer available to new users" | Use a current flash model |
| ffmpeg `drawtext` segfaults | No fontconfig on this machine | Don't use `drawtext`; encode info in filenames |
| ffmpeg glob input fails | `libavformat` built without globbing | Number files `%02d` |
| "Padded dimensions cannot be smaller" | `pad` before scaling | `scale=W:H:force_original_aspect_ratio=decrease` first |
| Pexels returns wrong subject | Top hit for a query drifts, and `alt` lies by omission | List candidates, **look at them**, pin the id |
| A script that `cd`s breaks on relative args | `mux.sh` resolved `$1` after `cd "$HERE"` | Resolve every path argument to absolute **before** the `cd` |
| Importing a scene changes your frame | `config.frame_*` is global and applied at import | Derive from `config.pixel_width/pixel_height` |

**Stock photos:** list candidates before downloading any - `id`, dimensions and
`alt` for several queries at once - then **look at the shortlist**, then pin the
winning id in `get_cards.py`. `alt` lies by omission: `"man sweating face heat"`
returned a genuinely sweating man with no fan anywhere in the frame, and it
shipped. Queries drift; ids do not.

**Interpreters:** the Makefile picks `.venv`/`.mvenv` with `bin/` or `Scripts/`
per platform. It used to hardcode `Scripts/python.exe`, so nothing ran outside
Windows. Override with `make check MPY=...` rather than editing the file.

**Disk:** `C:` runs near full. A mux already died once with `ENOSPC` mid-write.
Check free space before a long render.

**Secrets:** `config.toml` and `gemini_api_key` are gitignored and must stay so.
Never print them.

---

## 9. Pre-ship checklist

- [ ] `make inputs` passes, and the narration + master are committed to LFS
- [ ] `python -m pytest tests -q` passes (cue sheets, anchors, cards)
- [ ] `review.py` clean, or every finding triaged in writing
- [ ] Cue anchors extracted and non-decreasing (`python fan_short.py` asserts it)
- [ ] Geometry self-check passes
- [ ] Frame grid pulled from the **muxed** file and actually viewed
- [ ] No text crosses `SAFE_W` or the caption safe zone
- [ ] No two elements share a band at the same time
- [ ] Every equation on screen ≥ 3.5 s
- [ ] 60 fps, 1080×1920, `yuv420p`
- [ ] Audio stereo 44.1 kHz, ≈ −14 LUFS
- [ ] Duration matches the narration (± 0.5 s)
- [ ] Layout collision check passes - nothing overlaps, nothing off-frame
- [ ] Full-res crop of every element that changed, actually viewed
- [ ] No audio bed whose licence you can name? Then no audio bed
- [ ] Caption `.srt` exists and matches the final cut
- [ ] Thumbnail rendered for every aspect you will upload

---

## 10. Publishing

Per-video copy - title, description, chapters - lives in
`videos/reports/upload/UPLOAD.md` next to the files it describes. This section
is the part that does not change.

### Build an upload folder first

Never upload from scattered paths. One folder, everything final, nothing
generated at upload time:

```
videos/reports/upload/
├─ <short>.mp4   <short>_captions_en.srt   thumbnail_9x16.png
├─ <long>.mp4    <long>_captions_en.srt    thumbnail_16x9.png
└─ UPLOAD.md     title, description, chapters, every field setting
```

`make upload` assembles it from `data/processed/`, `data/raw/` and
`reports/figures/`, so it is never hand-copied and never stale.

Thumbnails get built from the scene's **own primitives** (`thumbnail.py` imports
from `fan_short`), so they match the video instead of looking bolted on. Two
crops: the Shorts shelf shows portrait, long-form shows 16:9.

### Upload checklist

```
[ ] Title                  one claim, not a summary of the description
[ ] Description            first 2 lines carry it; the rest is indexed, not read
[ ] Thumbnail              right aspect for the format
[ ] Subtitles              upload the .srt - nothing is burned into the picture
[ ] Audience               Not made for kids        <- blocks publish if unset
[ ] Age restriction        No
[ ] Paid promotion         No
[ ] Altered content        No for a generic TTS narrator; the rule targets
                           realistic depictions or voices of real people
[ ] Language               English
[ ] Caption certification  has not aired on TV
[ ] License                Standard YouTube License
[ ] Embedding / remixing   allow
[ ] Category               Education
[ ] Checks step            a Content ID claim surfaces here - never publish over one
[ ] Visibility             Public, or schedule a weekday 17:00-20:00 local
```

After publishing: confirm Studio -> Content -> **Restrictions** reads "None", and
pin a comment on the Short linking the long-form. Shorts descriptions are
collapsed and barely clicked; a pinned comment is the funnel that works.

### Chapters

Long-form only - they do not render on Shorts. First one must be `00:00` and you
need at least three. **Derive them from that cut's own SRT.** Reusing the Short's
timestamps puts every marker in the wrong place; the two cuts are paced
differently even when the script is the same.

### How the money actually works

Paid per **ad impression** (CPM) - not per click, and not per view. A view with
no ad served earns nothing.

| | Long-form | Shorts |
|---|---|---|
| Model | ads on your video | pooled monthly Shorts ad revenue |
| Your cut | 55 % | 45 % of your share of the pool, after music licensing is deducted from it |
| Realistic RPM | EUR 2-10 in this niche | EUR 0.02-0.10 per 1000 views |

So 1 M Shorts views is EUR 20-100. The Short is discovery; the long-form is the
asset. Post both, pin the link, and do not chase Shorts revenue directly.

```
YPP full (ads)     1,000 subs + (4,000 public watch-h /12 mo  OR  10 M Shorts views /90 d)
YPP fan-funding      500 subs + 3 uploads /90 d + (3,000 watch-h  OR  3 M Shorts views)
                     └─ Super Thanks + memberships only, no ad share
AdSense pays out   at EUR 70 for a EUR account
```

The Audio Library is free and needs only a sign-in - it is **not** behind a
subscription. See section 6 before adding music to anything.

### One warning specific to this repo

YouTube's inauthentic-content policy, tightened July 2025, demonetizes
mass-produced and repetitive content. A hand-built Manim explainer is fine.
`1_fan-stock-footage_16x9.mp4`-style output - shuffled Pexels b-roll plus TTS,
MoneyPrinterTurbo end to end - is close to the exact thing that policy names.
That is the strongest argument in this repo for the tool split in section 1.
