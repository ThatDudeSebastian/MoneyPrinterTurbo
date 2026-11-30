"""Briefs 08, 11 and the fan video: drip coffee machine, desk fan, hair dryer.

All three are SCHEMATIC layouts with plausible proportions, built so the parts
a video explains exist as separate, non-overlapping bodies. Measure the real
appliance before any dimension goes on screen.

coffee_machine (brief 08) - hollow housings (base, column, head) so the
see-through step shows what is actually inside: check valve, aluminium water
tube looped under the hot plate, the separate heating element pressed against
it, and the riser that the bubble pump lifts water through. The riser passes
through cut holes, not through walls.

desk_fan (fan video) - 300 mm three-blade fan, axis along -Y: base, stand,
tilt joint, motor housing as a shell with front cover, stator, rotor, shaft,
two bearings, hub, blades, spinner, and two domed wire guards whose rims sit
either side of the blade plane.

hair_dryer (brief 11) - barrel and handle split into two half-shells along
the mould line, axial impeller, DC motor, mica cross heater frame with a
helical heater coil, thermostat, switch, inlet grille, concentrator nozzle.
"""
import math

import cadquery as cq

from .common import Model, coil, cyl, twisted_blade


def hollow_box(w, d, h, wall, z0=0.0, x=0.0, y=0.0, r=12.0):
    outer = (cq.Workplane("XY").workplane(offset=z0).center(x, y)
             .box(w, d, h, centered=(True, True, False)).edges("|Z").fillet(r))
    inner = (cq.Workplane("XY").workplane(offset=z0 + wall).center(x, y)
             .box(w - 2 * wall, d - 2 * wall, h - 2 * wall, centered=(True, True, False))
             .edges("|Z").fillet(max(r - wall, 0.5)))
    return outer.cut(inner)


# ---------------------------------------------------------------- coffee machine
def coffee_machine():
    W, D, BASE_H, COL_D, TOP_H, H = 160.0, 200.0, 40.0, 70.0, 45.0, 320.0
    col_y = D / 2 - COL_D / 2                          # 65
    riser_xy = (-71.0, 62.0)
    hole = cq.Workplane("XY").center(*riser_xy).circle(5.4).extrude(H)

    m = Model("coffee_machine", __doc__)
    m.add("base", hollow_box(W, D, BASE_H, 2.5, r=18).cut(hole), "dark")
    m.add("column", hollow_box(W, COL_D, H - BASE_H - TOP_H, 2.5, z0=BASE_H, y=col_y, r=14).cut(hole), "dark")
    m.add("head", hollow_box(W, D, TOP_H, 2.5, z0=H - TOP_H, r=18).cut(hole), "dark")
    m.add("lid", cq.Workplane("XY").workplane(offset=H).center(0, col_y)
          .box(W - 20, COL_D - 14, 6, centered=(True, True, False)).edges("|Z").fillet(8)
          .faces(">Z").edges().fillet(2), "dark")
    tank = (cq.Workplane("XY").workplane(offset=BASE_H + 30).center(0, col_y)
            .box(W - 30, COL_D - 22, 170, centered=(True, True, False)).edges("|Z").fillet(10)
            .faces(">Z").shell(-2.5))
    m.add("water_tank", tank, "clear")
    m.add("hot_plate", cq.Workplane("XY").workplane(offset=BASE_H).center(0, -25)
          .circle(52).extrude(4).edges(">Z").fillet(1.5), "steel")
    # water tube and heating element: two loops pressed side by side under the plate
    m.add("water_tube", cq.Solid.makeTorus(45, 6, pnt=cq.Vector(0, -25, 24)), "alu")
    m.add("heating_element", cq.Solid.makeTorus(45, 4, pnt=cq.Vector(0, -25, 13.9)), "copper")
    m.add("check_valve", cq.Workplane("XY").workplane(offset=14).center(0, 58)
          .circle(9).extrude(20).edges().fillet(2), "red")
    m.add("riser", cq.Workplane("XY").workplane(offset=8).center(*riser_xy)
          .circle(5).circle(3.5).extrude(282), "alu")
    cone = cq.Solid.makeCone(50, 22, 70, pnt=cq.Vector(0, -25, H - TOP_H - 75), dir=cq.Vector(0, 0, 1))
    inner = cq.Solid.makeCone(47, 19, 70, pnt=cq.Vector(0, -25, H - TOP_H - 72), dir=cq.Vector(0, 0, 1))
    m.add("filter_basket", cone.cut(inner), "yellow")
    outer = cq.Solid.makeCone(48, 40, 140, pnt=cq.Vector(0, -25, BASE_H + 4), dir=cq.Vector(0, 0, 1))
    inner = cq.Solid.makeCone(45.5, 37.5, 140, pnt=cq.Vector(0, -25, BASE_H + 6.5), dir=cq.Vector(0, 0, 1))
    m.add("carafe", outer.cut(inner), "clear")
    return m


# ---------------------------------------------------------------- desk fan
def _along_y(shape, y0=0.0, z=0.0):
    """Lay a Z-axis part along Y: local z becomes y0 + z (the motor sits at +Y,
    the fan blows towards -Y). Getting this sign wrong put the motor in front of
    the blades - check() reported ten overlaps."""
    return shape.rotate((0, 0, 0), (1, 0, 0), -90).translate((0, y0, z))


def _guard(yc, sign, rim_y, depth, z_axis, rings=(40, 80, 115, 150), spokes=18, wire=1.4):
    """Domed wire guard: rings on a parabolic dome plus swept spokes. sign -1 = front."""
    R = 166.0

    def y(r):
        return yc + sign * (rim_y + depth * (1 - (r / R) ** 2))

    parts = [cq.Solid.makeTorus(R, wire + 0.4, pnt=cq.Vector(0, yc + sign * rim_y, z_axis),
                                dir=cq.Vector(0, 1, 0))]
    for r in rings:
        parts.append(cq.Solid.makeTorus(r, wire, pnt=cq.Vector(0, y(r), z_axis), dir=cq.Vector(0, 1, 0)))
    r0 = rings[0]
    for k in range(spokes):
        a = 2 * math.pi * k / spokes
        pts = [cq.Vector(r * math.cos(a), y(r), z_axis + r * math.sin(a))
               for r in [r0 + (R - r0) * f for f in (0, 0.25, 0.5, 0.75, 1.0)]]
        path = cq.Wire.assembleEdges([cq.Edge.makeSpline(pts)])
        prof = cq.Wire.makeCircle(wire * 0.9, pts[0], path.tangentAt(0))
        parts.append(cq.Solid.sweep(prof, [], path))
    return cq.Compound.makeCompound(parts)


def desk_fan():
    ZA = 330.0                       # motor axis height
    YC = -45.0                       # blade plane
    m = Model("desk_fan", __doc__)
    m.add("base", cq.Workplane("XY").circle(130).extrude(25).edges().fillet(8).translate((0, 60, 0)), "white")
    m.add("stand", cyl(14, 237, z=25, y=75), "white")
    m.add("tilt_joint", cq.Workplane("XY").workplane(offset=262).center(0, 75)
          .box(40, 40, 13, centered=(True, True, False)).edges("|Z").fillet(6), "grey")
    housing = (cq.Workplane("XY").circle(55).extrude(110).faces("<Z").shell(-2.5)
               .faces(">Z").edges().fillet(10))
    m.add("motor_housing", _along_y(housing.val(), 20, ZA), "white")
    m.add("front_cover", _along_y(cq.Workplane("XY").circle(55).circle(6).extrude(3).val(), 17, ZA), "white")
    m.add("stator", _along_y(cq.Workplane("XY").workplane(offset=30).circle(50).circle(34)
                             .extrude(40).val(), 20, ZA), "copper")
    m.add("rotor", _along_y(cq.Workplane("XY").workplane(offset=32).circle(32).circle(4)
                            .extrude(36).val(), 20, ZA), "steel")
    m.add("shaft", _along_y(cyl(4, 195, z=-90).val(), 20, ZA), "steel")
    for name, z0 in (("bearing_front", 5.0), ("bearing_rear", 90.0)):
        m.add(name, _along_y(cq.Workplane("XY").workplane(offset=z0).circle(11).circle(4)
                             .extrude(7).val(), 20, ZA), "light")
    hub = cq.Workplane("XY").circle(30).circle(4).extrude(24).edges().fillet(2)
    m.add("blade_hub", _along_y(hub.val(), YC - 12, ZA), "grey")
    blades = []
    for k in range(3):
        # pitch from the rotation plane: 34 deg at the root, 16 deg at the tip
        b = twisted_blade(26, 150, 55, 95, 34, 16, 2.2, sections=5, sweep_deg=-12)
        b = b.rotate((0, 0, 0), (0, 0, 1), 120 * k)
        blades.append(_along_y(b, YC, ZA))
    m.add("blades", blades, "clear")
    m.allow("blades", "blade_hub")
    spinner = cq.Solid.makeSphere(26, angleDegrees1=0, angleDegrees2=90)
    m.add("spinner", spinner.rotate((0, 0, 0), (1, 0, 0), 90).translate((0, YC - 12, ZA)), "grey")
    m.allow("shaft", "rotor")
    m.allow("shaft", "blade_hub")
    m.allow("shaft", "spinner")              # the spinner screws onto the shaft end
    m.add("guard_rear", _guard(YC, +1, 11, 45, ZA), "light")
    m.add("guard_front", _guard(YC, -1, 11, 40, ZA, rings=(35, 75, 115, 150)), "light")
    return m


# ---------------------------------------------------------------- hair dryer
def hair_dryer():
    m = Model("hair_dryer", __doc__)
    R, wall = 40.0, 2.5
    y_front, y_rear = -80.0, 110.0
    L = y_rear - y_front
    zc = 230.0                                       # barrel axis height (handle below)

    def barrel(r, extra=0.0):
        # the XZ workplane's normal is -Y: offset 80 puts it at y = -80, and a
        # NEGATIVE extrude runs towards +Y (the first version ran the barrel backwards)
        return (cq.Workplane("XZ").workplane(offset=-y_front + extra).center(0, zc)
                .circle(r).extrude(-(L + 2 * extra)))

    def handle(w, d, h, z_bot):
        return (cq.Workplane("XY").workplane(offset=z_bot).center(0, 70)
                .box(w, d, h, centered=(True, True, False)).edges("|Z").fillet(min(w, d) / 2 - 0.5))

    outer = barrel(R).union(handle(40, 34, zc - 20, 20))
    inner = barrel(R - wall, extra=5).union(handle(40 - 2 * wall, 34 - 2 * wall, zc - 20, 20 + wall))
    shell = outer.cut(inner)
    left = shell.intersect(cq.Workplane("XY").box(200, 600, 600, centered=(False, True, False))
                           .translate((-200, 0, 0)))
    right = shell.intersect(cq.Workplane("XY").box(200, 600, 600, centered=(False, True, False)))
    m.add("housing_left", left, "dark")
    m.add("housing_right", right, "dark")
    m.allow("housing_left", "housing_right")

    def on_axis(s, y0):
        """Z-axis part -> on the barrel axis, pointing -Y (air leaves at the front)."""
        return s.rotate((0, 0, 0), (1, 0, 0), 90).translate((0, y0, zc))

    m.add("motor", on_axis(cq.Workplane("XY").circle(15).extrude(38).edges().fillet(2).val(), 105), "steel")
    hub = cq.Workplane("XY").circle(12).extrude(12).val()
    blades = [twisted_blade(11, 35.5, 10, 16, 40, 28, 1.2, z=6).rotate((0, 0, 0), (0, 0, 1), 360 * k / 7)
              for k in range(7)]
    m.add("impeller", [on_axis(s, 62) for s in [hub] + blades], "grey")
    plate_a = cq.Workplane("XY").box(56, 1.0, 90).val()
    plate_b = cq.Workplane("XY").box(1.0, 56, 90).val()
    frame = plate_a.fuse(plate_b).translate((0, 0, 45))
    m.add("heater_frame", on_axis(frame, 45), "white")
    m.add("heater_coil", on_axis(coil(31.5, 0.6, 3.0, 84, z0=3), 45), "orange")
    m.add("thermostat", cq.Workplane("XY").box(8, 6, 4).val().translate((0, 52, zc + 33.5)), "blue")
    m.add("switch", cq.Workplane("XY").box(10, 6, 22).val().translate((0, 59, 150)), "red")
    m.add("cable", cyl(3.5, 20, z=0, y=70), "rubber")          # strain-relief stub; the dryer stands on it
    grille = cq.Workplane("XY").circle(R - 2.6).extrude(2)
    grille = grille.cut(cq.Workplane("XY").rarray(5.0, 5.0, 14, 14).circle(1.8).extrude(2)
                        .intersect(cq.Workplane("XY").circle(R - 6).extrude(2)))
    m.add("inlet_grille", on_axis(grille.val(), y_rear - 3), "grey")
    # concentrator: round 40 -> slot 70 x 14 over 55 mm, as outer minus inner loft
    o = (cq.Workplane("XY").circle(R).workplane(offset=55).rect(72, 16).loft())
    i = (cq.Workplane("XY").workplane(offset=-1).circle(R - 2).workplane(offset=57).rect(68, 12).loft())
    nozzle = o.cut(i).val().rotate((0, 0, 0), (1, 0, 0), 90).translate((0, y_front, zc))
    m.add("nozzle", nozzle, "dark")
    m.allow("cable", "housing_left")
    m.allow("cable", "housing_right")
    return m
