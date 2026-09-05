"""Every path in the pipeline, resolved from this file rather than from the cwd.

CCDS puts project paths in the module's `config.py`. Doing it here also fixes a
real defect: `fan_short.py` used to resolve `cards` relative to the working
directory, so it rendered correctly only when invoked from one specific folder.
These are absolute, so every entry point works from anywhere.

⚠️ Import names from this module, never the module itself:

    from config import CARDS          # correct
    import config                     # WRONG inside a Manim scene

`from manim import *` binds `config` to Manim's own settings object, and
`import config` would shadow it - `config.frame_width = 4.5` would then silently
write to this module instead of to Manim, and the 9:16 frame would collapse.
"""
from pathlib import Path

MODULE = Path(__file__).resolve().parent      # videos/fanvideo
PROJ = MODULE.parent                          # videos
REPO = PROJ.parent                            # repo root

DATA = PROJ / "data"
EXTERNAL = DATA / "external"                  # third party: Pexels stock photos
CARDS = EXTERNAL / "cards"
RAW = DATA / "raw"                            # immutable: TTS audio + cue sheets
INTERIM = DATA / "interim"                    # Manim renders, before the mux
PROCESSED = DATA / "processed"                # final, published-ready videos

DOCS = PROJ / "docs"
REPORTS = PROJ / "reports"
FIGURES = REPORTS / "figures"                 # thumbnails, QA frame grids
UPLOAD = REPORTS / "upload"                   # the bundle you drag from

# Owned by MoneyPrinterTurbo, not by this project - read only.
CONFIG_TOML = REPO / "config.toml"
SONGS = REPO / "resource" / "songs"
