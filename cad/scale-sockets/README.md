# Scale sockets

## Back segment v1 — fit coupon (prototype, not validated)

`back_segment_v1.py` generates two STLs whose dimensions are coupled, so they share one source:

| Output | Material and printer | Purpose |
| --- | --- | --- |
| `stl/prototypes/back-segment-v1.stl` | Black PETG, P2S, 0.4 mm nozzle | Curved segment with three leaf sockets at different clearances |
| `stl/prototypes/leaf-insert-v1.stl` | TimeMass Glowing Plant Vitamin, P2S, 0.8 mm nozzle | Soil-holding leaf cup; print three |

The insert's own design notes are in [`../timemass-inserts/README.md`](../timemass-inserts/README.md). The test protocol is [`experiments/003-insert-geometry`](../../experiments/003-insert-geometry/protocol.md).

### Geometry

Units are millimetres; Z is up; both parts sit on the bed at z = 0 and are authored centred on the P2S bed centre (128, 128). Print both as authored: segment flat, insert open end up.

- Segment: 203 × 64 × 15 mm. A 40 mm wide band curved in plan view (centreline radius 160 mm), flat-topped. Three leaf pockets 12 mm deep on a 60 mm pitch along the curve, with a 3 mm floor and a 5 mm through-hole under each pocket for drainage and pushing the insert out with a pencil.
- Socket clearances per side: socket 1 = 0.3 mm, socket 2 = 0.6 mm, socket 3 = 0.9 mm. Identify them by 1, 2 or 3 small vertical notches on the outer curved face.
- Insert: leaf outline 50 × 26 mm with 3 mm tip radius, 16 mm tall, 1.6 mm walls, 1.2 mm floor, 3 mm drain hole. It stands 4 mm proud of the segment top when seated.

Not in v1: joints to neighbouring segments, scale texture, vertical (side-view) curvature, any snap or retention feature. Inserts are held by fit alone; the clearance variants test that.

All parameters are named constants at the top of the generator. If the dragon is resized, rerun the fit test rather than scaling the sockets.

### Build and check

From the repository root:

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt      # pinned printing-toolkit v0.3.0 (SSH access to GitHub)
.venv/bin/python cad/scale-sockets/back_segment_v1.py

.venv/bin/ptk-check-all stl/prototypes/back-segment-v1.stl stl/prototypes/leaf-insert-v1.stl
.venv/bin/ptk-islands   stl/prototypes/back-segment-v1.stl stl/prototypes/leaf-insert-v1.stl
.venv/bin/ptk-islands --res 0.12 stl/prototypes/leaf-insert-v1.stl
.venv/bin/ptk-slicecheck --layer 0.2 --infill 15 stl/prototypes/back-segment-v1.stl stl/prototypes/leaf-insert-v1.stl
.venv/bin/ptk-render --out work/renders --views top,iso stl/prototypes/back-segment-v1.stl stl/prototypes/leaf-insert-v1.stl
```

`ptk-slicecheck` needs Bambu Studio and uses the toolkit's P2S 0.4 mm PETG profile. That matches the segment. For the insert it checks geometry only: no TimeMass or 0.8 mm nozzle profile is verified.

### Digital check results — 2026-12-25

Source revision: the commit that adds this file (generated from the working tree on top of `f241ec7`). Tools: printing-toolkit v0.3.0, Python 3.15.3, Bambu Studio 02.09.02.62, F3D 4.0.1.

| Check | Segment | Insert |
| --- | --- | --- |
| `ptk-check-all` (watertight, on bed) | pass, 0 open edges | pass, 0 open edges |
| `ptk-islands` (0.35 mm raster) | clean, worst reach 0.00 mm | clean, worst reach 0.00 mm |
| `ptk-islands --res 0.12` | not run | clean, worst reach 0.00 mm |
| `ptk-slicecheck` (0.2 mm layer, 15% infill, supports off) | ok, overhang 0.00%, bridge 396 s | ok, overhang 0.00%, bridge 0 s |
| Rendered and inspected (top, iso) | yes | yes (iso) |
| Solid volume | 78.4 cm³ | 3.8 cm³ |
| SHA-256 | `4e2127c0…80a4a` | `dc574510…91943` |

The segment's bridge time is pocket floors laid over sparse infill; the toolkit reports bridges but does not fail them. Pocket outlines were checked numerically against the insert: 50.6 × 26.6, 51.2 × 27.2 and 51.8 × 27.8 mm for an insert of 50.0 × 26.0 mm.

These are digital checks. No part has been printed, so fit, retention, water behaviour and drainage are untested.

### Suggested print settings — not validated

- Segment: P2S, 0.4 mm nozzle, Bambu PETG profile, 0.2 mm layers, 3 walls, 15% infill, no supports, textured PEI plate. Rough mass 40–55 g (estimate from volume, not a slicer figure).
- Insert: P2S, 0.8 mm nozzle, external spool (not the AMS), BIQU CryoGrip Pro 256 mm plate. Start from the supplier's figures: 230°C nozzle, about 75°C bed on CryoGrip, 0.3 mm layers. About 5 g each at an assumed density of 1.3 g/cm³.
