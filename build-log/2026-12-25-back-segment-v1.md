# 2026-12-25 — Back segment v1 and leaf insert v1 generated

- Date and author: 2026-12-25, Claude, at Kevin's request ("go ahead for the PETG segment").
- Objective: First fit coupon: a curved PETG segment with three leaf sockets, plus a matching TimeMass insert.
- CAD/source revision: `cad/scale-sockets/back_segment_v1.py`, first committed with this entry.
- Material product and batch: Black PETG (segment; brand and batch not recorded). TimeMass Glowing Plant Vitamin (insert).
- Printer and settings, if applicable: Kevin's decision: PETG on a P2S with the standard 0.4 mm nozzle; TimeMass on a P2S with the 0.8 mm nozzle. Print settings in the CAD README are suggestions, not validated.
- Procedure and conditions: Generated the STLs and ran `ptk-check-all`, `ptk-islands` (0.35 mm and 0.12 mm rasters), `ptk-slicecheck` and `ptk-render` from printing-toolkit v0.3.0.
- Measurements and photographs: Digital only; results table in [`cad/scale-sockets/README.md`](../cad/scale-sockets/README.md).
- Observations and failures: The first render showed the segment's inner edge as a straight line; the arc sampler returned one point when sampling in the decreasing direction. Fixed before any check results were recorded. All checks then passed.
- Outcome against acceptance criteria: Not yet tested; criteria proposed in [`experiments/003-insert-geometry/protocol.md`](../experiments/003-insert-geometry/protocol.md).
- Next action: Print the segment and three inserts, then run experiment 003.

## Update: segment print started

Started on P2S-1 at about 11:56 through Farmhand (Library id `20261225113334-4e2127c0`), with Kevin's approval. Farmhand's slice: 0.20 mm Standard @BBL P2S, black SUNLU PETG Standard (spool #119, AMS A1), textured PEI, 80°C bed, about 70 min, 37.5 g. Confirmed `RUNNING` in Farmhand's fleet read at 11:54 (printer homing, layer 0 of 75). Result pending.

## Design choices (Claude's, for Kevin to review)

- Curved in plan view rather than in side view, so every wall is vertical and every pocket opens upward. This tests socket fit; it is not the final back shape.
- Inserts are soil-holding cups, following the supplier's seed pod usage.
- Clearances of 0.3, 0.6 and 0.9 mm per side, spread wide because TimeMass's wet behaviour is unknown.
- No retention feature in v1; fit alone holds the insert, which the test measures.
- Third-party seed pod STL kept out of the repository (license unknown).

## Update: print finished

Farmhand print history: P2S-1 job `living-dragon-back-segment-v1-p1-db238f99`, started 11:54, state FINISH at 13:09, 1.25 h in total (1.12 h printing), no pauses. Kevin confirmed it is done. Not yet recorded: photos, the pocket widths measured with calipers (experiment 003 step 1), and any visible defects.
