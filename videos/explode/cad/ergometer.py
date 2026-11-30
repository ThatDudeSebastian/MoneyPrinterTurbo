"""Brief 01: the drivetrain of a generator-braked exercise bike.

SCHEMATIC. Crank with pedals drives a large belt pulley; a poly-V belt steps
the speed up to a small pulley on the flywheel shaft; the flywheel carries the
generator rotor (magnets) inside a stator ring, so the braking torque IS the
electrical load - the point of the brief. Ratios and sizes are typical
(~9:1 belt step-up, 6 kg-class flywheel), not a specific product.

Axes: cranks and flywheel turn about X; the bike faces -Y.
"""
import math

import cadquery as cq

from .common import Model


def _disc(r, w, x0, y, z, r_in=0.0):
    d = cq.Workplane("YZ").workplane(offset=x0).center(y, z).circle(r)
    if r_in:
        d = d.circle(r_in)
    return d.extrude(w)


def _belt(c1, r1, c2, r2, thick, width, x0):
    """Closed belt around two pulleys in the YZ plane (outer hull minus inner hull)."""
    def hull(ra, rb):
        (y1, z1), (y2, z2) = c1, c2
        d = math.hypot(y2 - y1, z2 - z1)
        base = math.atan2(z2 - z1, y2 - y1)
        b = math.acos((ra - rb) / d)
        pts = []
        for a in [base + b + (2 * math.pi - 2 * b) * i / 90 for i in range(91)]:
            pts.append((y1 + ra * math.cos(a), z1 + ra * math.sin(a)))
        for a in [base - b + 2 * b * i / 30 for i in range(31)]:
            pts.append((y2 + rb * math.cos(a), z2 + rb * math.sin(a)))
        return cq.Workplane("YZ").workplane(offset=x0).polyline(pts).close().extrude(width)
    # a polygon's chords cut inside its circle; 0.3 mm clears the sagitta at this
    # point count (the first version overlapped the pulleys by 766 mm^3)
    return hull(r1 + thick, r2 + thick).cut(hull(r1 + 0.3, r2 + 0.3))


def ergometer():
    m = Model("ergometer", __doc__)
    crank_c = (0.0, 300.0)                 # (y, z)
    fly_c = (-330.0, 380.0)
    R_drive, R_small = 135.0, 15.0
    m.add("crank_axle", _disc(10, 170, -85, *crank_c), "steel")
    m.add("drive_pulley", _disc(R_drive, 16, 30, *crank_c, r_in=10.2), "alu")
    m.add("belt", _belt(crank_c, R_drive, fly_c, R_small, 4.0, 14, 31), "rubber")
    m.add("small_pulley", _disc(R_small, 16, 30, *fly_c, r_in=8.2), "steel")
    m.add("flywheel_shaft", _disc(8, 150, -75, *fly_c), "steel")
    m.add("flywheel", _disc(230, 32, -40, *fly_c, r_in=60.2).union(
        _disc(60.2, 32, -40, *fly_c, r_in=8.2)), "dark")
    # generator: magnet ring on the flywheel face, stator ring around it
    mags = []
    for k in range(16):
        a = 360.0 * k / 16
        blk = (cq.Workplane("YZ").workplane(offset=-48).center(0, 200).rect(26, 14).extrude(8)
               .rotate((0, 0, 0), (1, 0, 0), a).translate((0, fly_c[0], fly_c[1])))
        mags.append(blk.val())
    m.add("generator_magnets", mags, "grey")
    m.add("generator_stator", _disc(222, 12, -64, *fly_c, r_in=180), "copper")
    for side, x0, sign in (("left", -85, -1), ("right", 85, 1)):
        arm = (cq.Workplane("YZ").workplane(offset=x0 + (0 if sign > 0 else -14))
               .center(crank_c[0], crank_c[1]).slot2D(190, 34, angle=-90 if sign > 0 else 90).extrude(14)
               .translate((0, 0, -80 * sign)))
        m.add(f"crank_{side}", arm, "alu")
        pedal = (cq.Workplane("XY").box(95, 60, 22).edges("|X").fillet(6)
                 .translate((x0 + sign * 62, crank_c[0], crank_c[1] - 160 * sign)))
        m.add(f"pedal_{side}", pedal, "rubber")
    m.allow("crank_axle", "crank_left")
    m.allow("crank_axle", "crank_right")
    return m
