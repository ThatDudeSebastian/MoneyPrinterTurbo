"""Explode plans: which part moves where, when - stdlib only, no Blender.

A plan is JSON (see plans/coffee_machine.json). Each step names parts, a
direction and a distance, or a ghost opacity, and a start time:

    {"at": 3.5,      "parts": ["lid"], "move": [0, 0, 1], "dist": 0.4}
    {"at": "cue:12", "parts": ["housing*"], "ghost": 0.15}

- `at` is seconds, or "cue:N" - the start of cue N in the plan's `srt`, the same
  anchoring the Manim scenes use, so a re-narration moves the explosion with it.
- `dist` is a fraction of the assembled model's largest dimension, so a plan
  does not care whether NX exported millimetres or metres.
- `parts` are fnmatch patterns on object names: NX instances arrive as
  "screw", "screw.001", ... and "screw*" takes all of them.
- Moves add up: a part in two steps ends at the sum of both offsets.

Steps must start in non-decreasing order - the rule kit.assert_monotone
enforces for the scenes, for the same reason: out-of-order anchors are how
animation silently drifts from narration.
"""
import fnmatch
import json
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "fanvideo"))
from cues import read_cues  # noqa: E402

DEFAULTS = {"fps": 30, "resolution": [1080, 1920], "engine": "CYCLES", "samples": 64,
            "units": "mm", "tail": 1.5, "srt": None,
            "camera": {"azimuth": 35.0, "elevation": 18.0, "fit": 1.15, "orbit": 0.0}}
STEP_DUR = 1.2


class PlanError(ValueError):
    pass


def load(path):
    path = pathlib.Path(path)
    raw = json.loads(path.read_text("utf-8"))
    plan = {**DEFAULTS, **raw, "camera": {**DEFAULTS["camera"], **raw.get("camera", {})}}
    plan["_dir"] = path.parent
    plan["model"] = str((path.parent / plan["model"]).resolve())
    if plan["srt"]:
        plan["srt"] = str((path.parent / plan["srt"]).resolve())
    plan["steps"] = [resolve_step(s, plan, i) for i, s in enumerate(raw.get("steps", []), 1)]
    check_order(plan["steps"])
    if "duration" not in raw:
        ends = [s["at"] + s["dur"] for s in plan["steps"]] or [0.0]
        plan["duration"] = max(ends) + plan["tail"]
    return plan


def resolve_time(at, plan):
    if isinstance(at, (int, float)):
        return float(at)
    if isinstance(at, str) and at.startswith("cue:"):
        if not plan.get("srt"):
            raise PlanError(f"{at!r} needs an 'srt' in the plan")
        cues = read_cues(plan["srt"])
        n = int(at[4:])
        if not 1 <= n <= len(cues):
            raise PlanError(f"cue {n} does not exist ({len(cues)} cues)")
        return cues[n - 1][0]
    raise PlanError(f"bad 'at': {at!r} - seconds or 'cue:N'")


def resolve_step(s, plan, i):
    if not s.get("parts"):
        raise PlanError(f"step {i}: no parts")
    has_move, has_ghost = "move" in s, "ghost" in s
    if has_move == has_ghost:
        raise PlanError(f"step {i}: give exactly one of 'move' or 'ghost'")
    out = {"i": i, "at": resolve_time(s.get("at"), plan), "dur": float(s.get("dur", STEP_DUR)),
           "parts": list(s["parts"]), "label": s.get("label", "")}
    if out["dur"] <= 0:
        raise PlanError(f"step {i}: dur must be > 0")
    if has_move:
        v = [float(x) for x in s["move"]]
        n = math.sqrt(sum(x * x for x in v))
        if len(v) != 3 or n == 0:
            raise PlanError(f"step {i}: 'move' must be a non-zero [x, y, z]")
        out["move"] = [x / n for x in v]
        out["dist"] = float(s.get("dist", 0.3))
    else:
        out["ghost"] = float(s["ghost"])
        if not 0 <= out["ghost"] <= 1:
            raise PlanError(f"step {i}: ghost is an opacity, 0..1")
    return out


def check_order(steps):
    for a, b in zip(steps, steps[1:]):
        if b["at"] < a["at"]:
            raise PlanError(f"step {b['i']} starts at {b['at']:.2f}s, before step {a['i']} "
                            f"({a['at']:.2f}s) - steps must be in time order")


def match(steps, names):
    """{step index: [object names]}; every pattern must hit something."""
    hits = {}
    for s in steps:
        got = []
        for pat in s["parts"]:
            m = fnmatch.filter(names, pat)
            if not m:
                raise PlanError(f"step {s['i']}: no object matches {pat!r} "
                                f"(have: {', '.join(sorted(names))})")
            got += [n for n in m if n not in got]
        hits[s["i"]] = got
    return hits


def offsets(steps, hits, size):
    """Final offset of every moved object, in model units (size = largest dimension)."""
    off = {}
    for s in steps:
        if "move" not in s:
            continue
        for name in hits[s["i"]]:
            o = off.setdefault(name, [0.0, 0.0, 0.0])
            for k in range(3):
                o[k] += s["move"][k] * s["dist"] * size
    return off
