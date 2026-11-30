"""Shared building blocks for the CAD models: assembly container, checks, and the
geometry that several models need (involute gears, twisted blades, swept coils).

Units are millimetres throughout, Z is up - the same as an NX export, so
step2glb.py and the explode plans treat these exactly like real CAD.

Every model returns a `Model`. `check()` is what makes a model trustworthy
enough to animate: a solid that is invalid, empty, or that silently runs
through its neighbour looks fine assembled and falls apart the moment the
explosion starts - the CAD version of the hub-off-axis bug in the fan scene.
"""
import math
from dataclasses import dataclass, field

import cadquery as cq

# CAD colours only - explode plans assign the real materials. Kept distinct so a
# raw GLB is still readable in a viewer.
COL = {
    "dark": (0.10, 0.10, 0.11), "grey": (0.45, 0.46, 0.48), "light": (0.80, 0.80, 0.82),
    "steel": (0.62, 0.63, 0.65), "alu": (0.85, 0.86, 0.88), "brass": (0.80, 0.62, 0.30),
    "copper": (0.75, 0.42, 0.25), "red": (0.75, 0.15, 0.10), "blue": (0.20, 0.45, 0.80),
    "yellow": (0.90, 0.75, 0.20), "green": (0.20, 0.55, 0.30), "clear": (0.80, 0.90, 0.95),
    "white": (0.92, 0.92, 0.90), "rubber": (0.06, 0.06, 0.06), "orange": (0.90, 0.45, 0.10),
}


@dataclass
class Model:
    name: str
    doc: str                                     # what it shows, and what is assumed
    parts: list = field(default_factory=list)    # (name, cq.Shape, rgb)
    touching: set = field(default_factory=set)   # frozenset pairs allowed to overlap
    max_overlap: float = 0.0                     # mm^3 tolerated for any pair (meshing tolerance)

    def add(self, name, obj, color="grey"):
        if any(n == name for n, _, _ in self.parts):
            raise ValueError(f"{self.name}: duplicate part name {name!r}")
        self.parts.append((name, shape(obj), COL.get(color, color)))
        return self

    def allow(self, a, b):
        """Declare a real contact or press fit: a and b may share volume."""
        self.touching.add(frozenset((a, b)))
        return self

    def assembly(self):
        assy = cq.Assembly(name=self.name)
        for name, shp, rgb in self.parts:
            assy.add(shp, name=name, color=cq.Color(*rgb))
        return assy


def shape(obj):
    """Workplane / Shape / list -> one Shape (a compound if there are several)."""
    if isinstance(obj, cq.Workplane):
        vals = [v for v in obj.vals() if isinstance(v, cq.Shape)]
    elif isinstance(obj, (list, tuple)):
        vals = [shape(o) for o in obj]
    else:
        vals = [obj]
    if not vals:
        raise ValueError("empty geometry")
    return vals[0] if len(vals) == 1 else cq.Compound.makeCompound(vals)


def check(model, overlap_tol=None):
    """[(severity, message)] - 'error' for invalid/empty parts and undeclared overlaps."""
    out = []
    tol = model.max_overlap if overlap_tol is None else overlap_tol
    vols = {}
    for name, shp, _ in model.parts:
        if not shp.isValid():
            out.append(("error", f"{name}: invalid solid"))
        v = shp.Volume()
        vols[name] = v
        if v <= 1e-6:
            out.append(("error", f"{name}: zero volume"))
    items = model.parts
    for i, (a, sa, _) in enumerate(items):
        ba = sa.BoundingBox()
        for b, sb, _ in items[i + 1:]:
            bb = sb.BoundingBox()
            if (ba.xmax < bb.xmin or bb.xmax < ba.xmin or ba.ymax < bb.ymin or
                    bb.ymax < ba.ymin or ba.zmax < bb.zmin or bb.zmax < ba.zmin):
                continue
            if frozenset((a, b)) in model.touching:
                continue
            try:
                ov = sa.intersect(sb).Volume()
            except Exception as e:                       # boolean failure is itself a finding
                out.append(("error", f"{a} / {b}: intersection failed ({e})"))
                continue
            if ov > tol:
                out.append(("error", f"{a} / {b}: overlap {ov:.3f} mm^3 "
                                     f"({100 * ov / min(vols[a], vols[b]):.2f} % of the smaller)"))
    return out


# ---------------------------------------------------------------- primitives
def ring(r_out, r_in, h, z=0.0):
    return cq.Workplane("XY").workplane(offset=z).circle(r_out).circle(r_in).extrude(h)


def cyl(r, h, z=0.0, x=0.0, y=0.0):
    return cq.Workplane("XY").workplane(offset=z).center(x, y).circle(r).extrude(h)


def revolve_profile(pts, axis="Z"):
    """Closed (r, z) polygon revolved 360 deg about Z - for rotationally symmetric parts.
    pts are (radius, height); the profile is drawn in the XZ plane."""
    wp = cq.Workplane("XZ").polyline(pts).close()
    return wp.revolve(360, (0, 0, 0), (0, 1, 0))


def polar(shp, n, phase_deg=0.0):
    """n copies of a Shape around Z, as a list."""
    return [shp.rotate((0, 0, 0), (0, 0, 1), phase_deg + 360.0 * k / n) for k in range(n)]


# ---------------------------------------------------------------- involute gears
def _inv(a):
    return math.tan(a) - a


def gear_outline(m, z, pa_deg=20.0, addendum=1.0, dedendum=1.25, backlash=0.0, n_flank=14):
    """Closed polyline of an external involute spur gear, tooth 0 centred on +X.

    backlash thins every tooth by that arc length at the pitch circle, so two
    gears at the exact centre distance do not touch - which is what lets
    model.check() prove the teeth actually mesh instead of interpenetrate.
    """
    pa = math.radians(pa_deg)
    r = m * z / 2
    rb = r * math.cos(pa)
    ra = r + addendum * m
    rf = r - dedendum * m
    half = math.pi / (2 * z) + _inv(pa) - backlash / (2 * r)   # half tooth angle at the base circle
    r0 = max(rb, rf)
    radii = [r0 + (ra - r0) * (i / n_flank) ** 1.4 for i in range(n_flank + 1)]

    def ang(rr):
        if rr <= rb:
            return half
        return half - _inv(math.acos(rb / rr))

    pts = []
    for k in range(z):
        c = 2 * math.pi * k / z
        flank = [(rr, ang(rr)) for rr in radii]
        if rf < rb:
            pts.append(_p(rf, c - half))
        pts += [_p(rr, c - a) for rr, a in flank]
        tip = ang(ra)
        pts += [_p(ra, c + t) for t in (-tip * 0.5, 0.0, tip * 0.5)]
        pts += [_p(rr, c + a) for rr, a in reversed(flank)]
        if rf < rb:
            pts.append(_p(rf, c + half))
        nxt = c + 2 * math.pi / z
        pts += [_p(rf, c + half + (nxt - half - c - half) * f) for f in (0.33, 0.66)]
    return pts


def _p(r, a):
    return (r * math.cos(a), r * math.sin(a))


def spur_gear(m, z, width, bore=0.0, z0=0.0, phase_deg=0.0, **kw):
    g = cq.Workplane("XY").workplane(offset=z0).polyline(gear_outline(m, z, **kw)).close().extrude(width)
    if bore:
        g = g.cut(cyl(bore / 2, width, z0))
    return g.rotate((0, 0, 0), (0, 0, 1), phase_deg)


def ring_gear(m, z, width, rim, z0=0.0, phase_deg=0.0, backlash=0.0):
    """Internal gear: an annulus minus a cutter shaped like an external gear with
    the addendum and dedendum swapped (so the ring's root clears the planets' tips)."""
    cutter = (cq.Workplane("XY").workplane(offset=z0 - 1)
              .polyline(gear_outline(m, z, addendum=1.25, dedendum=1.0, backlash=-backlash))
              .close().extrude(width + 2))
    r_out = m * z / 2 + 1.25 * m + rim
    return cyl(r_out, width, z0).cut(cutter).rotate((0, 0, 0), (0, 0, 1), phase_deg)


# ---------------------------------------------------------------- blades & coils
def twisted_blade(r_root, r_tip, chord_root, chord_tip, angle_root, angle_tip,
                  thick, z=0.0, sections=4, sweep_deg=0.0):
    """A radial blade along +X: thin rounded sections in planes x = r, each turned
    by its pitch angle (deg from the XY plane) and lofted. Good for fan, impeller
    and propeller blades where the look matters more than the exact aerofoil."""
    wires = []
    for i in range(sections):
        f = i / (sections - 1)
        r = r_root + (r_tip - r_root) * f
        c = chord_root + (chord_tip - chord_root) * f
        a = angle_root + (angle_tip - angle_root) * f
        sk = (cq.Sketch().slot(max(c - thick, 0.1), thick, angle=0))       # rounded-end strip
        w = (cq.Workplane("YZ").workplane(offset=r).center(0, z)
             .placeSketch(sk.moved(cq.Location(cq.Vector(0, 0, 0), cq.Vector(0, 0, 1), a))))
        wire = w._getFaces()[0].outerWire()
        if sweep_deg:
            wire = wire.rotate((0, 0, 0), (0, 0, 1), sweep_deg * f)
        wires.append(wire)
    return cq.Solid.makeLoft(wires, True)


def coil(radius, wire_r, pitch, height, z0=0.0):
    """Helical wire (heater coil, spring) - a circle swept along a helix."""
    helix = cq.Wire.makeHelix(pitch, height, radius).translate((0, 0, z0))
    start = helix.startPoint()
    tangent = helix.tangentAt(0)
    prof = cq.Wire.makeCircle(wire_r, start, tangent)
    return cq.Solid.sweep(prof, [], helix, isFrenet=True)


def ball(r, x, y, z):
    return cq.Solid.makeSphere(r, cq.Vector(x, y, z), angleDegrees1=-90, angleDegrees2=90)
