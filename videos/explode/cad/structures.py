"""Briefs 12, 13, 06: beam profiles, the FEM L-bracket, NACA sections.

tm_profiles - four cross-sections with the SAME length, for the Steiner,
shear-flow and shear-centre shorts. The I-beam uses IPE 200 main dimensions
(h 200, b 100, tw 5.6, tf 8.5, r 12). The channel is a parallel-flange 200 x 75
with UPN-like thicknesses, NOT a standard UPN, which has tapered flanges. A
solid square of the same area as the I-beam is included: same material, same
weight, very different stiffness. Each section's area and Iy are computed from
the CAD face and printed by `python -m cad.structures`, so the numbers on screen
come from the model rather than from memory.

fem_bracket - the same L-bracket twice: a sharp re-entrant corner (stress
singularity, brief 13) and a 5 mm fillet (finite stress).

naca_sections - the NACA 4-digit equations (thickness with the closed-trailing-
edge coefficient -0.1036, mean camber line from m and p) for a 2412 wing
segment and a symmetric 0012, plus a twisted, tapered compressor-style blade
lofted from 4-digit sections. That blade is a 4-digit stand-in for the look,
NOT a 65-series or CDA blade.
"""
import math

import cadquery as cq

from .common import Model

LENGTH = 300.0


def _section(pts):
    return cq.Workplane("XZ").polyline(pts).close()


def ipe_200():
    h, b, tw, tf, r = 200.0, 100.0, 5.6, 8.5, 12.0
    prof = (cq.Workplane("XZ").rect(b, h)
            .extrude(-LENGTH)
            .cut(cq.Workplane("XZ").center(-(b + tw) / 4, 0).rect((b - tw) / 2, h - 2 * tf).extrude(-LENGTH))
            .cut(cq.Workplane("XZ").center((b + tw) / 4, 0).rect((b - tw) / 2, h - 2 * tf).extrude(-LENGTH)))
    return prof.edges("|Y").edges(cq.selectors.BoxSelector((-tw / 2 - 1, -1, -h / 2 + tf - 1),
                                                           (tw / 2 + 1, LENGTH + 1, h / 2 - tf + 1))).fillet(r)


def channel_200x75():
    h, b, tw, tf = 200.0, 75.0, 8.5, 11.5
    pts = [(0, -h / 2), (b, -h / 2), (b, -h / 2 + tf), (tw, -h / 2 + tf),
           (tw, h / 2 - tf), (b, h / 2 - tf), (b, h / 2), (0, h / 2)]
    return _section([(x - b / 2, z) for x, z in pts]).extrude(-LENGTH)


def box_200x100():
    return (cq.Workplane("XZ").rect(100, 200).extrude(-LENGTH)
            .faces(">Y or <Y").shell(-6.0).edges("|Y").fillet(3))


def solid_square(area):
    a = math.sqrt(area)
    return cq.Workplane("XZ").rect(a, a).extrude(-LENGTH).translate((0, 0, -100 + a / 2))


def section_props(solid):
    """Area and Iy (bending about the horizontal axis) of the cross-section at y = 0."""
    face = solid.val().faces("<Y") if isinstance(solid, cq.Workplane) else solid.faces("<Y")
    f = face if isinstance(face, cq.Face) else face[0]
    area = f.Area()
    cz = f.Center().z
    # second moment via the face's inertia: OCC gives the matrix about the centre of mass
    props = cq.occ_impl.shapes.GProp_GProps()
    from OCP.BRepGProp import BRepGProp
    BRepGProp.SurfaceProperties_s(f.wrapped, props)
    m = props.MatrixOfInertia()
    iy = m.Value(1, 1)                       # about the X axis through the centroid (bending in Z)
    return area, iy, cz


def tm_profiles():
    m = Model("tm_profiles", __doc__)
    beam = ipe_200()
    area, _, _ = section_props(beam)
    gap = 160.0
    m.add("ipe_200", beam.translate((-1.5 * gap, 0, 100)), "steel")
    m.add("channel_200x75", channel_200x75().translate((-0.5 * gap, 0, 100)), "steel")
    m.add("box_200x100", box_200x100().translate((0.5 * gap, 0, 100)), "steel")
    m.add("solid_square_same_area", solid_square(area).translate((1.5 * gap, 0, 100)), "grey")
    return m


def _bracket(fillet):
    leg, t, depth = 100.0, 20.0, 40.0
    pts = [(0, 0), (leg, 0), (leg, t), (t, t), (t, leg), (0, leg)]
    b = _section(pts).extrude(-depth)
    if fillet:
        b = b.edges("|Y").edges(cq.selectors.NearestToPointSelector((t, 0, t))).fillet(fillet)
    return b


def fem_bracket():
    m = Model("fem_bracket", __doc__)
    m.add("bracket_sharp", _bracket(0), "light")
    m.add("bracket_fillet_r5", _bracket(5.0).translate((140, 0, 0)), "light")
    return m


def naca4(code, chord=100.0, n=60):
    """(x, z) points of a NACA 4-digit section, closed trailing edge, cosine spacing."""
    mc, pc, tc = int(code[0]) / 100, int(code[1]) / 10, int(code[2:]) / 100
    upper, lower = [], []
    for i in range(n + 1):
        x = (1 - math.cos(math.pi * i / n)) / 2
        yt = 5 * tc * (0.2969 * math.sqrt(x) - 0.1260 * x - 0.3516 * x ** 2
                       + 0.2843 * x ** 3 - 0.1036 * x ** 4)
        if mc and x < pc:
            yc, dy = mc / pc ** 2 * (2 * pc * x - x * x), 2 * mc / pc ** 2 * (pc - x)
        elif mc:
            yc, dy = (mc / (1 - pc) ** 2 * ((1 - 2 * pc) + 2 * pc * x - x * x),
                      2 * mc / (1 - pc) ** 2 * (pc - x))
        else:
            yc, dy = 0.0, 0.0
        th = math.atan(dy)
        upper.append(((x - yt * math.sin(th)) * chord, (yc + yt * math.cos(th)) * chord))
        lower.append(((x + yt * math.sin(th)) * chord, (yc - yt * math.cos(th)) * chord))
    # upper TE -> LE -> lower TE, without duplicating the LE / TE points
    return list(reversed(upper)) + lower[1:-1]


def _naca_wire(code, chord, stagger_deg, y, x_off=0.0, z_off=0.0):
    pts = naca4(code, chord)
    a = math.radians(stagger_deg)
    pts3 = [cq.Vector(x_off + (x - chord / 4) * math.cos(a) - z * math.sin(a), y,
                      z_off + (x - chord / 4) * math.sin(a) + z * math.cos(a)) for x, z in pts]
    edge = cq.Edge.makeSpline(pts3 + [pts3[0]], periodic=False)
    return cq.Wire.assembleEdges([edge])


def naca_sections():
    m = Model("naca_sections", __doc__)
    span = 150.0
    w2412 = (cq.Workplane("XZ").spline([cq.Vector(x, z, 0) for x, z in naca4("2412")], periodic=True)
             .close().extrude(-span))
    m.add("wing_naca_2412", w2412.translate((-60, 0, 40)), "light")
    w0012 = (cq.Workplane("XZ").spline([cq.Vector(x, z, 0) for x, z in naca4("0012")], periodic=True)
             .close().extrude(-span))
    m.add("wing_naca_0012", w0012.translate((-60, 0, 120)), "grey")
    # twisted, tapered blade: hub chord 60 / stagger 25 deg -> tip chord 40 / stagger 55 deg
    wires = [_naca_wire("6409", 60 - 20 * f, 25 + 30 * f, y=-span * f, x_off=110, z_off=60)
             for f in (0.0, 0.33, 0.66, 1.0)]
    m.add("blade_twisted", cq.Solid.makeLoft(wires, True), "alu")
    return m


if __name__ == "__main__":
    for name, fn in (("ipe_200", ipe_200), ("channel_200x75", channel_200x75), ("box_200x100", box_200x100)):
        a, iy, cz = section_props(fn())
        print(f"{name:16s} A = {a / 100:6.2f} cm^2   Iy = {iy / 1e4:8.1f} cm^4")
    a, _, _ = section_props(ipe_200())
    s = math.sqrt(a)
    print(f"{'square, same A':16s} A = {a / 100:6.2f} cm^2   Iy = {s ** 4 / 12 / 1e4:8.1f} cm^4")
