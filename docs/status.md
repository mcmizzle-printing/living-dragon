# Project status

Updated: 2026-12-25

## Established

- GitHub repository: `mcmizzle-printing/living-dragon` (private).
- Local checkout: `/Volumes/External/Printing/living-dragon` (`~/Printing` is a symlink to `/Volumes/External/Printing`), per Kevin's location preference.
- Kevin uses both Claude and Codex. Shared instructions live in `../.context/context.md`; root `AGENTS.md` and `CLAUDE.md` are plain Markdown prompts directing each tool to read it, per Kevin's preference for a single context source and simple text entry points.
- The requested directory structure and starter documentation exist.
- Kevin prefers a large build and is leaning toward H2C for plate size; H2C is the provisional planning target.
- Roughly two feet tall is an appealing working target, explicitly not a locked size.
- Kevin designates `mcmizzle-printing/printing-toolkit` as the home for common printing tooling; Living Dragon keeps project-specific design and experiment work.
- [Bootstrap plan](bootstrap.md) records the proposed first coupon and tooling integration sequence.
- TimeMass Glowing Plant Vitamin and black PETG are on hand (Kevin, 2026-12-25); spool details not yet recorded.
- Pantry chia is on hand; no other seeds or starter plants yet.
- Kevin owns an H2C and two P2S printers. The H2C is busy, so prototyping starts on the P2S printers (Kevin, 2026-12-25).
- BIQU CryoGrip Pro plates for both H2C and P2S, and a 0.8 mm nozzle, are on hand. Kevin will install the 0.8 mm nozzle in a P2S for TimeMass prototyping (Kevin, 2026-12-25).
- The household has a dog; plant choices and detachable parts must account for it.

## Current state

The first prototype exists as digital geometry: back segment v1 (PETG fit coupon with three leaf sockets at 0.3, 0.6 and 0.9 mm clearance) and leaf insert v1 (TimeMass soil cup). A Python generator produces both STLs from the pinned printing-toolkit release, and they pass the toolkit's mesh, island and slicer checks; see [`cad/scale-sockets/README.md`](../cad/scale-sockets/README.md). Nothing has been printed. The fit test protocol is [`experiments/003-insert-geometry`](../experiments/003-insert-geometry/protocol.md). There are no physical results, validated print profiles or production parts. Kevin's concept board is saved in `images/living-dragon-concept.png`; the license has not been selected.

The visual direction is an upright winged dragon with an arched neck, curled tail, planted base, and replaceable dorsal inserts; see [concept](concept.md). Overall dimensions and assembly remain unresolved. PETG remains a candidate structural material. Kevin identified the TimeMass insert product; the [material profile](../profiles/timemass-glowing-plant-vitamin.md) records supplier evidence and unresolved processing questions.

## Open decisions

- Set height, wingspan, footprint, and section boundaries for the supplied pose; define the curved three-insert prototype.
- Verify the H2C setup: usable envelope and feed path; resolve the supplier profile inconsistencies recorded in the material profile.
- Choose plants/growth medium from the proposed dog-safe shortlist in the [2026-12-25 build log](../build-log/2026-12-25-materials-on-hand-and-plant-shortlist.md); define watering, drainage, and cleaning.
- Decide indoor or outdoor placement.
- Select the organic modeling workflow for the full dragon (the Python generator covers mechanical coupons only).
- Review the proposed acceptance criteria in experiment 003, then choose socket clearance from the fit test.
- Select license terms when appropriate.

## Suggested next step

Print back segment v1 in PETG on a P2S (0.4 mm nozzle) and three leaf inserts in TimeMass once the spool is dry (0.8 mm nozzle), then run experiment 003. In parallel: start a chia control germination on a neutral surface as the baseline for later insert trials, record PETG and TimeMass spool details, and order quick-germinating seeds and moss. Then set the overall size and printing setup, then define a curved back segment with three insert sockets and measurable acceptance criteria. This is a proposed sequence, not a recorded user decision.

## Handoff practice

Update this page when project state changes. Link detailed decisions and evidence from `../build-log/`; do not duplicate a full session transcript here. Record checks actually run and distinguish pending physical tests from completed digital checks.

## Latest context update

2026-12-25: Added back segment v1 and leaf insert v1 (generator, STLs, digital checks), a pinned `requirements.txt` for printing-toolkit v0.3.0, and the experiment 003 fit protocol. Earlier the same day: recorded materials on hand, the dog, the plant shortlist, printers and plates, spool weight and the first drying run; see the [2026-12-25 build logs](../build-log/). Digital checks passed; no physical tests. Next: print the coupon and inserts and run experiment 003.
