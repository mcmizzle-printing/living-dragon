# Project status

Updated: 2026-12-27

## Established

- GitHub repository: `mcmizzle-printing/living-dragon` (private).
- Local checkout: `/Volumes/External/Printing/living-dragon` (`~/Printing` is a symlink to `/Volumes/External/Printing`), per Kevin's location preference.
- Kevin uses both Claude and Codex. Shared instructions live in `../.context/context.md`; root `AGENTS.md` and `CLAUDE.md` are plain Markdown prompts directing each tool to read it, per Kevin's preference for a single context source and simple text entry points.
- The requested directory structure and starter documentation exist.
- Kevin prefers a large build and is leaning toward H2C for plate size; H2C is the provisional planning target.
- Roughly two feet tall was the working target; on 2026-12-27 Kevin said 24 in may not fit anywhere at home, so the size is under review (see Open decisions).
- Kevin designates `mcmizzle-printing/printing-toolkit` as the home for common printing tooling; Living Dragon keeps project-specific design and experiment work.
- [Bootstrap plan](bootstrap.md) records the proposed first coupon and tooling integration sequence.
- TimeMass Glowing Plant Vitamin and black PETG are on hand (Kevin, 2026-12-25). Spool weights and drying are recorded in the [material profile](../profiles/timemass-glowing-plant-vitamin.md).
- Pantry chia is on hand; no other seeds or starter plants yet.
- Kevin owns an H2C and two P2S printers. The H2C is busy, so prototyping starts on the P2S printers (Kevin, 2026-12-25).
- BIQU CryoGrip Pro plates for both H2C and P2S, and a 0.8 mm nozzle, are on hand. Kevin will install the 0.8 mm nozzle in a P2S for TimeMass prototyping (Kevin, 2026-12-25).
- The household has a dog; plant choices and detachable parts must account for it.

## Current state

**Dragon model.** The dragon is being built by spec-driven development in [`dragon-model-spec.md`](dragon-model-spec.md), whose Progress section is the detailed record. The workflow:

1. ChatGPT reference views, driven through Claude in Chrome.
2. Hunyuan3D 3.1 meshes on hy3d.tencent.ai, Kevin's free account. The free queue takes about 4–9 h.
3. Blender scripts in `cad/dragon/`.

The current master is **v2 (lower pose, design B)**, `work/meshes/g3-master-v2.stl`. It is one manifold piece, and Kevin approved its look on 2026-12-27 ("The looks is perfect"). It has no hollowing, sockets, planter cavity or drainage yet. The renders page is the private artifact https://claude.ai/artifact/BkDvn5hYGDSZnW2BrS3XHC. AI-generated images and meshes stay in the git-ignored `work/`, with `SHA256SUMS`.

The 200 mm one-piece proof is **parked** (Kevin, 2026-12-27). The file `work/meshes/dragon-proof-200.stl` and the script `cad/dragon/proof.py` are kept. In Bambu Studio it sliced at about 21 h and 433 g, with PETG tree supports. It would have tested only the look, which Kevin has now approved.

**Inserts and sockets.** Back segment v1 (PETG) was printed on 2026-12-25. Leaf insert v1 (`stl/prototypes/leaf-insert-v1.stl`, 50 × 26 × 16 mm) has not been printed. Experiment 003 (socket fit) is next and may run tonight: see "Suggested next step".

**TimeMass spool.**
- The last 55°C drying run ended about 20:41 on 2026-12-26.
- Weights so far: 559 g at the start, then 542 g on 2026-12-26 14:43.
- It sits unloaded in P2S-1's AMS A4 at about 12% humidity.
- It is too small for the AMS, so it must print from an external spool holder.
- Kevin will weigh it tonight.

**Chia control.** Started 2026-12-25 at 10:30. No sprouts at about 48 h (2026-12-27), which is still within the expected 2–4 days at 68°F.

**Decisions made 2026-12-27 (Kevin):**
- Black PETG body, with a grey dry-brush finish and "maybe something sparkly". Kevin will order more filament.
- Plants: moss and/or short low-light plants. Chia is the test plant.

## Open decisions

- **Size and placement.** 24 in tall is about 82 × 59 cm, and Kevin can't think of a place for it. Options, recorded in the spec:
  - about 11.5 in (290 mm) in one piece on the H2C, rotated: about 39 × 28 cm, about 1.2 kg
  - 15 in: 51 × 37 cm, 3–5 pieces
  - 18 in: 61 × 43 cm
  - 24 in: 8–12 pieces

  Kevin is considering a **pedestal**.
- **Pedestal (idea, 2026-12-27).** It could hold a drip tray, a wicking water reservoir for steady moss moisture, a hidden LED light (a grow light that also charges the glow inserts), and raise the dragon to display height.
- **Light and moisture for moss** (general guidance, not measured):
  - Light: bright indirect light, no direct sun. Room light alone is probably too dim long term, so plan a small white LED on a timer for 8–12 h a day.
  - Moisture: this matters more than light indoors. Use a wick reservoir and misting, and keep it away from heating vents.
- **Insert size for smaller dragons.** Below about 15 in, the crest is too narrow for the 50 mm leaf, so a smaller leaf (about 30–35 mm) is needed. Moss goes in as pieces, so the cup should be wide and shallow.
- **Sparkle finish.** Options: a gunmetal dry-brush, green interference paint, mica powder, or glitter "galaxy" black PETG. Seal against water, and keep paint out of sockets and soil.
- **Placement.** Indoors on a shelf or table now looks likely, since low-light plants don't need a window. Not confirmed.
- Choose the experiment 003 clearance from the fit test.
- Choose license terms when appropriate.

## Suggested next step

1. **Experiment 003 on P2S-1** (frees up about 18:30 on 2026-12-27 after its frames plate):
   1. Caliper-measure the three segment pockets first.
   2. Install the 0.8 mm hardened nozzle and fit the CryoGrip plate. Feed from an external spool holder, with the door open.
   3. In Bambu Studio, use the "Timeplast TimeMass Glowing Plant Vitamin (supplier start)" preset at 0.3 mm layers, with a 75°C plate type. Print `leaf-insert-v1.stl` × 4 (one spare): about 20 g and about 1 h.
   4. Farmhand's slicer can't do 0.8 mm yet; send through Farmhand anyway, which needs a preview and Kevin's yes.
   5. Weigh the spool before and after.
   6. Then dry fit and wet fit per the protocol.
   7. Restore the 0.4 mm nozzle if the frames jobs need it.
2. **Decide the size** from a real spot (and pedestal or not).
3. **Then the G4 work in Blender on master v2:** hollow it, add the planter basin and drainage, crest sockets at the 003 clearance (insert sized to the chosen dragon size), and a pedestal if wanted. Section it only if the size needs more than one piece.

## Handoff practice

Update this page when project state changes. Link detailed decisions and evidence from `../build-log/`; do not duplicate a full session transcript here. Record checks actually run and distinguish pending physical tests from completed digital checks.

## Latest context update

2026-12-27: The lower-pose master v2 is approved for its look. The 200 mm proof is parked in favour of the TimeMass insert test. The finish is black with a dry-brush, the plants are moss or low-light, and the size is under review because of placement, with a pedestal being considered. Details are in the [dragon spec](dragon-model-spec.md) Progress section, the [material profile](../profiles/timemass-glowing-plant-vitamin.md) and the [2026-12-25 build log](../build-log/2026-12-25-materials-on-hand-and-plant-shortlist.md).
