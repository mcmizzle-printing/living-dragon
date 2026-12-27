# Dragon model spec — draft v0

**Status:** Draft, 2026-12-25. Proposed by Claude for Kevin's review; nothing here is approved. Values marked *(proposed)* need Kevin's decision.

## Outcome

A highly detailed, printable 3D model of the dragon that matches the hero image of the [concept board](images/living-dragon-concept.png): the large left panel. It must be printed in PETG, with the TimeMass insert sockets and planter volumes built in.

## Approach

AI generates the raw sculpt; scripted Blender work turns it into a print. Each stage ends at a gate with checks. Kevin approves the gates that depend on taste, and the measurable gates pass on their checks alone.

| Gate | Deliverable | Passes when |
| --- | --- | --- |
| G0 | This spec | Kevin approves requirements and the proposed values |
| G1 | Reference views of the dragon alone: front, side, back, three-quarter; plain background, flat light, no plants or inserts | Kevin approves; R1 and R4 features visible in the views |
| G2 | 3–5 raw AI meshes | Each scored against R1–R4 from renders at the hero camera; Kevin picks one |
| G3 | Cleaned master sculpt | R5 and R6 pass; detail coupon printed and approved |
| G4 | Functional master | R7–R9 pass |
| G5 | Printable sections | R10–R15 pass, all toolkit checks clean |
| G6 | First printed section | Fit and finish recorded in the build log |

## Requirements

### Form (match the concept)

- **R1 Pose.** Upright, seated dragon. The neck is an S-curve rising above the body, and the head is lowered and turned toward the viewer's right. The wing on the viewer's left is raised and spread behind the body. A clawed foreleg grips the rock. The tail curls around the front of the base. *Check:* side-by-side render at the hero camera; Kevin approves.
- **R2 Silhouette.** Render the model's silhouette from a camera matched to the hero image, and compare it with a mask traced from that image. Overlap (intersection over union) must be at least 0.80 *(proposed)*. *Check:* scripted mask comparison.
- **R3 Proportions.** Ratios of head length, neck length, torso height, wing span and tail length are within ±10% of landmarks traced on the hero image *(proposed)*. *Check:* landmark measurement script.
- **R4 Feature checklist.** Each item must be present:
  - two swept-back horns, brow ridges and defined jaw
  - eye sockets, sized for a possible glow insert
  - wing finger bones and a membrane
  - forelegs with claws gripping the rock, and a visible hind leg
  - transverse belly plates; overlapping body scales
  - a dorsal crest line, where the inserts go
  - the tail curl
  - a rocky base with planting pockets

  *Check:* checklist against renders.

### Detail

- **R5 Scales survive printing.** At full size: body scales 4–12 mm across with relief at least 0.6 mm deep; belly plates at least 0.8 mm deep; no detail finer than 0.5 mm that matters *(proposed)*. These are sized for a 0.4 mm nozzle at 0.12–0.16 mm layers. *Check:* depth sampling script, then a printed 60 mm detail coupon from the flank and the head.
- **R6 Mesh resolution.** Triangle edges no longer than 0.5 mm in detailed regions; closed, manifold mesh. *Check:* mesh statistics.

### Function

- **R7 Insert path.** 30–40 leaf sockets along the crest from head to tail tip, placed and tilted as on the concept. They use the socket geometry and clearance that experiment 003 selects. Each socket drains and can be reached for removal. *Check:* count, placement render and fit coupon.
- **R8 Planter volumes.** The base pockets and the space between the body and the wing hold soil. Each pocket has drain holes and a stated soil volume. *Check:* volume and drainage path in the model.
- **R9 Eyes** *(proposed: optional)*. Sockets for small glow inserts, or a solid eye.

### Printing

- **R10 Size.** 610 mm (two feet) from the bottom of the base to the highest point *(Kevin's working target; confirm)*.
- **R11 Sections.** Every section fits the chosen printer: the P2S has about 228 mm usable width, and the H2C 330 × 320 mm *(printer to confirm)*. Cuts sit at natural seams: wing roots, the base of the neck, along the tail, base to body.
- **R12 Printability.** Every section passes the printing-toolkit checks: watertight, on-bed, islands and the slicer check. PETG walls are at least 2.4 mm; the wing membrane is at least 3 mm. Decide whether supports are allowed for organic overhangs *(proposed: yes, tree supports, removable without scarring visible scales)*. The toolkit checks assume no supports.
- **R13 Joints.** Keyed and hidden, with alignment keys in pockets on both sides. No male part may protrude (per the mesh-preflight rules). The assembled dragon can be taken apart for repair.
- **R14 Stability.** The centre of mass sits inside the base footprint, and the assembled model, with wet soil, stays upright when tilted 10°. *Check:* computed, with a stated soil density.
- **R15 Budget.** Estimated PETG mass and print time for each section and in total, read from slicer results.

## Tools

- AI image generation for G1 and AI image-to-3D for G2. Service to be chosen; see the open questions.
- Blender 5.2 LTS, driven by scripts, for cleanup, detail, sockets, sectioning and renders at the hero camera.
- printing-toolkit checks (`ptk-*`) and the Bambu Studio slicer check for every section.

## Open questions for Kevin

1. Image generation: generate the G1 views himself in ChatGPT, or provide an API key so Claude can.
2. Image-to-3D: a free Hugging Face token (Hunyuan3D or TRELLIS hosted demos) or a paid service API key.
3. Permission to upload the concept image and generated views to the chosen services.
4. Size (R10), printer (R11), supports (R12) and eyes (R9).

## Progress

- **G1 reference views, 2026-12-25 (awaiting Kevin's approval):** made in ChatGPT through Claude in Chrome, in four rounds, from the concept board.
  - Round 1: a single turnaround sheet.
  - Round 2: separate views; head lowered; crest ridge strengthened.
  - Round 3: two full-size wings (Kevin's choice; the concept's night panel shows both spread); the planter basin with the tail along the rim; large plate scales; a more ornate head.
  - Round 4: a taller neck; a compact basin about as long as the body; the dragon on the back rim; a true front view.

  The round-4 set (`front-04`, `side-04`, `back-04`, `three-quarter-04`) is consistent across views and is the candidate for G2. The side view is drawn from slightly above, not a true profile. Images are kept in the git-ignored `work/reference-views/` with `SHA256SUMS`, not committed.
- **G1 approved by Kevin, 2026-12-25:** the round-4 set.
- **G2 raw meshes, 2026-12-25 (in progress):** free Hunyuan3D Hugging Face demo pages, driven through Claude in Chrome. Meshes and renders are in the git-ignored `work/meshes/` and `work/renders/g2/`.

  | Mesh | Model and input | Triangles | Result |
  | --- | --- | --- | --- |
  | 01 | Hunyuan3D 2.1, `three-quarter-04` only, octree 256 | 438k | Good front match; wings are flat sheets; back is guessed; scales soft |
  | 02 | Hunyuan3D 2.1, `front-04` only, octree 512, 50 steps | ~1.1M | Rejected: with no depth information the basin stretched into a long tray |
  | 03 | Hunyuan3D 2 multi-view, `front-04`, `back-04`, `side-04` as the right view; standard mode, high decoding | 1.23M | Best so far: correct proportions all round, compact basin, angled wings; detail soft, with scales largely lost and belly plates and head frills kept |

  Mesh 03 is the working candidate. Its detail is short of R5, so G3 must restore scale relief, for example with a displacement pattern in Blender. No mesh checks (R6, watertightness) have been run on 03 yet.
- **G2 pick, 2026-12-25:** Kevin approved mesh 03 and confirmed 610 mm (two feet) tall.
- **G3 step 1, master v0 (2026-12-25):** `cad/dragon/g3_master.py` applies the axis rotation, scales to 610 mm, puts the base on z = 0 and voxel-remeshes at 1.0 mm. Results for `work/meshes/g3-master-v0.stl`:
  - 3.21M triangles; no open edges; 6 non-manifold edges and one 8-vertex speck, both to clean up.
  - Overall 614 mm wide across the wings, 414 mm deep, 610 mm tall. The base footprint is about 414 × 372 mm.
  - Solid volume 20.9 L, about 26.5 kg as solid PETG, so the master must be hollowed. Surface area is 1.14 m², so a 2.4–3 mm shell is about 3.5–4.3 kg of PETG, an upper bound before thin parts and infill are counted.
  - Too large for any single bed (H2C 330 × 320 × 325 mm), so R11 sectioning is required.
- **G3 scale detail, first test (2026-12-25):** `cad/dragon/g3_scales_test.py` displaces the body with a 3D Voronoi cell pattern (14 mm cells, 1.5 mm deep, wings and base masked out). It is visible but reads as cracked mud rather than overlapping plate scales, and it fails R5's look. Directional overlapping scales need either a placed-scale method (Geometry Nodes instancing scale shapes along the body) or a more detailed source mesh.
- **Size decision (Kevin, 2026-12-25):** keep 610 mm (24 in), accepting about 4 kg of PETG. Next: try Hunyuan3D 3 on Tencent's official site for more surface detail before building a placed-scale method.
- **G2 mesh 04, Hunyuan3D 3.1 (2026-12-25):** Tencent's official site (hy3d.tencent.ai, Kevin's free account), model HY3D-V3.1, `front-04` plus `three-quarter-04` in the Right 45° slot (the site's image check rejected `side-04` and `back-04`), 1.5M-face limit. It sat in the free queue for roughly 4 hours and was downloaded at 23:25. File `work/meshes/hy3d31-04-front-tq-1p5m.glb`, converted to `.stl` in Blender; both are listed in `SHA256SUMS`.
  - 1,495,572 triangles; every edge is used exactly twice (no open or non-manifold edges); 1.01 × 0.65 × 0.96 in model units, Z up.
  - Clearly the best mesh so far, and close to R5 without added displacement: overlapping plate scales on the neck, flanks, haunches and back; ribbed belly plates; distinct claws, horns, frills and the crested head; finger bones and scalloped edges on the wings; a scaled tail coiled round the basin rim.
  - Weak points: the wings are thin membranes, and their thickness at 610 mm must be measured against R12 (≥3 mm) in G3; the tips of the wing spars end in balls, as in mesh 03; the back of the basin and tail are less defined than the front.
  - Proposal: replace mesh 03 with mesh 04 as the G3 source, rerun `g3_master.py` on it, and drop the Voronoi scale test. Awaiting Kevin's approval.
- **G3 source switched to mesh 04 (Kevin, 2026-12-26):** "Make it so." The Voronoi scale test is dropped.
- **G3 master v1 (2026-12-26):** `g3_master.py` now takes an up-axis argument and skips the voxel remesh when `voxel_mm` is 0. Mesh 04 is already manifold, and a 1 mm remesh would blur the scale relief. Run: `... g3_master.py -- work/meshes/hy3d31-04-front-tq-1p5m.stl work/meshes/g3-master-v1.stl 610 0 Z`. Results for `work/meshes/g3-master-v1.stl`, measured in Blender:
  - 1,495,572 triangles; one component; 0 non-manifold edges (R6 met for the raw surface).
  - 637 mm across the wings, 413 mm deep, 610 mm tall; the base footprint is about 391 × 334 mm.
  - Solid volume 16.8 L (about 21 kg as solid PETG); surface area 1.10 m², so a 2.4–3 mm shell is about 3.4–4.2 kg of PETG, an upper bound.
  - Wall thickness, sampled along the inward normal: wings 6.4 mm at the 5th percentile, 14 mm median, no samples under 3 mm, so R12's 3 mm wing minimum is met with margin. The worry about thin membranes was wrong: the wings are thick slabs, and could be thinned to save material.
  - Next: hollow to a shell (leaving the wings solid or lightly hollowed), plan the planter basin depth and drainage (R8), then section for the H2C and P2S beds (R11).
- **Pose change (Kevin, 2026-12-26):** "Lower pose." Master v1 sits upright like a statue; the concept crouches lower and longer. G1 reopens for round 5, in the same ChatGPT chat, from the concept board and `three-quarter-04`:
  - `three-quarter-05`: long and flat, lying along a shallow tray. It overshoots: it reads as asleep, is about twice as wide as tall, and the tray is too shallow for planting.
  - `three-quarter-05b`: low hindquarters, chest raised on forelegs gripping a rocky rim, tall S-neck with the head lowered and turned right, tail sweeping round the front of a deeper rocky basin. Closest to the concept's main panel so far. Recommended; awaiting Kevin's pick, then front, side and back views to match, then a new Hunyuan3D 3.1 mesh.
- **Round 5 picked (Kevin, 2026-12-26):** "B", so `three-quarter-05b` is the design. `front-05` was made to match it. Both were padded to 1024 px squares (`*-sq.png`) for Hunyuan3D 3.1, whose image check failed the originals at random and then passed them on a retry. Mesh 05 (Front plus Right 45°, V3.1, 1.5M faces) was queued at about 09:10, with 60 tasks ahead and a quoted wait of about 38 minutes.
- **Scale (Kevin, 2026-12-26):** "open to starting at a much smaller scale". Proposal: print a one-piece proof at about 200 mm tall first (1:3; it fits the P2S and H2C beds without sectioning), to check pose, detail, planter and stability cheaply. 610 mm stays the target for the final.
- **G2 mesh 05 and G3 master v2 (2026-12-26):** the Hunyuan3D 3.1 job finished after about 8.5 h in the free queue (downloaded 17:45). `work/meshes/hy3d31-05-front-tq-1p5m.glb` and `.stl` have 1,499,868 triangles. `g3_master.py ... 610 0 Z` gives `work/meshes/g3-master-v2.stl`; all files are listed in `SHA256SUMS`.
  - One component, 0 non-manifold edges.
  - At 610 mm tall: 820 mm across the wings, 586 mm deep; the base footprint is about 486 × 508 mm. Solid volume 34.5 L, surface area 1.69 m², so a 2.4–3 mm shell is about 5.1–6.4 kg of PETG.
  - Wings 8.2 mm at the 5th percentile, 17.7 mm median; nothing under 3 mm.
  - Look: chest raised on forelegs on the basin rim, tall S-neck with the head lowered and turned right, the tail sweeping round the front, scales and belly plates kept; wing-spar tips still end in balls.
  - The lower pose is much wider, so 24 in tall now means about 82 cm across, against 64 cm for v1. The final size needs Kevin's review after the proof.
  - Proof sizing: at 200 mm tall it is 269 × 192 mm, which fits the H2C (330 × 320 × 325) in one piece but not the P2S (228 mm usable). About 170 mm tall is the largest that fits the P2S.
  - The free Hugging Face Hunyuan3D 2.1 fallback refused: the ZeroGPU quota for visitors who aren't signed in is used up.
- **Proof sizing (Kevin, 2026-12-27):** "I'm fine with scaling down if needed"; the printers are free when he wants them. Rotated 58° about Z, master v2 at 200 mm tall has a 212 × 212 mm footprint, so it fits the P2S (228 mm usable) as well as the H2C. Unrotated it is 269 × 192 mm.
- **G5 proof, first build (2026-12-27):** `cad/dragon/proof.py -- work/meshes/g3-master-v2.stl work/meshes/dragon-proof-200.stl 200 58` scales, rotates and centres the master at (128, 128).
  - `ptk-check-all`: 212.0 × 211.7 × 200.0 mm, 1,499,868 triangles, 0 open edges, on the bed.
  - `ptk-islands`: 55 islands and 210 cantilevers. Islands at z < 1 mm are separate patches of the base touching the plate. The rest are the downward-facing tips of an organic sculpture: claws, scale edges, the chin and the wing-spar balls (z ≈ 186 mm). This was expected; a sculpture needs supports, as R12 allows.
  - Farmhand slice (P2S, 0.20 mm Standard, PETG, supports off): 14.6 h, 388 g, with Bambu's floating-regions warning. Farmhand's slice tool has no support option, so the supported slice has to be checked in Bambu Studio with tree supports.
- **Proof slice in Bambu Studio (Kevin, 2026-12-27 12:01):** P2S, 0.4 mm nozzle, 0.20 mm Standard, Generic PETG only, 10% gyroid infill, Auto brim, tree supports in PETG (Kevin and Claude agreed a PLA interface would mean a swap and purge on many layers, so that waits for the H2C sections). Result: 20 h 55 min, 432.9 g in total (325.9 g model plus 107.0 g support), 0 filament changes. Bambu still reports 3 overhang regions it could not support; the preview at layer 946 (189.2 mm) shows supports reaching the wing tips, so the 3 are presumed to be small tips. Accepted for a proof.
- **Proof parked (Kevin, 2026-12-27):** "Let's park it for the time mass inserts." The 200 mm proof (about 21 h, 433 g) would mainly test the look. It wouldn't test the open risks: insert fit (experiment 003), section joints, scale detail at full size and planter drainage. `dragon-proof-200.stl` and `proof.py` are kept. Possible later options: a 100 mm look proof, or one full-scale section (for example the head and neck) once the master has sockets and is hollowed. Next: TimeMass leaf inserts for experiment 003, possibly tonight.
- **Look approved (Kevin, 2026-12-27):** "The looks is perfect. I can see it in studio." Master v2's pose and detail meet R1 on Kevin's review of the Bambu Studio view, so no look proof is needed. R2 and R3 (scripted silhouette and proportion checks) have not been run. Remaining G3 and G4 work: hollow the shell, planter depth and drainage (R8), crest sockets (R7, after experiment 003), then sectioning (R11) and the final size decision (R10, now about 82 cm across the wings at 610 mm tall).
- **Colour and finish (Kevin, 2026-12-27):** black PETG body; Kevin will order more filament. The finish is a grey dry-brush to bring out the scales, "maybe with something sparkly". Proposed, not yet chosen: a metallic or interference (colour-shift) acrylic over the dry-brush, or a glitter "galaxy" black PETG. Seal with a water-resistant varnish because the planter is watered. Keep paint out of the insert sockets (it changes the fit clearance) and out of the soil areas.
- **Placement, pedestal and plant care (2026-12-27, parked for later):** Kevin may not have room for 24 in and is "thinking" about a pedestal. The size options and the moss light and moisture notes are in [status.md](status.md) under Open decisions. A pedestal could hold a drip tray, a wicking reservoir, a hidden LED (grow light that also charges the glow inserts) and add display height. One piece on the H2C tops out at about 290 mm tall, rotated.
