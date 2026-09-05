"""Gemini review gate for a video's narration, on-screen equations and description.

    python review.py ../data/raw/3_narration.srt fan_short.py
    python review.py ../data/raw/3_narration.srt fan_short.py --strict   # exit 1 on error

A bare .srt name is looked up in data/raw/, so `review.py 3_narration.srt`
works from anywhere.

Catches the class of mistake that is invisible in a render and expensive after
upload: a number that does not survive its own arithmetic, a unit that does not
balance, a claim that is true only under a condition the script never states.

Two deliberate limits, because a review you cannot trust is worse than none:

- Every numeric claim it flags must come with the recomputation, so you can check
  the checker. An LLM asserting "this is wrong" without arithmetic is noise.
- It is told to return an empty list when the script is clean. Reviewers that
  must find something always find something.

Model and key come from config.toml (`gemini_model_name`, `gemini_api_key`), so
this follows whatever the rest of the repo is pointed at.
"""
import argparse
import json
import pathlib
import re
import sys
import tomllib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from config import CONFIG_TOML, RAW  # noqa: E402

PROMPT = """You are reviewing the script of a short technical explainer video before
it is published. You are the last check before it is public and wrong.

Report ONLY defects that would matter to a viewer who knows the subject:

  error      factually wrong, arithmetic that does not check out, a unit that
             does not balance, or a claim that is unsafe if acted on
  imprecise  defensible but stated in a way that misleads, or true only under an
             unstated condition
  nitpick    wording that a specialist would wince at

For EVERY numeric claim, redo the arithmetic yourself and put the calculation in
`check`. If it comes out right, do not report it. Do not report style, pacing,
tone, or anything you would change as a matter of taste.

If the script is sound, return an empty findings list. Do not invent problems to
look useful - an empty list is a valid and welcome answer.

Return JSON only:
{"findings": [{"source": "narration|equations|description",
               "quote": "the exact text at fault",
               "severity": "error|imprecise|nitpick",
               "problem": "what is wrong, one or two sentences",
               "check": "the arithmetic or reasoning that shows it, or null",
               "fix": "concrete replacement wording"}]}

--- NARRATION (spoken aloud) ---
<<NARRATION>>

--- ON-SCREEN EQUATIONS (LaTeX, as rendered) ---
<<EQUATIONS>>

--- DESCRIPTION (published text) ---
<<DESCRIPTION>>
"""

SEVERITY_ORDER = {"error": 0, "imprecise": 1, "nitpick": 2}
MARK = {"error": "[ERROR]", "imprecise": "[IMPRECISE]", "nitpick": "[nitpick]"}


def srt_text(path):
    """Strip indices and timecodes, leaving the spoken words."""
    lines = pathlib.Path(path).read_text("utf-8").splitlines()
    keep = [ln.strip() for ln in lines
            if ln.strip() and not ln.strip().isdigit() and "-->" not in ln]
    return " ".join(keep)


def scene_equations(path):
    """Every LaTeX string handed to formula()/MathTex() in the scene file."""
    src = pathlib.Path(path).read_text("utf-8")
    found = re.findall(r'(?:formula|MathTex)\(\s*r?"([^"]+)"', src)
    # An always_redraw readout is assembled from several MathTex fragments ("h =",
    # the number, the unit). Passing those on their own draws a complaint about a
    # quantity equated to a unit - an artefact of this regex, not something on
    # screen. Keep only fragments that are a statement by themselves.
    whole = [f for f in dict.fromkeys(found)
             if not f.strip().endswith("=") and not f.strip().startswith("\\mathrm")]
    return "\n".join(whole) or "(none found)"


def gemini(prompt):
    from google import genai

    cfg = tomllib.loads(CONFIG_TOML.read_text("utf-8"))["app"]
    client = genai.Client(api_key=cfg["gemini_api_key"])
    resp = client.models.generate_content(
        model=cfg.get("gemini_model_name", "gemini-flash-latest"),
        contents=prompt,
        config={"response_mime_type": "application/json", "temperature": 0.0},
    )
    return resp.text


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("narration", help="the .srt used for the TTS; bare names resolve in data/raw/")
    ap.add_argument("scene", nargs="?", help="the Manim scene file")
    ap.add_argument("description", nargs="?", help="published description text")
    ap.add_argument("--strict", action="store_true", help="exit 1 if any error found")
    a = ap.parse_args()

    narration = pathlib.Path(a.narration)
    if not narration.exists() and (RAW / a.narration).exists():
        narration = RAW / a.narration          # bare name -> data/raw/
    prompt = (PROMPT
              .replace("<<NARRATION>>", srt_text(narration))
              .replace("<<EQUATIONS>>", scene_equations(a.scene) if a.scene else "(not supplied)")
              .replace("<<DESCRIPTION>>", pathlib.Path(a.description).read_text("utf-8")
                       if a.description else "(not supplied)"))
    findings = json.loads(gemini(prompt)).get("findings", [])
    findings.sort(key=lambda f: SEVERITY_ORDER.get(f.get("severity"), 3))

    if not findings:
        print("review: clean - no findings")
        return 0

    for f in findings:
        print(f"\n{MARK.get(f.get('severity'), '[?]')} ({f.get('source')})")
        print(f"  quote   {f.get('quote')}")
        print(f"  problem {f.get('problem')}")
        if f.get("check"):
            print(f"  check   {f['check']}")
        print(f"  fix     {f.get('fix')}")

    errors = sum(1 for f in findings if f.get("severity") == "error")
    print(f"\n{len(findings)} finding(s), {errors} error(s)")
    return 1 if (a.strict and errors) else 0


if __name__ == "__main__":
    sys.exit(main())
