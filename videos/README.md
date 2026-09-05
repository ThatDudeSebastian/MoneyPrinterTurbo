# Videos — "why a fan heats the room"

**Making another one? Read [docs/PLAYBOOK.md](docs/PLAYBOOK.md) first** — the
pipeline, and every trap that cost real time here.

Laid out per [Cookiecutter Data Science](https://cookiecutter-data-science.drivendata.org/),
scoped to this folder — the rest of the repo is MoneyPrinterTurbo's and is left
alone so upstream still merges.

```
videos/
├── Makefile                  check → review → render → mux → thumbs → upload
├── data/
│   ├── external/cards/       Pexels stock photos (third party, refetchable)
│   ├── raw/                  TTS audio + cue sheets - immutable, everything is timed to these
│   ├── interim/              Manim renders, before the mux
│   └── processed/            final videos
├── docs/PLAYBOOK.md          how to build and publish one
├── fanvideo/                 the code
│   ├── config.py             every path, resolved from the module not the cwd
│   ├── kit.py                CueScene - anchors animations to cue indices
│   ├── fan_short.py          the 9:16 scene + self-checks
│   ├── fan_long.py           the 16:9 scene + self-checks
│   ├── narrate.py            script.txt -> narration .mp3 + exact .srt
│   ├── thumbnail.py          both thumbnails + collision check
│   ├── get_cards.py          refetch the stock photos
│   ├── review.py             Gemini gate on the script
│   ├── mux.sh                narration bed, loudness, → data/processed/
│   └── build_thumbs.sh       → reports/figures/
└── reports/
    ├── figures/              thumbnails
    └── upload/               the bundle you drag from, + UPLOAD.md
```

No `models/` or `notebooks/` — nothing fills them.

## The videos

All three are the same topic, made three different ways. Numbered in the order
they were built; each got more technical.

| File in `data/processed/` | Format | Length | What it is |
|---|---|---|---|
| `1_fan-stock-footage_16x9.mp4` | 1920x1080 | 1:38 | First pass. MoneyPrinterTurbo end to end: Pexels stock clips, shuffled and cut to the narration. The footage does not match the physics. |
| `2_fan-technical_16x9.mp4` | 1920x1080 60fps | 3:08 | Manim, long form, rebuilt from `fan_long.py`. The original was scrapped: it claimed 67 W is *more than* resting skin heat loss (it is ~4/5 of it) and its scene file had been lost. |
| `3_fan-technical-short_9x16.mp4` | 1080x1920 60fps | 1:28 | The Short. Vertical, fan with a casing, 3 stock photos. No burned-in captions — the scene draws its own terse labels. **This is the one to upload.** |

Audio on all three is Edge TTS (`en-US-AndrewMultilingualNeural`). #2 and #3 are
loudness-normalised (-14 LUFS), and both ship with **no music** — `silencedetect`
finds no gap of 0.5 s in the narration, and the tracks bundled with
MoneyPrinterTurbo have no license file anywhere in `resource/`. `mux.sh` defaults
to no BGM for that reason; pass a YouTube Audio Library track if you ever want one.

## Rebuilding

```sh
make check        # geometry, cue monotonicity, thumbnail collisions
make review       # Gemini gate — run this BEFORE animating
make all          # check → render → mux → thumbs → upload
```

`make render` needs Manim, which has its **own** venv at the repo root
(`uv venv .mvenv && uv pip install manim`) plus a LaTeX install for the formulas.
Do not add it to the project venv — it drags in a large tree and would pollute
the lockfile.

Everything in `fanvideo/` resolves its paths through `config.py`, so entry points
work from any working directory.

## Notes

- `data/raw/*.srt` are the spine: all ~50 animation anchors are cue times from
  them, so changing one spoken word means re-running the TTS and re-anchoring
  everything. Review the script before you animate it.
- `data/raw/3_captions-12.srt` — a 12-cue caption track, **not** currently used.
  Kept in case burned-in captions are ever wanted again; re-add a subtitles
  filter on `[0:v]` in `mux.sh` to switch it on.
- `data/interim/3_render-master_no-captions.mp4` — the raw Manim render. Keep it:
  re-rendering needs Manim and several minutes, and `mux.sh` defaults to it.
