"""Brief 04: a deep groove ball bearing and the planetary gearbox it secretly is.

bearing_6205 - main dimensions of a 6205 (d 25, D 52, B 15) and its common
internal design (9 balls of 5/16" = 7.938 mm, pitch diameter (d+D)/2). Shoulder
heights, cage and seal shapes are simplified. Check against a catalogue
(SKF/Schaeffler) before quoting numbers on screen.

planetary - module 1.5, sun 18 / planets 3 x 18 / ring 54, so the ring is
exactly sun + 2 planets and (z_sun + z_ring) / 3 = 24 is an integer: three
equally spaced planets mesh. The teeth are real involutes; check() proves every
mesh is clearance, not interpenetration (a planet half a tooth off overlaps by
~85 mm^3).

Same colour roles in both, so the video can recolour one into the other:
inner ring = sun, balls = planets, cage = carrier, outer ring = ring gear.
"""
import math

import cadquery as cq

from .common import Model, ball, cyl, ring, ring_gear, spur_gear

D_BALL = 7.938


def _ring_with_groove(r_in, r_out, width, groove_r, pitch_r):
    body = ring(r_out, r_in, width, z=-width / 2)
    groove = cq.Solid.makeTorus(pitch_r, groove_r)
    return body.cut(cq.Workplane("XY").add(groove)).edges().fillet(0.5)


def bearing_6205():
    d, D, B, n = 25.0, 52.0, 15.0, 9
    pitch_r = (d + D) / 4                        # 19.25
    r_ball = D_BALL / 2 - 0.005                  # 5 um radial play per side, like a C0 bearing
    groove_r = 0.52 * D_BALL                     # osculation 52 %
    m = Model("bearing_6205", __doc__)
    m.add("outer_ring", _ring_with_groove(21.6, D / 2, B, groove_r, pitch_r), "steel")
    m.add("inner_ring", _ring_with_groove(d / 2, 17.0, B, groove_r, pitch_r), "steel")
    for k in range(n):
        a = 2 * math.pi * k / n
        m.add(f"ball_{k + 1}", ball(r_ball, pitch_r * math.cos(a), pitch_r * math.sin(a), 0), "light")
    cage = ring(pitch_r + 1.3, pitch_r - 1.3, 5.0, z=-2.5)
    for k in range(n):
        a = 2 * math.pi * k / n
        cage = cage.cut(cq.Workplane("XY").add(
            ball(r_ball + 0.25, pitch_r * math.cos(a), pitch_r * math.sin(a), 0)))
    m.add("cage", cage, "brass")
    for side, z in (("seal_front", 6.0), ("seal_back", -6.8)):
        m.add(side, ring(21.3, 17.2, 0.8, z=z), "red")
    return m


def planetary():
    mod, zs, zp, zr, w = 1.5, 18, 18, 54, 10.0
    a = mod * (zs + zp) / 2                      # centre distance 27 mm
    bl = 0.06                                    # backlash, mm at the pitch circle
    m = Model("planetary", __doc__)
    m.add("sun", spur_gear(mod, zs, w, bore=8, backlash=bl), "steel")
    m.add("sun_shaft", cyl(3.95, 40, z=-2), "dark")
    m.allow("sun", "sun_shaft")
    # ring gear turned half a ring pitch so it has a TOOTH where each planet has a gap
    m.add("ring_gear", ring_gear(mod, zr, w, rim=4, phase_deg=180 / zr, backlash=bl), "steel")
    carrier = cyl(33, 3, z=-4).cut(cyl(5, 3, z=-4))
    m.add("carrier", carrier, "brass")
    m.add("output_shaft", cyl(5, 25, z=-29), "dark")     # butts against the carrier
    for k in range(3):
        psi = 360.0 * k / 3
        # half a planet pitch, so a gap faces the sun tooth on the centre line
        planet = spur_gear(mod, zp, w, bore=6, backlash=bl, phase_deg=180 / zp)
        planet = planet.translate((a, 0, 0)).rotate((0, 0, 0), (0, 0, 1), psi)
        m.add(f"planet_{k + 1}", planet, "light")
        pin = cyl(2.98, 15, z=-4, x=a).rotate((0, 0, 0), (0, 0, 1), psi)
        m.add(f"pin_{k + 1}", pin, "dark")
        m.allow(f"pin_{k + 1}", "carrier")
    return m
