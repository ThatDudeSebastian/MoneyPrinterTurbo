"""STEP assembly (from NX, or any CAD) -> GLB for Blender, part names kept.

    python step2glb.py model.step [out.glb] [--tol 0.02] [--ang 0.1]

Needs CadQuery (its own venv, like Manim: `uv venv .cqvenv && uv pip install
--python .cqvenv cadquery`). Blender cannot read STEP itself.

Why STEP and not STL/OBJ straight from NX: STEP AP214/AP242 keeps the assembly
tree, the instance names and the colours. An explode plan addresses parts by
name, and an STL is one anonymous mesh.

Tessellation is where "high resolution" is decided:

    --tol  linear deflection in model units (mm from NX). 0.02 mm is far below
           a pixel at 1080 wide for anything hand-sized; raise it for large
           assemblies or the file explodes in size.
    --ang  angular deflection in radians. This is what makes small fillets and
           bores round instead of faceted - lower it before lowering --tol.

The writer (OpenCascade's glTF writer, via CadQuery) emits per-face normals, so
CAD faces stay crisp at their edges and smooth across curved faces. Do NOT
shade-smooth or "merge by distance" in Blender afterwards; that destroys
exactly this.
"""
import argparse
import pathlib

import cadquery as cq


def walk(node, depth=0, out=None):
    out = [] if out is None else out
    out.append((depth, node.name, node.obj is not None))
    for c in node.children:
        walk(c, depth + 1, out)
    return out


def convert(step, out, tol=0.02, ang=0.1):
    """STEP file -> GLB file; returns the imported assembly (for its name tree)."""
    assy = cq.Assembly.importStep(str(step))
    assy.export(str(out), tolerance=tol, angularTolerance=ang)
    return assy


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("step")
    ap.add_argument("out", nargs="?")
    ap.add_argument("--tol", type=float, default=0.02)
    ap.add_argument("--ang", type=float, default=0.1)
    a = ap.parse_args()

    src = pathlib.Path(a.step)
    out = pathlib.Path(a.out) if a.out else src.with_suffix(".glb")
    assy = convert(src, out, a.tol, a.ang)

    print(f"wrote {out} ({out.stat().st_size / 1e6:.1f} MB, tol={a.tol}, ang={a.ang})")
    print("names for the explode plan:")
    for depth, name, has_shape in walk(assy):
        print(f"  {'  ' * depth}{name}{'' if has_shape else '/'}")


if __name__ == "__main__":
    main()
