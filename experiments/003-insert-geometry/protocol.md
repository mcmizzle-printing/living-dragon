# 003 — Insert geometry: back segment v1 fit test

Status: protocol proposed 2026-12-25. Acceptance criteria are Claude's proposal pending Kevin's review. No results recorded.

## Parts

- One PETG back segment v1 and three TimeMass leaf inserts v1, from [`cad/scale-sockets/back_segment_v1.py`](../../cad/scale-sockets/back_segment_v1.py).
- Sockets 1, 2, 3 have 0.3, 0.6 and 0.9 mm clearance per side, marked by 1, 2 or 3 notches on the outer curved face.
- Record the source commit, printer, nozzle, plate, filament batch and slicer settings for each part.

## Procedure

1. **Measure as printed.** With calipers, record each insert's length, width and height, and each pocket's length and width at the top. Note warping, stringing or elephant's foot.
2. **Dry fit.** For each socket, push an insert in by hand and lift it out. Then tip the segment 90° and upside down for 5 seconds each. Finally push the insert out from below through the drain hole with a pencil. Record which steps succeed and how much force each took (easy, firm, or needed a tool).
3. **Wet fit.** Fill each insert with potting soil, water it until water drains, and leave it seated for 24 hours. Repeat step 2 and the insert measurements.
4. **Drainage.** Record whether water leaves through the insert and segment drain holes without pooling in the pocket.

## Proposed acceptance criteria

A socket clearance passes if, both dry and after 24 hours wet:

- The insert seats fully by hand, with no tool and without cracking.
- It stays in place when the segment is tipped 90°. Staying in when upside down is recorded but not required, because v1 has no retention feature.
- It comes out by hand or with the pencil push-out, without damage.
- Water drains; none is left standing in the pocket after 10 minutes.

Choose the smallest clearance that passes for the next design. If none passes wet, record the measured change in insert size and adjust before designing v2.

## Results

None yet.
