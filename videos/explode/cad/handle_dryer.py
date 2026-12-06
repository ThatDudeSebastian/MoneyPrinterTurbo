"""Brief 11: a hair dryer with the motor in the handle and a ring-shaped head.

A PRINCIPLE MODEL of an architecture, not a copy of any product. What is
publicly documented for this class of dryer, and modelled here:

- motor + impeller in the handle (balance: the heavy part sits near the wrist),
  wrapped in acoustic silencers, with the inlet filter at the handle's foot
- a hollow, ring-shaped head: air is blown out of a narrow annular slot around a
  central hole and drags extra room air through that hole ("air amplification")
- a two-stage ("double-stacked") heater in the annular duct, a thermistor for
  closed-loop temperature control, and thermal fuses near the outlet

Everything else - every dimension, the blade and vane counts, the heater
geometry, the board, the button layout, the attachment - is an ASSUMPTION
chosen to be plausible. The shape is deliberately generic (round handle,
plain cylindrical head) and does not reproduce any product's appearance.

Air path, bottom to top: filter -> impeller -> diffuser vanes -> past the
motor -> up the handle -> into the head's annular chamber -> through both heater
stages -> out of the annular slot at the front.

Axes: handle along Z, head axis along Y, air leaves towards -Y.
"""
import math

import cadquery as cq

from .common import Model, coil, cyl, ring, twisted_blade

ZH = 230.0                 # head axis height
HY = 12.0                  # handle axis y (behind the head centre)
R_HO, R_HI = 22.0, 20.0    # handle shell outer / inner radius
R_SO, R_SI = 45.0, 43.0    # head outer shell outer / inner radius
R_TO, R_TI = 22.0, 20.5    # head inner tube (the hole) outer / inner radius
Y_FRONT, Y_REAR = -35.0, 35.0


def _y(shape):
    """Z-axis part -> along the head axis: local z becomes +y, centred at height ZH."""
    if isinstance(shape, cq.Workplane):
        shape = shape.val()
    return shape.rotate((0, 0, 0), (1, 0, 0), -90).translate((0, 0, ZH))


def _h(wp):
    """Handle-local part (axis at x=0, y=0) -> onto the handle axis."""
    return wp.translate((0, HY, 0))


def _split(shape):
    half = 300.0
    left = shape.intersect(cq.Workplane("XY").box(half, 2 * half, 2 * half).translate((-half / 2, 0, 0)))
    right = shape.intersect(cq.Workplane("XY").box(half, 2 * half, 2 * half).translate((half / 2, 0, 0)))
    return left, right


def handle_motor_dryer():
    m = Model("handle_motor_dryer", __doc__)

    # ---------------- handle: shells, filter, cable
    shell = ring(R_HO, R_HI, ZH - 30 - 40, z=40).edges("<Z").chamfer(0.8)
    left, right = _split(_h(shell))
    m.add("handle_shell_left", left, "dark")
    m.add("handle_shell_right", right, "dark")
    m.allow("handle_shell_left", "handle_shell_right")
    filt = ring(R_HO, R_HI + 0.5, 38, z=2)
    holes = []
    for row in range(7):
        z = 6 + row * 4.6
        for k in range(24):
            a = 360.0 * (k + 0.5 * (row % 2)) / 24
            holes.append(cq.Solid.makeCylinder(1.2, 6, cq.Vector(R_HI - 1, 0, z), cq.Vector(1, 0, 0))
                         .rotate((0, 0, 0), (0, 0, 1), a))
    filt = filt.cut(cq.Workplane("XY").add(cq.Compound.makeCompound(holes)))
    m.add("inlet_filter", _h(filt), "light")
    m.add("filter_end_cap", _h(ring(R_HO, 4.2, 2.0)).edges(">Z or <Z").chamfer(0.4), "dark")
    m.add("cable_strain_relief", _h(cyl(4.0, 8.0, z=-6)), "rubber")
    m.allow("cable_strain_relief", "filter_end_cap")

    # ---------------- handle: fan stage
    hub = cyl(7.0, 10.0, z=45).cut(cyl(1.5, 10, z=45)).edges(">Z").fillet(2)
    blades = [twisted_blade(6.5, 18.6, 8, 11, 48, 30, 1.0, z=50, sections=4, sweep_deg=10)
              .rotate((0, 0, 0), (0, 0, 1), 360.0 * k / 9) for k in range(9)]
    imp = hub
    for b in blades:
        imp = imp.union(cq.Workplane("XY").add(b))
    m.add("impeller", _h(imp), "steel")
    vanes = ring(19.8, 18.5, 10, z=57).union(ring(9.5, 8.0, 10, z=57))
    for k in range(11):
        v = (cq.Workplane("XY").workplane(offset=57).center(14, 0).box(9.4, 1.0, 10, centered=(True, True, False))
             .rotate((14, 0, 0), (1, 0, 0), 0).rotate((0, 0, 0), (0, 0, 1), 360.0 * k / 11 + 12))
        vanes = vanes.union(v.rotate((0, 0, 62), (0, 0, 1), 0))
    m.add("diffuser_vanes", _h(vanes.intersect(cyl(19.8, 10, z=57))), "grey")

    # ---------------- handle: motor
    can = ring(13.0, 12.0, 40, z=68).union(ring(13.0, 1.7, 1.0, z=68))
    m.add("motor_can", _h(can), "steel")
    m.add("motor_stator", _h(ring(11.9, 7.5, 20, z=75)), "copper")
    m.add("motor_rotor", _h(ring(6.5, 1.5, 16, z=77)), "grey")
    m.add("shaft", _h(cyl(1.5, 60, z=46)), "steel")
    m.allow("shaft", "impeller")
    m.allow("shaft", "motor_rotor")
    for name, z in (("bearing_lower", 70.0), ("bearing_upper", 100.0)):
        m.add(name, _h(ring(4.0, 1.5, 3.0, z=z)), "light")
        m.allow(name, "shaft")
    m.add("silencer_lower", _h(ring(19.5, 14.0, 18, z=70)), "rubber")
    m.add("silencer_upper", _h(ring(19.5, 14.0, 14, z=92)), "rubber")
    m.add("control_board", _h(ring(19.0, 5.0, 1.6, z=112)), "green")
    # buttons: two on the back of the handle, a cold-shot trigger on the front
    for name, z, y_out in (("button_heat", 128.0, 1), ("button_speed", 145.0, 1), ("button_cold_shot", 160.0, -1)):
        y0 = HY + y_out * (R_HO + 0.3) + (0 if y_out > 0 else -1.8)
        btn = cq.Workplane("XY").box(7, 1.8, 12, centered=(True, False, True)).edges("|Y").fillet(2.5)
        m.add(name, btn.translate((0, y0, z)), "blue" if name != "button_cold_shot" else "red")

    # ---------------- head
    outer = _y(ring(R_SO, R_SI, Y_REAR - Y_FRONT, z=Y_FRONT))
    hole = cq.Solid.makeCylinder(R_HO + 0.2, 60, cq.Vector(0, HY, ZH - 60), cq.Vector(0, 0, 1))
    m.add("head_outer_shell", outer.cut(hole), "dark")
    m.add("head_inner_tube", _y(ring(R_TO, R_TI, Y_REAR - Y_FRONT + 6, z=Y_FRONT - 3)), "dark")
    m.add("rear_cap", _y(ring(R_SO, R_TO + 0.05, 3.0, z=Y_REAR).edges(">Z").chamfer(0.5)), "dark")
    # annular outlet: the lip stops 2.5 mm short of the inner tube - that gap is the slot
    lip = _y(ring(R_SO, R_TO + 2.5, 3.0, z=Y_FRONT - 3))
    m.add("outlet_lip", lip, "dark")
    m.add("attachment_magnet", _y(ring(R_SI - 0.05, 40.0, 1.0, z=Y_FRONT)), "grey")

    # two heater stages wound on a carrier: rings + radial ribs at both ends
    def carrier_end(y0):
        g = ring(R_SI - 1.0, R_SI - 3.0, 1.0).union(ring(R_TO + 3.0, R_TO + 1.0, 1.0))
        for k in range(6):
            g = g.union(cq.Workplane("XY").center((R_TO + R_SI) / 2, 0)
                        .box(R_SI - R_TO - 4, 1.2, 1.0, centered=(True, True, False))
                        .rotate((0, 0, 0), (0, 0, 1), 60.0 * k))
        return g.translate((0, 0, y0))
    carrier = carrier_end(-34.0).union(carrier_end(-12.0))
    m.add("heater_carrier", _y(carrier), "white")
    m.add("heater_stage_1", _y(coil(29.0, 0.5, 2.2, 18.0, z0=-31.0)), "orange")
    m.add("heater_stage_2", _y(coil(35.0, 0.5, 2.2, 18.0, z0=-31.0)), "orange")
    # sensors in the annulus, between the outer coil (r 35.5) and the shell (r 43)
    bead = cq.Solid.makeSphere(1.2, cq.Vector(0, -28.0, ZH + 39.5))
    stalk = cq.Solid.makeCylinder(0.4, 3.0, cq.Vector(0, -28.0, ZH + 40.4), cq.Vector(0, 0, 1))
    m.add("thermistor", [bead, stalk], "red")
    m.allow("thermistor", "head_outer_shell")
    for i, a in enumerate((-60.0, 60.0), 1):
        r = 39.5
        fuse = cq.Solid.makeCylinder(1.5, 6.0, cq.Vector(r * math.sin(math.radians(a)), -23.0,
                                                          ZH - r * math.cos(math.radians(a))),
                                     cq.Vector(0, 1, 0))
        m.add(f"thermal_fuse_{i}", fuse, "yellow")

    # magnetic concentrator attachment: round 90 mm -> slot 64 x 12 over 34 mm
    o = cq.Workplane("XY").circle(R_SO).workplane(offset=34).rect(64, 12).loft()
    i = cq.Workplane("XY").workplane(offset=-0.5).circle(R_SO - 2).workplane(offset=35).rect(60, 8).loft()
    conc = o.cut(i).val().rotate((0, 0, 0), (1, 0, 0), 90).translate((0, Y_FRONT - 3, ZH))
    m.add("attachment_concentrator", conc, "dark")
    return m
