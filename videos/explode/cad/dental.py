"""Brief 10: head of an air-turbine dental handpiece.

SCHEMATIC, at plausible scale: an 11 mm head, a ~7 mm turbine wheel with
tangential buckets (impulse-type - whether a given product is impulse or
reaction is one of the brief's open questions), a hollow spindle holding a
1.6 mm bur, two miniature ball bearings in O-rings, a push-button cap, and the
drive-air and spray channels in the neck. Verify every dimension against one
real handpiece before it is quoted.

The air channels are drilled through the head wall in reality, so the channel
tubes are declared as touching the housing.
"""
import math

import cadquery as cq

from .common import Model, ball, cyl, ring

NECK = 24.0          # only the start of the neck: the head is what the video is about


def _bearing(m, prefix, z0):
    m.add(f"{prefix}_outer", ring(3.2, 2.45, 2.0, z=z0), "steel")
    m.add(f"{prefix}_inner", ring(1.55, 1.0, 2.0, z=z0), "steel")
    r_pitch, rb = 2.0, 0.42
    balls = [ball(rb, r_pitch * math.cos(a), r_pitch * math.sin(a), z0 + 1.0)
             for a in (2 * math.pi * k / 7 for k in range(7))]
    m.add(f"{prefix}_balls", balls, "light")
    m.add(f"{prefix}_o_ring", cq.Solid.makeTorus(3.85, 0.55, pnt=cq.Vector(0, 0, z0 + 1.0)), "rubber")


def _rotor(n=12):
    wheel = cyl(3.6, 2.4, z=4.8).cut(cyl(1.0, 2.4, z=4.8))
    for k in range(n):
        bucket = (cq.Workplane("XY").workplane(offset=4.8).center(3.25, 0.0)
                  .box(1.3, 0.9, 2.4, centered=(True, True, False))
                  .rotate((3.25, 0, 0), (0, 0, 1), 35)
                  .rotate((0, 0, 0), (0, 0, 1), 360.0 * k / n))
        wheel = wheel.cut(bucket)
    return wheel


def turbine_handpiece():
    m = Model("turbine_handpiece", __doc__)
    head = cyl(5.5, 12.5).cut(cyl(4.5, 11.5, z=1.0)).cut(cyl(1.25, 1.0))   # open top, bur hole below
    neck = (cq.Workplane("YZ").workplane(offset=4.0).center(0, 6.0).circle(4.0).extrude(NECK)
            .cut(cq.Workplane("YZ").workplane(offset=4.0).center(0, 6.0).circle(3.2).extrude(NECK)))
    housing = head.union(neck).cut(cyl(4.5, 11.5, z=1.0))
    m.add("head_housing", housing, "steel")
    m.add("cap", cyl(5.5, 1.2, z=12.5).edges(">Z").fillet(0.5), "light")
    m.add("turbine_rotor", _rotor(), "brass")
    m.add("spindle", ring(1.0, 0.8, 9.6, z=1.6), "steel")
    m.allow("spindle", "turbine_rotor")                  # pressed in
    m.allow("spindle", "lower_bearing_inner")
    m.allow("spindle", "upper_bearing_inner")
    _bearing(m, "lower_bearing", 1.6)
    _bearing(m, "upper_bearing", 9.0)
    bur = cyl(0.8, 18.5, z=-8.0).union(
        cq.Workplane("XY").add(cq.Solid.makeCone(0.55, 0.9, 3.0, pnt=cq.Vector(0, 0, -11.0))))
    m.add("bur", bur, "yellow")
    m.allow("bur", "spindle")                            # friction grip in the spindle bore
    for name, y, z, r in (("drive_air_channel", 1.2, 6.0, 0.7), ("spray_channel", -1.6, 4.6, 0.35)):
        tube = (cq.Workplane("YZ").workplane(offset=4.0).center(y, z).circle(r).extrude(NECK))
        m.add(name, tube, "blue" if "air" in name else "clear")
        m.allow(name, "head_housing")
    return m
