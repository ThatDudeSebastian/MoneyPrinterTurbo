"""Brief 14: a rubber-sprung (resilient) railway wheel next to a monobloc wheel.

SCHEMATIC. This shows the principle the Eschede investigation is about - a
steel tyre carried on rubber elements around a wheel centre, held by a clamp
ring - next to the one-piece wheel that replaced it. It is NOT the as-built
design of any wheel type: the element count, the section shapes and every
dimension except the nominal running diameter are placeholders. The 920 mm
new-wheel diameter is an assumption to verify against the reports before it
is said on screen. Lying flat (axle along Z) so the parts can explode upward.
"""
import math

import cadquery as cq

from .common import Model, revolve_profile

R_RUN = 460.0                # nominal running radius, 920 mm diameter - VERIFY


def _tyre():
    # tread from R_RUN outward-in; flange on the inner side (z high = inside of the track)
    return revolve_profile([(410, 0), (R_RUN, 0), (R_RUN, 110), (R_RUN + 28, 118),
                            (R_RUN + 28, 135), (430, 135), (430, 125), (410, 125)])


def _wheel_centre():
    return revolve_profile([(95, -40), (150, -40), (150, 20), (355, 40), (395, 40), (395, 0),
                            (400, 0), (400, 130), (385, 130), (385, 95), (150, 95), (150, 155),
                            (95, 155)])


def _rubber_elements(n=24, fill=0.62):
    """Ring segments between centre (r 400) and tyre (r 410). Flat blocks would
    poke into the tyre at their corners - model.check() caught exactly that."""
    seg = (cq.Workplane("XZ").polyline([(400.5, 10), (409.5, 10), (409.5, 115), (400.5, 115)])
           .close().revolve(360.0 / n * fill, (0, 0, 0), (0, 1, 0))).val()
    return [seg.rotate((0, 0, 0), (0, 0, 1), 360.0 * k / n) for k in range(n)]


def _clamp_ring():
    return revolve_profile([(385, -14), (432, -14), (432, -1), (385, -1)])


def _monobloc():
    return revolve_profile([(95, -40), (150, -40), (150, 10), (360, 30), (400, 0), (R_RUN, 0),
                            (R_RUN, 110), (R_RUN + 28, 118), (R_RUN + 28, 135), (400, 135),
                            (360, 105), (150, 125), (150, 155), (95, 155)])


def wheels():
    m = Model("wheels", __doc__)
    shift = 1100.0
    m.add("resilient_wheel_centre", _wheel_centre().translate((-shift / 2, 0, 14)), "steel")
    m.add("resilient_rubber_elements", [b.translate((-shift / 2, 0, 14)) for b in _rubber_elements()],
          "rubber")
    m.add("resilient_tyre", _tyre().translate((-shift / 2, 0, 14)), "steel")
    m.add("resilient_clamp_ring", _clamp_ring().translate((-shift / 2, 0, 14)), "dark")
    m.add("monobloc_wheel", _monobloc().translate((shift / 2, 0, 14)), "steel")
    return m
