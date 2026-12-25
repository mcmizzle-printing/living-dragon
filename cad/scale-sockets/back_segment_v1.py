#!/usr/bin/env python3
"""Back segment v1: a curved PETG fit coupon with three leaf-shaped insert sockets,
plus the matching TimeMass leaf insert.

PROTOTYPE, NOT VALIDATED. This tests socket clearance, insertion and removal, and
drainage. It is not the dragon's back geometry; joints to neighbouring segments,
scale texture and vertical curvature are out of scope for v1.

Units: millimetres. Axes: Z up, part bottom on the bed at z = 0. Both STLs are
authored centred on (128, 128), the Bambu P2S bed centre, per printing-toolkit's
bed-placement convention.

Segment (print in PETG, 0.4 mm nozzle, flat on the bed as authored):
  - An annular sector: curved in plan view (seen from above), flat top.
  - Three leaf pockets along the curve, long axis tangent to it. Each pocket is the
    nominal insert outline grown by its clearance (per side), CLEARANCES below.
  - Each pocket floor has a through-hole that drains water and lets a pencil push
    the insert out from below.
  - Socket identity: 1, 2 or 3 small vertical notches on the outer curved face
    next to socket 1, 2, 3 (clearance increases with the notch count).

Insert (print in TimeMass, 0.8 mm nozzle, open end up as authored):
  - An open leaf-shaped cup that holds potting soil, per the supplier's own usage.
  - Taller than the pocket is deep, so INSERT_PROUD mm stands above the segment
    for gripping.

Every vertical wall is straight and every pocket opens upward, so nothing starts
in mid-air. Verify with the printing-toolkit checks anyway; see README.md.

Run from the repository root with the project venv:
    .venv/bin/python cad/scale-sockets/back_segment_v1.py
"""
import math
import os
import sys

from mesh import bridge, ccw, cw, ear_clip, write_stl

# ---- Parameters (mm) -------------------------------------------------------
BED = 128.0               # P2S bed centre; applied as the last transform

# Leaf insert, nominal outer outline
LEAF_LEN = 50.0           # tip to tip
LEAF_WID = 26.0           # widest point
LEAF_TIP_R = 3.0          # tip rounding radius; no printer makes a sharp tip
INSERT_HEIGHT = 16.0
INSERT_WALL = 1.6         # two 0.8 mm lines
INSERT_FLOOR = 1.2        # four 0.3 mm layers
INSERT_DRAIN_D = 3.0

# Segment
CLEARANCES = (0.3, 0.6, 0.9)   # per side, socket 1, 2, 3
POCKET_DEPTH = 12.0
SEG_FLOOR = 3.0                # material under each pocket
SEG_HEIGHT = SEG_FLOOR + POCKET_DEPTH
SEG_WIDTH = 40.0               # radial width of the band
SEG_RADIUS = 160.0             # centreline radius of the curve in plan
SOCKET_PITCH = 60.0            # centre-to-centre, measured along the centreline
END_MARGIN = 10.0              # beyond the outer pockets' tips
SEG_DRAIN_D = 5.0              # through-hole; doubles as the push-out hole
NOTCH_DEPTH = 1.0
NOTCH_WIDTH = 1.6
NOTCH_GAP = 2.4                # between notches in one group

INSERT_PROUD = INSERT_HEIGHT - POCKET_DEPTH
ARC_STEP = 0.4                 # max chord length when sampling curves

OUT_DIR = os.path.join("stl", "prototypes")


# ---- 2D outlines -----------------------------------------------------------
def leaf(grow):
    """Leaf outline grown outward by `grow` from the rounded nominal outline.

    The nominal outline is a lens (two circular arcs) grown by LEAF_TIP_R, so any
    offset of it is exact: the arcs keep their centres and the tips stay round.
    Returns a CCW ring centred on the origin, long axis along +x.
    """
    a = LEAF_LEN / 2 - LEAF_TIP_R          # lens half-length
    b = LEAF_WID / 2 - LEAF_TIP_R          # lens half-width
    rho = (a * a + b * b) / (2 * b)        # radius of each lens arc
    d = LEAF_TIP_R + grow                  # total offset from the lens
    if d <= 0:
        raise ValueError("offset removes the whole leaf")
    th0 = math.atan2(rho - b, a)           # arc-normal angle at the tip
    R = rho + d
    pts = []

    def arc(cx, cy, r, t0, t1):
        n = max(2, int(math.ceil(abs(t1 - t0) * r / ARC_STEP)))
        for i in range(n):
            t = t0 + (t1 - t0) * i / n
            pts.append((cx + r * math.cos(t), cy + r * math.sin(t)))

    arc(a, 0.0, d, -th0, th0)                          # right tip cap
    arc(0.0, -(rho - b), R, th0, math.pi - th0)        # upper arc
    arc(-a, 0.0, d, math.pi - th0, math.pi + th0)      # left tip cap
    arc(0.0, rho - b, R, math.pi + th0, 2 * math.pi - th0)  # lower arc
    return ccw(pts)


def circle(cx, cy, dia):
    r = dia / 2
    n = max(16, int(math.ceil(2 * math.pi * r / ARC_STEP)))
    return ccw([(cx + r * math.cos(2 * math.pi * i / n),
                 cy + r * math.sin(2 * math.pi * i / n)) for i in range(n)])


def place(ring, ang, cx, cy):
    """Rotate a ring by `ang` about the origin, then translate."""
    c, s = math.cos(ang), math.sin(ang)
    return [(cx + x * c - y * s, cy + x * s + y * c) for x, y in ring]


# ---- 3D: a slab with blind pockets, each with through-drains ----------------
def pocketed_slab(outer, top, pockets):
    """One closed manifold: a prism of `outer` from z=0 to `top`, with blind pockets.

    pockets: [(ring, floor_z, [drain_rings])]. Each drain runs from z=0 up to its
    pocket floor. Faces: bottom (outer minus drains), outer wall, top (outer minus
    pockets), pocket walls, pocket floors (pocket minus its drains), drain walls.
    Every edge is shared by exactly two faces.
    """
    F = []
    outer = ccw(outer)
    drains = [cw(d) for _, _, ds in pockets for d in ds]

    def cap(ring, holes, z, up):
        poly = bridge(ring, holes) if holes else ring
        for a, b, c in ear_clip(poly):
            tri = ((a[0], a[1], z), (b[0], b[1], z), (c[0], c[1], z))
            F.append(tri if up else tri[::-1])

    def wall(ring, z0, z1):
        """Wall facing outward from a CCW ring (inward into the hole for a CW ring)."""
        n = len(ring)
        for i in range(n):
            p, q = ring[i], ring[(i + 1) % n]
            F.append(((p[0], p[1], z0), (q[0], q[1], z0), (q[0], q[1], z1)))
            F.append(((p[0], p[1], z0), (q[0], q[1], z1), (p[0], p[1], z1)))

    cap(outer, drains, 0.0, up=False)
    wall(outer, 0.0, top)
    cap(outer, [cw(r) for r, _, _ in pockets], top, up=True)
    for ring, fz, ds in pockets:
        wall(cw(ring), fz, top)
        cap(ccw(ring), [cw(d) for d in ds], fz, up=True)
        for d in ds:
            wall(cw(d), 0.0, fz)
    return F


def offset_faces(F, dx, dy):
    return [tuple((x + dx, y + dy, z) for x, y, z in t) for t in F]


# ---- Parts -----------------------------------------------------------------
def segment():
    ri, ro = SEG_RADIUS - SEG_WIDTH / 2, SEG_RADIUS + SEG_WIDTH / 2
    half_len = SOCKET_PITCH + LEAF_LEN / 2 + max(CLEARANCES) + END_MARGIN
    half_ang = half_len / SEG_RADIUS
    sock_angs = [-SOCKET_PITCH / SEG_RADIUS, 0.0, SOCKET_PITCH / SEG_RADIUS]

    # Notch intervals (angles on the outer arc), k notches beside socket k
    notches = []
    for k, sa in enumerate(sock_angs, start=1):
        span = k * NOTCH_WIDTH + (k - 1) * NOTCH_GAP
        start = sa - span / 2 / ro
        for j in range(k):
            a0 = start + j * (NOTCH_WIDTH + NOTCH_GAP) / ro
            notches.append((a0, a0 + NOTCH_WIDTH / ro))

    # Outer arc from -half_ang to +half_ang with notches, then inner arc back
    def sample(t0, t1, r):
        n = max(1, int(math.ceil(abs(t1 - t0) * r / ARC_STEP)))
        return [t0 + (t1 - t0) * i / n for i in range(n)]

    ring = []
    t = -half_ang
    for a0, a1 in notches:
        ring += [(ro, x) for x in sample(t, a0, ro)]
        ring += [(ro, a0), (ro - NOTCH_DEPTH, a0), (ro - NOTCH_DEPTH, a1)]
        t = a1
    ring += [(ro, x) for x in sample(t, half_ang, ro)] + [(ro, half_ang)]
    ring += [(ri, x) for x in sample(half_ang, -half_ang, ri)] + [(ri, -half_ang)]
    # polar (r, angle) -> xy; the curve bulges toward +y, centre of curvature below
    outer = [(r * math.sin(a), r * math.cos(a)) for r, a in ring]

    pockets = []
    for sa, c in zip(sock_angs, CLEARANCES):
        cx, cy = SEG_RADIUS * math.sin(sa), SEG_RADIUS * math.cos(sa)
        tangent = -sa                      # leaf long axis follows the curve
        pockets.append((place(leaf(c), tangent, cx, cy), SEG_FLOOR,
                        [circle(cx, cy, SEG_DRAIN_D)]))

    F = pocketed_slab(outer, SEG_HEIGHT, pockets)
    xs = [p[0] for t in F for p in t]
    ys = [p[1] for t in F for p in t]
    return offset_faces(F, BED - (min(xs) + max(xs)) / 2, BED - (min(ys) + max(ys)) / 2)


def insert():
    inner = leaf(-INSERT_WALL)
    F = pocketed_slab(leaf(0.0), INSERT_HEIGHT,
                      [(inner, INSERT_FLOOR, [circle(0.0, 0.0, INSERT_DRAIN_D)])])
    return offset_faces(F, BED, BED)


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    outputs = {
        "back-segment-v1.stl": segment(),
        "leaf-insert-v1.stl": insert(),
    }
    for name, F in outputs.items():
        path = os.path.join(OUT_DIR, name)
        write_stl(path, F)
        print(f"wrote {path}  ({len(F)} triangles)")
    print(f"insert stands {INSERT_PROUD:.1f} mm proud; clearances per side {CLEARANCES}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
