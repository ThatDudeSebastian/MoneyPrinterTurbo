"""Build the CAD model library: geometry checks, STEP, then GLB via step2glb.

    python build_models.py                  # every model
    python build_models.py bearing_6205     # just these
    python build_models.py --list
    python build_models.py --check-only     # checks, no files (what CI runs)

Writes models/generated/<name>.step and .glb (gitignored - rebuilt from cad/).
The GLB is made FROM the STEP on purpose: that is the exact path an NX export
takes, so a model that survives this survives a real one.

Exit code 1 if any model has an error-level finding (invalid solid, zero
volume, or an overlap between parts that were not declared as touching).
"""
import argparse
import pathlib
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from cad import REGISTRY  # noqa: E402
from cad.common import check  # noqa: E402
from step2glb import convert  # noqa: E402

OUT = HERE / "models" / "generated"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("names", nargs="*")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--check-only", action="store_true")
    ap.add_argument("--tol", type=float, default=0.02)
    ap.add_argument("--ang", type=float, default=0.1)
    a = ap.parse_args()

    if a.list:
        for n, fn in REGISTRY.items():
            doc = sys.modules[fn.__module__].__doc__ or ""
            print(f"{n:18s} {fn.__module__.split('.')[-1]:18s} {doc.strip().splitlines()[0]}")
        return 0
    unknown = [n for n in a.names if n not in REGISTRY]
    if unknown:
        print(f"unknown model(s): {', '.join(unknown)} - try --list")
        return 2

    OUT.mkdir(parents=True, exist_ok=True)
    failed = 0
    for name in a.names or REGISTRY:
        t = time.time()
        model = REGISTRY[name]()
        findings = check(model)
        errors = [f for f in findings if f[0] == "error"]
        status = "ok" if not errors else f"{len(errors)} error(s)"
        print(f"{name}: {len(model.parts)} parts, {status} ({time.time() - t:.1f} s)")
        for sev, msg in findings:
            print(f"  {sev}: {msg}")
        if errors:
            failed += 1
            continue
        if not a.check_only:
            step = OUT / f"{name}.step"
            model.assembly().export(str(step))
            convert(step, OUT / f"{name}.glb", a.tol, a.ang)
            print(f"  wrote {step.relative_to(HERE)} and .glb")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
