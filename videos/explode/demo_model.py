"""A parametric drip coffee machine, written out as a STEP assembly.

    python demo_model.py [out.step]          # needs CadQuery (see README)

Stands in for what NX would export, so the whole STEP -> GLB -> Blender path can
be tested without a real CAD file. It is a schematic, not a product: the parts
are the ones brief 08 explains (tank, check valve, heater tube, riser, hot plate)
and nothing else. Names matter - they are the keys of the explode plan.

Units: millimetres, like NX. step2glb.py converts to metres.
"""
import pathlib
import sys

import cadquery as cq

HERE = pathlib.Path(__file__).resolve().parent

# body: a U seen from the side - base plate, back column, top head
W, D = 160.0, 200.0          # width (x), depth (y)
BASE_H, COL_D, TOP_H = 40.0, 70.0, 45.0
H = 320.0                    # overall height (z)


def base():
    b = cq.Workplane("XY").box(W, D, BASE_H, centered=(True, True, False))
    return b.edges("|Z").fillet(18).faces(">Z").edges().fillet(4)


def column():
    c = (cq.Workplane("XY").workplane(offset=BASE_H)
         .center(0, D / 2 - COL_D / 2).box(W, COL_D, H - BASE_H - TOP_H, centered=(True, True, False)))
    return c.edges("|Z").fillet(14)


def head():
    h = (cq.Workplane("XY").workplane(offset=H - TOP_H)
         .box(W, D, TOP_H, centered=(True, True, False)))
    return h.edges("|Z").fillet(18).faces("<Z").edges().fillet(3)


def tank():
    # water tank sits in the back column, behind the riser
    t = (cq.Workplane("XY").workplane(offset=BASE_H + 30)
         .center(0, D / 2 - COL_D / 2).box(W - 30, COL_D - 22, 170, centered=(True, True, False)))
    return t.edges("|Z").fillet(10).faces(">Z").shell(-2.5)


def hot_plate():
    return (cq.Workplane("XY").workplane(offset=BASE_H)
            .center(0, -25).circle(52).extrude(4).edges(">Z").fillet(1.5))


def heater_tube():
    # aluminium heater loop under the hot plate - schematically a ring of tube
    return cq.Workplane("XY").add(
        cq.Solid.makeTorus(45, 7, pnt=cq.Vector(0, -20, BASE_H - 16)))


def check_valve():
    body = (cq.Workplane("XY").workplane(offset=BASE_H - 26)
            .center(0, 58).circle(9).extrude(20).edges().fillet(2))
    return body


def riser():
    # the tube the bubble pump lifts water through, up the back column into the head
    return (cq.Workplane("XY").workplane(offset=BASE_H - 10)
            .center(-55, 62).circle(5).circle(3.5).extrude(H - TOP_H - BASE_H + 25))


def filter_basket():
    cone = cq.Solid.makeCone(50, 22, 70, pnt=cq.Vector(0, -25, H - TOP_H - 75),
                             dir=cq.Vector(0, 0, 1))
    inner = cq.Solid.makeCone(47, 19, 70, pnt=cq.Vector(0, -25, H - TOP_H - 72),
                              dir=cq.Vector(0, 0, 1))
    return cq.Workplane("XY").add(cone.cut(inner))


def carafe():
    z0 = BASE_H + 4
    outer = cq.Solid.makeCone(48, 40, 140, pnt=cq.Vector(0, -25, z0), dir=cq.Vector(0, 0, 1))
    inner = cq.Solid.makeCone(45.5, 37.5, 140, pnt=cq.Vector(0, -25, z0 + 2.5), dir=cq.Vector(0, 0, 1))
    return cq.Workplane("XY").add(outer.cut(inner))


def lid():
    return (cq.Workplane("XY").workplane(offset=H)
            .center(0, D / 2 - COL_D / 2).box(W - 20, COL_D - 14, 6, centered=(True, True, False))
            .edges("|Z").fillet(8).faces(">Z").edges().fillet(2))


PARTS = {                     # name: (builder, RGB 0-1) - colours survive STEP and GLB
    "base":          (base,          (0.10, 0.10, 0.11)),
    "column":        (column,        (0.12, 0.12, 0.13)),
    "head":          (head,          (0.10, 0.10, 0.11)),
    "lid":           (lid,           (0.15, 0.15, 0.16)),
    "water_tank":    (tank,          (0.75, 0.85, 0.95)),
    "hot_plate":     (hot_plate,     (0.55, 0.55, 0.58)),
    "heater_tube":   (heater_tube,   (0.80, 0.80, 0.82)),
    "check_valve":   (check_valve,   (0.85, 0.35, 0.20)),
    "riser":         (riser,         (0.85, 0.85, 0.88)),
    "filter_basket": (filter_basket, (0.90, 0.80, 0.35)),
    "carafe":        (carafe,        (0.85, 0.90, 0.95)),
}


def build():
    assy = cq.Assembly(name="coffee_machine")
    for name, (fn, rgb) in PARTS.items():
        assy.add(fn(), name=name, color=cq.Color(*rgb))
    return assy


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "models" / "coffee_machine.step"
    out.parent.mkdir(parents=True, exist_ok=True)
    build().export(str(out))
    print(f"wrote {out} ({len(PARTS)} parts)")
