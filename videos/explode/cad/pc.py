"""Brief 09: a 120 mm case fan, and a mid-tower with a front-intake airflow layout.

pc_fan_120 - 120 x 120 x 25 frame with the standard 105 mm hole pattern, motor
mount on four struts, one-piece rotor (hub cup + 7 twisted blades, moulded as
one part), magnet ring, stator, PCB, shaft, sleeve bearing, corner pads.
Blade count and pitch are typical, not a specific product.

pc_case - schematic mid-tower: chassis, glass side panel, mesh front, dust
filter, 3 front intake fans, 1 rear exhaust, motherboard, CPU tower cooler,
GPU, PSU under a shroud. Proportions only; it exists to show where air enters
and leaves, so the fans are simplified (frame + rotor disc + flat blades).
"""
import math

import cadquery as cq

from .common import Model, cyl, ring, twisted_blade


def _frame(size=120.0, depth=25.0, bore=58.5):
    f = (cq.Workplane("XY").box(size, size, depth, centered=(True, True, False))
         .edges("|Z").fillet(6).cut(cyl(bore, depth)))
    hp = 105.0 / 2
    f = f.cut(cq.Workplane("XY").rect(2 * hp, 2 * hp, forConstruction=True).vertices()
              .circle(2.25).extrude(depth))
    mount = cyl(21, 3)
    for k in range(4):
        strut = (cq.Workplane("XY").center(39.5, 0).box(38, 4, 3, centered=(True, True, False))
                 .rotate((0, 0, 0), (0, 0, 1), 45 + 90 * k))
        mount = mount.union(strut)
    return f.union(mount)


def pc_fan_120():
    m = Model("pc_fan_120", __doc__)
    m.add("frame", _frame(), "dark")
    cup = cq.Workplane("XY").workplane(offset=4).circle(20).extrude(20).faces("<Z").shell(-2.0)
    # tip at r 55.5: the straight tip section's corners reach r 58.0, inside the
    # 58.5 bore. At r 57 they hit the frame by 6 mm^3 - check() found it.
    blades = [twisted_blade(19, 55.5, 20, 34, 52, 30, 1.6, z=14, sections=4, sweep_deg=14)
              .rotate((0, 0, 0), (0, 0, 1), 360 * k / 7) for k in range(7)]
    rotor = cup
    for b in blades:
        rotor = rotor.union(cq.Workplane("XY").add(b))
    m.add("rotor", rotor, "dark")
    m.add("magnet_ring", ring(17.9, 16.2, 12, z=8), "grey")
    stator = ring(14.5, 4.5, 12, z=7)
    for k in range(4):
        stator = stator.union(cq.Workplane("XY").workplane(offset=7).center(12, 0)
                              .box(5, 7, 12, centered=(True, True, False))
                              .rotate((0, 0, 0), (0, 0, 1), 90 * k))
    m.add("stator", stator.intersect(cyl(15.6, 12, z=7)), "copper")
    m.add("pcb", ring(15, 4.6, 1.2, z=3.4), "green")
    m.add("sleeve_bearing", ring(4.4, 1.55, 12, z=6.2), "brass")
    m.add("shaft", cyl(1.5, 17.8, z=4.2), "steel")
    m.allow("shaft", "rotor")                      # pressed into the hub
    hp = 105.0 / 2
    for i, (x, y) in enumerate([(hp, hp), (-hp, hp), (-hp, -hp), (hp, -hp)], 1):
        m.add(f"pad_{i}", ring(5.5, 2.6, 1.5, z=25).translate((x, y, 0)), "rubber")
    return m


def _simple_fan(z0=0.0):
    """Frame, rotor disc and 7 flat blades in one compound - for the case layout."""
    f = _frame()
    hub = cyl(20, 18, z=4)
    blades = [cq.Workplane("XY").workplane(offset=8).center(38, 0).box(36, 22, 1.6)
              .rotate((38, 0, 8), (1, 0, 0), 35).rotate((0, 0, 0), (0, 0, 1), 360 * k / 7).val()
              for k in range(7)]
    return [f.val(), hub.val()] + blades


def pc_case():
    W, D, H, t = 210.0, 450.0, 470.0, 1.0          # x = width, y = depth (front at -y), z = height
    m = Model("pc_case", __doc__)
    chassis = (cq.Workplane("XY").box(W, D, H, centered=(True, True, False))
               .faces("<X or <Y").shell(-t))         # open on the glass side and the front
    m.add("chassis", chassis, "dark")
    m.add("glass_panel", cq.Workplane("XY").box(4, D - 10, H - 10, centered=(True, True, False))
          .translate((-W / 2 - 3, 0, 5)), "clear")
    front = cq.Workplane("XY").box(W, 3, H, centered=(True, True, False)).translate((0, -D / 2 - 30, 0))
    holes = (cq.Workplane("XZ").workplane(offset=D / 2 + 25).rarray(9, 9, 20, 46)
             .circle(3.2).extrude(-10).translate((0, 0, H / 2)))
    m.add("mesh_front", front.cut(holes), "dark")
    m.add("dust_filter", cq.Workplane("XY").box(W - 20, 1.0, H - 40, centered=(True, True, False))
          .translate((0, -D / 2 - 20, 20)), "grey")
    for i, z in enumerate((95, 225, 355), 1):
        fan = [s.rotate((0, 0, 0), (1, 0, 0), -90).translate((0, -D / 2 + 2, z)) for s in _simple_fan()]
        m.add(f"front_fan_{i}", fan, "dark")
    rear = [s.rotate((0, 0, 0), (1, 0, 0), 90).translate((10, D / 2 - 2, 360)) for s in _simple_fan()]
    m.add("rear_fan", rear, "dark")
    m.add("motherboard", cq.Workplane("XY").box(2, 305, 244, centered=(True, True, False))
          .translate((W / 2 - 30, 40, 200)), "green")
    m.add("cpu_cooler", cq.Workplane("XY").box(120, 60, 125).edges("|Y").fillet(3)
          .translate((W / 2 - 95, 120, 360)), "alu")
    m.add("gpu", cq.Workplane("XY").box(55, 300, 120).edges("|Y").fillet(4)
          .translate((W / 2 - 75, 0, 230)), "grey")
    m.add("psu_shroud", cq.Workplane("XY").box(W - 2 * t - 2, D - 60, 3).translate((0, 20, 112)), "dark")
    m.add("psu", cq.Workplane("XY").box(150, 160, 86).edges("|Y").fillet(3)
          .translate((10, 120, 58)), "rubber")
    return m
