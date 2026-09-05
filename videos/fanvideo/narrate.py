"""Turn a one-line-per-cue script into narration audio plus an exact cue sheet.

    python narrate.py ../data/raw/2_script.txt 2_narration

Synthesises each line separately and stitches them with a fixed gap, so every cue
boundary is a measured duration rather than a guess. That matters more here than
prosody: the scene anchors ~60 animations to these timestamps, and a cue that is
200 ms out desyncs everything after it.

The alternative - one synthesis of the whole script with WordBoundary events -
gives smoother prosody but forces you to map returned tokens back onto source
words, and edge-tts does not always tokenise the way the script is written
("2.4", "I squared R"). Exact beats smooth when the animation is what depends on it.

Voice note from the playbook: no `-V2` suffix. That routes to paid Azure Speech
and fails with "failed to synthesize audio".
"""
import argparse
import asyncio
import pathlib
import sys

import edge_tts
from pydub import AudioSegment

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from config import RAW  # noqa: E402

VOICE = "en-US-AndrewMultilingualNeural"
GAP_MS = 380          # matches the 0.3-0.5 s breath gaps measured in the first cut
TIMEOUT = 180         # edge_tts default 30 s is too short for a long script


def srt_time(ms):
    h, ms = divmod(int(ms), 3600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


async def say(text, path):
    for attempt in range(3):
        try:
            await asyncio.wait_for(
                edge_tts.Communicate(text, VOICE).save(str(path)), timeout=TIMEOUT)
            return
        except Exception as e:                      # transient stream drops are common
            if attempt == 2:
                raise
            print(f"  retry {attempt + 1}: {e}")
            await asyncio.sleep(2)


async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script", help="one spoken line per cue")
    ap.add_argument("stem", help="output stem, written into data/raw/")
    a = ap.parse_args()

    lines = [ln.strip() for ln in
             pathlib.Path(a.script).read_text("utf-8").splitlines() if ln.strip()]
    tmp = RAW / "_tts_parts"
    tmp.mkdir(exist_ok=True)

    track, cues, t = AudioSegment.empty(), [], 0
    for i, line in enumerate(lines, 1):
        part = tmp / f"{i:03d}.mp3"
        if not part.exists():                       # resumable: reruns skip finished lines
            await say(line, part)
        seg = AudioSegment.from_mp3(part)
        cues.append((t, t + len(seg), line))
        track += seg + AudioSegment.silent(duration=GAP_MS, frame_rate=seg.frame_rate)
        t += len(seg) + GAP_MS
        print(f"{i:3d}/{len(lines)}  {len(seg) / 1000:5.2f}s  {line[:56]}")

    mp3, srt = RAW / f"{a.stem}.mp3", RAW / f"{a.stem}.srt"
    track.export(mp3, format="mp3")
    srt.write_text("".join(
        f"{i}\n{srt_time(s)} --> {srt_time(e)}\n{txt}\n\n"
        for i, (s, e, txt) in enumerate(cues, 1)), "utf-8")

    for f in tmp.iterdir():
        f.unlink()
    tmp.rmdir()
    print(f"\nwrote {mp3.name} and {srt.name}: {len(cues)} cues, {t / 1000:.2f} s")


if __name__ == "__main__":
    asyncio.run(main())
