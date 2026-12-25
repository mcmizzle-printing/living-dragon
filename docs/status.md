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
- BIQU CryoGrip Pro plates for both H2C and P2S, and a 0.8 mm nozzle for the H2C, are on hand (Kevin, 2026-12-25). Whether a 0.8 mm nozzle is available for a P2S is not recorded.
- The household has a dog; plant choices and detachable parts must account for it.

## Current state

This is a planning scaffold. There are no CAD models, STL/3MF designs, executable build tools, installed project dependencies, automated tests, or recorded physical experiments. Kevin's concept board is saved in `images/living-dragon-concept.png`; the license has not been selected.

The visual direction is an upright winged dragon with an arched neck, curled tail, planted base, and replaceable dorsal inserts; see [concept](concept.md). Engineering dimensions and assembly remain unresolved. PETG remains a candidate structural material. Kevin identified the TimeMass insert product; the [material profile](../profiles/timemass-glowing-plant-vitamin.md) records supplier evidence and unresolved processing questions.

## Open decisions

- Set height, wingspan, footprint, and section boundaries for the supplied pose; define the curved three-insert prototype.
- Confirm a 0.8 mm nozzle for a P2S if TimeMass printing starts before the H2C is free.
- Verify the H2C setup: usable envelope and feed path; resolve the supplier profile inconsistencies recorded in the material profile.
- Choose plants/growth medium from the proposed dog-safe shortlist in the [2026-12-25 build log](../build-log/2026-12-25-materials-on-hand-and-plant-shortlist.md); define watering, drainage, and cleaning.
- Decide indoor or outdoor placement.
- Select an editable design tool and reproducible export workflow.
- Define socket/insert tolerances and measurable experiment acceptance criteria.
- Select license terms when appropriate.

## Suggested next step

Start a chia control germination on a neutral surface as the baseline for later insert trials, record PETG and TimeMass spool details, and order quick-germinating seeds and moss. Then set the overall size and printing setup, then define a curved back segment with three insert sockets and measurable acceptance criteria. This is a proposed sequence, not a recorded user decision.

## Handoff practice

Update this page when project state changes. Link detailed decisions and evidence from `../build-log/`; do not duplicate a full session transcript here. Record checks actually run and distinguish pending physical tests from completed digital checks.

## Latest context update

Recorded materials on hand (TimeMass, black PETG, pantry chia, Cryogrip blue plates for H2C and P2S, a 0.8 mm nozzle), the dog in the household, and a proposed dog-safe plant shortlist with a chia control step; see the [2026-12-25 build log](../build-log/2026-12-25-materials-on-hand-and-plant-shortlist.md). No geometry, prints, or tests. Plant choices are proposals, not decisions. Next: run the chia control, record spool details, and start PETG prototyping on the P2S printers.
