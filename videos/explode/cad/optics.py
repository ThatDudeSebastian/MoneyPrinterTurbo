"""Leica idea: a lens built from an optical prescription, the way patents publish it.

A prescription is a list of surfaces, front to back:

    (R, t, sd, medium)   R  radius of curvature in mm, + = centre behind the surface,
                            0 = flat
                         t  axial distance to the next surface
                         sd semi-diameter (clear aperture radius) of this surface
                         medium after the surface: "air", "stop" (an air gap holding
                            the aperture stop), or a glass label

Each glass gap becomes an element (cemented groups are elements that share a
surface). Spacer rings, the iris and the barrel are derived from the
prescription so they never enter the light path. Real patent data drops straight
into PRESCRIPTIONS.

ILLUSTRATIVE ONLY: the default prescription is a made-up double-Gauss-like
layout chosen to look right and to pass the edge-thickness check. It is NOT an
optical design, NOT a Leica lens, and must not be presented as either. For the
video, transcribe a real patent example and cite the patent.

Checks beyond model.check(): every element has a positive edge thickness and
every surface's semi-diameter is smaller than its radius.
"""
import math

import cadquery as cq

from .common import Model, ring

MECH = 1.0             # mechanical rim beyond the clear aperture, mm

PRESCRIPTIONS = {
    "illustrative_double_gauss": [
        (33.0, 5.0, 14.0, "glass_A"),
        (120.0, 0.4, 14.0, "air"),
        (19.5, 6.5, 12.0, "glass_A"),
        (60.0, 1.5, 11.0, "glass_B"),
        (13.0, 4.5, 9.5, "stop"),
        (0.0, 4.5, 8.0, "stop"),                 # the stop surface itself (flat, in air)
        (-13.5, 1.5, 9.5, "glass_B"),
        (-45.0, 6.0, 11.0, "glass_A"),
        (-19.0, 0.4, 12.0, "air"),
        (200.0, 4.5, 13.0, "glass_A"),
        (-55.0, 0.0, 13.0, "air"),
    ],
}


def sag(R, r):
    if R == 0:
        return 0.0
    if abs(r) >= abs(R):
        raise ValueError(f"semi-diameter {r} >= |R| {abs(R)}")
    return R - math.copysign(math.sqrt(R * R - r * r), R)


def layout(rx):
    """Vertex z of every surface, and the elements as (i_front, i_back, glass)."""
    z, zs = 0.0, []
    for R, t, sd, med in rx:
        sag(R, sd)                                # raises if sd >= |R|
        zs.append(z)
        z += t
    elements = [(i, i + 1, med) for i, (_, _, _, med) in enumerate(rx) if med not in ("air", "stop")]
    return zs, elements


def surface_z(rx, zs, i, r):
    R, _, sd, _ = rx[i]
    return zs[i] + sag(R, min(r, sd))             # flat beyond the clear aperture


def edge_thickness(rx):
    zs, els = layout(rx)
    out = []
    for a, b, _ in els:
        sd = max(rx[a][2], rx[b][2])
        out.append(surface_z(rx, zs, b, sd) - surface_z(rx, zs, a, sd))
    return out


def element(rx, zs, a, b, n=16):
    sd = max(rx[a][2], rx[b][2])
    rm = sd + MECH
    front = [(sd * k / n, surface_z(rx, zs, a, sd * k / n)) for k in range(n + 1)]
    back = [(sd * k / n, surface_z(rx, zs, b, sd * k / n)) for k in range(n, -1, -1)]
    pts = front + [(rm, front[-1][1]), (rm, back[0][1])] + back
    wp = (cq.Workplane("XZ").moveTo(*pts[0]).spline(pts[1:n + 1], includeCurrent=True)
          .lineTo(*pts[n + 1]).lineTo(*pts[n + 2]).lineTo(*pts[n + 3])
          .spline(pts[n + 4:], includeCurrent=True).close())
    return wp.revolve(360, (0, 0, 0), (0, 1, 0))


def _ring_between(r_in, r_out, z0, z1):
    return ring(r_out, r_in, z1 - z0, z=z0)


def lens(name="illustrative_double_gauss"):
    rx = PRESCRIPTIONS[name]
    zs, els = layout(rx)
    for (a, b, _), et in zip(els, edge_thickness(rx)):
        if et < 0.8:
            raise ValueError(f"element {a}-{b}: edge thickness {et:.2f} mm < 0.8 mm")
    m = Model(f"lens_{name}", __doc__)
    max_sd = max(sd for _, _, sd, _ in rx)
    bore = max_sd + MECH + 0.15
    glass_col = {"glass_A": "clear", "glass_B": (0.75, 0.85, 0.80)}
    names = []
    for k, (a, b, g) in enumerate(els, 1):
        nm = f"element_{k}"
        m.add(nm, element(rx, zs, a, b), glass_col.get(g, "clear"))
        if names and els[k - 2][1] == a:                     # cemented to the previous one
            m.allow(names[-1], nm)
        names.append(nm)
    # spacers in every air gap, inside the barrel, outside both clear apertures
    groups = []                                               # (first surface, last surface)
    for a, b, _ in els:
        if groups and groups[-1][1] == a:
            groups[-1] = (groups[-1][0], b)
        else:
            groups.append((a, b))
    stop = next(i for i, s in enumerate(rx) if s[0] == 0 and s[3] == "stop")
    half_iris = 0.15
    k = 0
    for (_, ra), (rb, _) in zip(groups, groups[1:]):
        r_in = max(rx[ra][2], rx[rb][2]) + 0.1
        rs = [r_in + (bore - r_in) * f for f in (0, 0.25, 0.5, 0.75, 1.0)]
        # 0.1 mm: the spline through the surface points overshoots them slightly
        z0 = max(surface_z(rx, zs, ra, r) for r in rs) + 0.1
        z1 = min(surface_z(rx, zs, rb, r) for r in rs) - 0.1
        cuts = [(z0, z1)]
        if ra < stop < rb:                          # this gap holds the iris: split around it
            cuts = [(z0, zs[stop] - half_iris - 0.05), (zs[stop] + half_iris + 0.05, z1)]
        for c0, c1 in cuts:
            if c1 - c0 > 0.3:
                k += 1
                m.add(f"spacer_{k}", _ring_between(r_in, bore - 0.05, c0, c1), "dark")
    m.add("iris", _ring_between(rx[stop][2], bore - 0.05, zs[stop] - half_iris, zs[stop] + half_iris), "dark")
    z_lo, z_hi = surface_z(rx, zs, 0, 0) - 3, zs[-1] + 3
    m.add("barrel", ring(bore + 2.5, bore, z_hi - z_lo, z=z_lo).edges().fillet(0.6), "dark")
    m.add("front_retainer", ring(bore + 2.5, max_sd + 0.3, 1.5, z=z_lo - 1.5), "dark")
    # lay the lens down: optical axis along -Y (light enters at the front), resting on the floor
    lift = bore + 2.5
    m.parts = [(n, s.rotate((0, 0, 0), (1, 0, 0), 90).translate((0, 0, lift)), c) for n, s, c in m.parts]
    return m


if __name__ == "__main__":
    for nm, rx in PRESCRIPTIONS.items():
        print(nm, "edge thickness per element (mm):", [round(e, 2) for e in edge_thickness(rx)])
