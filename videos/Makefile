# Video pipeline. Stages run in this order; each one is safe to re-run.
#
#   make check     geometry, cue monotonicity, thumbnail collisions
#   make review    Gemini gate on the script - BEFORE animating
#   make render    the full 88 s Manim render (~3 min)
#   make mux       narration + loudness -> data/processed/
#   make thumbs    both thumbnails -> reports/figures/
#   make upload    assemble reports/upload/ from the finished pieces
#   make all       check -> render -> mux -> thumbs -> upload
.POSIX:

PY    = ../../.venv/Scripts/python.exe
MPY   = ../../.mvenv/Scripts/python.exe
MOD   = fanvideo
SHORT_RENDER = $(MOD)/media/videos/fan_short/1920p60/FanShort.mp4
LONG_RENDER  = $(MOD)/media/videos/fan_long/1080p60/FanLong.mp4

.PHONY: all check review render render-long mux mux-long thumbs upload clean

all: check render mux thumbs upload

check:
	cd $(MOD) && $(MPY) fan_short.py
	cd $(MOD) && $(MPY) fan_long.py
	cd $(MOD) && $(MPY) thumbnail.py

review:
	cd $(MOD) && $(PY) review.py 3_narration.srt fan_short.py ../reports/upload/UPLOAD.md
	cd $(MOD) && $(PY) review.py ../data/raw/2_script.txt fan_long.py

# Narration: regenerate only when the script changes - it moves every cue time,
# and the scenes are anchored to those.
narrate:
	cd $(MOD) && $(PY) narrate.py ../data/raw/2_script.txt 2_narration

render:
	cd $(MOD) && $(MPY) -m manim render -r 1080,1920 --fps 60 --disable_caching fan_short.py FanShort
	cp $(SHORT_RENDER) data/interim/3_render-master_no-captions.mp4

render-long:
	cd $(MOD) && $(MPY) -m manim render -r 1920,1080 --fps 60 --disable_caching fan_long.py FanLong
	cp $(LONG_RENDER) data/interim/2_render-master_16x9.mp4

mux:
	sh $(MOD)/mux.sh data/interim/3_render-master_no-captions.mp4 	                 data/raw/3_narration.mp3 	                 data/processed/3_fan-technical-short_9x16.mp4

mux-long:
	sh $(MOD)/mux.sh data/interim/2_render-master_16x9.mp4 	                 data/raw/2_narration.mp3 	                 data/processed/2_fan-technical_16x9.mp4

thumbs:
	sh $(MOD)/build_thumbs.sh

upload:
	cp data/processed/3_fan-technical-short_9x16.mp4 reports/upload/
	cp data/raw/3_narration.srt reports/upload/short_captions_en.srt
	cp reports/figures/thumbnail_9x16.png reports/upload/
	cp data/processed/2_fan-technical_16x9.mp4 reports/upload/
	cp data/raw/2_narration.srt reports/upload/long_captions_en.srt
	cp reports/figures/thumbnail_16x9.png reports/upload/
	@echo "reports/upload/ ready - open UPLOAD.md and work top to bottom"

clean:
	rm -rf $(MOD)/media $(MOD)/__pycache__
