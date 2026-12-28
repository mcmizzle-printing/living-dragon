# TimeMass Glowing Plant Vitamin — Timeplast

**Status:** Product identified from Kevin's link and on hand (Kevin, 2026-12-25); no project print or plant tests performed.

## Supplier sources

Reviewed 2026-09-07:

- [Product page](https://www.timeplast.com/shop/p/glowing-plant-vitamin)
- Timeplast subscription welcome email, 2026-08-22, supplied by Kevin 2026-12-25 (summarized below).
- [TimeMass user manual](https://www.timeplast.com/s/TimeMass-user-manual.pdf), 201-page earlier edition: product section begins at PDF page 190 (page numbering within the document is inconsistent). Superseded by Edition 2 below.
- TimeMass User Manual, **Edition 2, October 2026** (71 pages), supplied by Kevin 2026-12-25. Summarized in the next section; it takes precedence over the older manual and the product-page readings where they differ.
- Safety Data Sheet TPLST0021, revised 2026-07-23, linked from the TimeMass page; summarized in `docs/safety.md`.

Supplier readings are as of 2026-12-25. Timeplast's site has been substantially revised recently (Kevin, 2026-12-25), so pages may not match these notes later. Both GPT print-assistant links (the one in the subscription email and the newer one on the TimeMass page) returned a ChatGPT 404 for Claude and for Kevin on 2026-12-25. Local copies of the three supplier 3MF files, both manuals and the SDS are in the ignored folder `work/supplier-docs-2026-12-25/` with a `SHA256SUMS` file; they are not committed because the license is unknown.

## User manual Edition 2 (October 2026)

Supplier statements, unverified. Teal-marked values in the manual were "updated in Edition 2". Points that change this project's records:

- **Spool: 350 g** of filament per spool, made in Winter Springs, Florida. With the 559 g gross reading, this implies a spool tare of about 209 g (not weighed).
- **Material:** Timeplast's proprietary polyethenol, about 70% water. Plant Vitamin core: 70% structured water and 20% calcium carbonate, plus carbon, nitrogen, phosphorus and sulfur compounds. Glowing Plant Vitamin adds strontium aluminate. The manual suggests "planter inserts and pot holders" and "seedling trays that dissolve" for Plant Vitamin, and "indoor planters with a soft glow" for Glowing Plant Vitamin.
- **Dissolution:** starts only with continuous contact with **flowing** water; **stagnant water makes the material swell instead**. Rate depends on the lifespan grade (Active, Extended, Delayed, Passive), flow, temperature and wall thickness. Reference: each 0.3 mm layer of Active dissolves in about 5 minutes. The manual does not say which grade Plant Vitamin or Glowing Plant Vitamin is built on. Watering a planter is flowing water, so this is the main unknown for insert life; experiment 003's wet fit and `002-water-exposure` should cover both flowing and standing water.
- **Profile:** one Standard profile for all three of Kevin's filaments (Glowing Plant Vitamin, Photovoltaic, Cinnamon Detergent), tested on a Bambu Lab A1 with a 0.8 mm nozzle. Nozzle 230°C, range 220–240°C; "decomposition (occurs above 240 °C)"; melts at about 165°C. This replaces the older manual's 230–245°C and ~250°C. Bed 95°C textured or no plate, about 75°C on CryoGrip blue. Textured plate recommended; brim 6 mm, skirt 2 loops; pressure advance 0.05 (start G-code `M900 K0.05`); **prime tower on**, 40 mm wide, "purges early water vapor". Fan 15% max, none for the first 3 layers. Ventilate and open the printer door.
- **Drying: 55°C for 24 to 48 hours for all filaments.** The 68°C options from the product page are gone. Glowing Plant Vitamin is listed as an optical filament: "use the full 24 to 48 hours; moisture causes micro-bubbles that cut clarity and glow." Before the 24 h run below, the spool had only about 2 h at 65°C plus 0.5 h at 55°C.
- **Feeding:** "works with AMS and other multi-material systems that pull filament, as well as with direct feeding". The older manual said it does not work with "push AMS systems like Bambu Lab's", and the supplier 3MF notes say the same. Edition 2 no longer names Bambu but still says "pull". Keep the external spool until Timeplast confirms (added to the question list).
- **Print failures:** check for stop-and-start extrusion first, then lower the nozzle 10°C within 220–240°C. Design for long continuous extrusion paths.
- **Naming:** "Cinnamon Detergent (formerly Cinnamon Soap)", Gen 5 Detergent formula, subscriber release, external use only. Photovoltaic contains zinc oxide nanoparticles, multi-walled carbon nanotubes and graphite; see `docs/safety.md`.

## Product-page guidance and claims

The supplier describes a printable filament containing strontium aluminate and plant-supportive additives, with gradual dissolution in water. Nutrient benefit and dissolution performance remain supplier claims, not project results.

Product-specific directions specify a 0.8 mm nozzle, Cryogrip blue plate, and drying at 68°C for at least 24 hours. The embedded printing section instead names “Stick, Spark & Glow” and lists two hours of drying. Do not adopt that section as a verified profile for this product; resolve the mismatch before setting machine parameters.

Product page re-read 2026-12-25 (page partly truncated in the fetch): it now gives drying as "68 C (155 F) for at least 2 hours, or 55 C for 24 to 48 hours", which differs from the 68°C for at least 24 hours recorded on 2026-09-07; the page may have changed. It still says to "always use a 0.8mm nozzle" and recommends a CryoGrip blue plate. It also states: the product is "For Subscribers only"; listed price $40.99; filaments are "not vacuum-sealed"; TimeMass filaments are "not toys" and should be kept "out of reach of children and pets at all times." Diameter (1.75 ± 0.15 mm) and "Mass: 0.77lb" (about 349 g) appear in a block describing all of the supplier's filaments, so they may not be specific to this spool, and the page does not say whether 0.77 lb is net filament or includes the spool.

On hand (Kevin, 2026-12-25): a 0.8 mm nozzle and two BIQU plates bought for this product. Plate details come from price-watcher's records of Kevin's BIQU order (bought directly from BIQU, ordered 2026-09-07, delivered about 2026-09-15):

| Plate | Listed fit | Recorded surface |
| --- | --- | --- |
| BIQU Panda BuildPlate CryoGrip Pro, 330 × 320 mm | Bambu H2C/H2D | "Blue/Glacier fine textures" |
| BIQU Panda BuildPlate CryoGrip Pro, 256 × 256 mm | X2D/P1/P2/X1/A1 (P2 family; P2S not named) | "Blue/Glacier fine textures" |

Per the same records, Kevin treats the 256 mm plate as dedicated to Timeplast, not a general spare. [BIQU product page](https://biqu.equipment/products/biqu-panda-buildplate-cryogrip-pro).

Not confirmed: that "CryoGrip Pro, Blue/Glacier" is the exact "Cryogrip blue plate" the supplier means (check the product page's variant list or the plate's label), that the 256 mm plate fits the P2S, and that the 0.8 mm nozzle is hardened (strontium aluminate is generally considered abrasive). The H2C is busy, so Kevin will install the 0.8 mm nozzle in a P2S for the first TimeMass prints (2026-12-25). No print has been run.

## Supplier print profile — starting point, not validated

The product page (re-read 2026-12-25) carries the supplier's generic profile, labelled "for TimeMass Stick, Spark & Glow, tailored for printers with a 0.8 mm nozzle"; the Photovoltaic and Cinnamon Soap pages carry the same values. Key settings: 230°C nozzle (220–240°C; decomposition "begins above 240°C"), bed about 75°C on CryoGrip blue or 95°C on textured PEI with glue stick, 0.3 mm layers (0.35 mm first layer), 0.8 mm line widths, 2 walls, 20–25% grid infill, max volumetric speed 12 mm³/s, flow ratio 92%, pressure advance 0.05, retraction 0.4 mm at 15 mm/s, no fan for the first 3 layers and 15% maximum after, brim 6 mm, prime tower on, extruder door open. The TimeMass user manual (201-page PDF, read 2026-12-25) has a Glowing Plant Vitamin section (pp. 190–194) whose profile pages are the same embedded images as its Cinnamon Soap and Passive Cooling sections, so no product-specific profile exists in either source. The manual says the profile was "tested on the Bambu Labs A1 printer" with a 0.8 mm nozzle and differs from the product page in two places: nozzle range 230–245°C (page: 220–240°C) and decomposition at "~250°C" (page: above 240°C). Use 240°C as the working ceiling. The manual's bed temperature is 75°C with no plate type named. The full list was sent to the Farmhand session on 2026-12-25 to build presets; Density is not published.

Presets created by the Farmhand session with Kevin's approval (2026-12-25), as Bambu Studio user presets for the P2S with a 0.8 mm nozzle; checked in the preset files the same day:

- Filament: "Timeplast TimeMass Glowing Plant Vitamin (supplier start) @Bambu Lab P2S 0.8 nozzle", id `P3f5ee9e`. Nozzle 230°C (max 240°C), flow ratio 0.92, max volumetric speed 12 mm³/s, fan max 15%, retraction 0.4 mm, density 1.30 (estimate; supplier file gives 1.241, update pending). Bed 95°C for textured/engineering/high-temp plate types, 75°C for cool/supertack types. For the BIQU CryoGrip, choose a 75°C plate type in Bambu Studio. Notes field carries the external-spool, door-open, and safety guidance.
- Process: "0.30mm TimeMass (Timeplast start) @BBL P2S 0.8 nozzle": 0.3 mm layers, 0.35 mm first layer, 2 walls, prime tower off (single filament; differs from the supplier's "on"). Edition 2 gives a reason for the tower, purging early water vapor, so turning it on is now proposed (Kevin's decision).

Presets updated by the Farmhand session on Kevin's approval ("Do it", 2026-12-25), same IDs. Checked in the preset files the same day:

- All three filaments: density 1.241, type TPU, overhang fan 15% at a 95% overhang threshold, vitrification 30°C, AMS drying 55°C for 24 h. These match Timeplast's P1S project file. Nozzle still 230°C with a 240°C ceiling; 75°C on cool and supertack plate types.
- Kept different from the supplier file on purpose: aux fan 0 (supplier 70%) and hardened-nozzle requirement HRC 40 for Glowing Plant Vitamin and Photovoltaic (Cinnamon Detergent HRC 3).
- Process: prime tower on, 40 mm wide, 4 mm brim; sparse infill 100 mm/s, internal solid infill 120 mm/s.
- Farmhand's CLI re-slice of `leaf-insert-v1.stl` on P2S 0.8: 0.3 h, 4.5 g, bed 95°C, no warnings (reported, not rerun here). Whether the single-filament slice actually generates the prime tower has not been checked.
- Farmhand's own slicer cannot slice for a 0.8 mm nozzle yet, so slice in Bambu Studio. Farmhand's CLI test of `leaf-insert-v1.stl` on textured PEI: 0.3 h, 4.8 g (at the estimated density), no warnings. H2C 0.8 mm presets come later.

## Supplier Bambu project files (2026-12-25)

Timeplast's TimeMass page ([print profile section](https://www.timeplast.com/timemass#tp-profile)) offers "One profile, every spool" as Bambu project files for the A1, P1S and H2C with a 0.8 mm nozzle. Kevin downloaded the A1 file; Claude fetched the [P1S](https://www.timeplast.com/s/TimeMass-All-Filaments-P1S-08mm-8ww2.3mf) and [H2C](https://www.timeplast.com/s/TimeMass-All-Filaments-H2C-08mm-8p93.3mf) files. All three carry the same filament ("TimeMass 0.8mm") and process ("TimeMass All Filaments 0.8 mm"). The files themselves are not stored here.

Compared with the Farmhand presets, the core settings match: nozzle, flow, pressure advance, volumetric limit, retraction, fan, layers, walls, infill, main speeds and brim. Differences:

- **Density 1.241 g/cm³**, the first figure from the supplier. Previously estimated at 1.30.
- Filament type **TPU** in the supplier file; the preset says PLA. The supplier's notes say "AMS systems push the filament, so they do not work with TimeMass."
- The supplier's notes say "start 230 C, prints best at 240 C"; 240°C is also the stated ceiling.
- Other differences (aux fan 70% vs 0, overhang fan thresholds, two infill speeds, prime tower, plate temperatures for non-PEI plates, nozzle hardness flag) were sent to the Farmhand session for Kevin to decide. The preset keeps 75°C for the CryoGrip and a hardened-nozzle requirement on purpose.

The same page links a Safety Data Sheet (TPLST0021, revised 2026-07-23) and a newer GPT print assistant; the link in the subscription email no longer works.

## Subscription welcome email

Kevin received this product as the first month of a TimeMass subscription. He supplied Timeplast's welcome email (dated 2026-08-22) on 2026-12-25; the email itself is not stored here. It adds these supplier statements, all unverified:

- The product is a subscriber-exclusive filament made with "non-toxic strontium aluminate" and the supplier's plant vitamin formula.
- The enclosed project is a glowing seed pod planter, with an STL linked from the email (not yet downloaded into this repository). The supplier suggests printing it at 35% scale as a seed starter, then 65%, 85%, and 100% as the plant grows.
- After printing, rinse the pod thoroughly with water "to activate the plant vitamins and glowing effect."
- While the pod is still wet, fill it about three-quarters with potting soil, lightly compressed; sow seeds on the surface and cover with about 1/4 inch (6 mm) of soil; mist to keep it damp but not saturated; germinate somewhere warm and shaded, then move to light.
- Recommended plants: herbs, small flowers, succulents.
- Print parameters are referred to a supplier-made ChatGPT assistant rather than published settings. Treat its output as unverified guidance, like the manual's conflicting drying times.

Project implications, proposed: the supplier's own usage puts seeds in potting soil held by a TimeMass pod, not on bare filament. Dorsal insert designs should therefore be evaluated with a soil-holding pocket as well as bare-surface seed retention. The supplier's rinse step is a water exposure before planting; record it in `002-water-exposure` and the glow measurements. Printing the supplier's seed pod at 35% is a candidate first TimeMass print, separate from dragon geometry.

## Quantity on hand

Kevin estimated 200–300 g on the spool. Measured 2026-12-25, before drying: **559 g gross** (filament plus cardboard spool) on Kevin's kitchen scale, photographed (scale accuracy not verified). The empty spool has not been weighed; a cardboard spool of this size is assumed to weigh roughly 150–250 g, so net filament is estimated at about 310–410 g. The supplier's line-wide spec is 0.77 lb (about 349 g), which fits inside that range and suggests a spool of about 210 g, but this is not confirmed. The spool label's product checkboxes were not legible as ticked in the photo, so the photo alone does not confirm which TimeMass product this spool holds; Kevin identified it as Glowing Plant Vitamin. The 559 g reading is the pre-drying baseline for measuring mass loss. Rough planning estimate, not a measurement: a leaf insert might weigh about 5–10 g at the two-foot size (density and insert geometry unknown), and the concept shows roughly 30–40 dorsal inserts, so a full set could use about 150–400 g before test prints and waste. Proposed: spend this spool on prototypes and trials, and note that the product page lists it as subscribers-only, so more may not be available on demand. Weigh the spool again after drying (same scale) to record mass loss, and weigh an empty TimeMass spool if one becomes available to fix the tare.

## Drying plan — proposed, not validated

Kevin will dry TimeMass in his Bambu AMS 2 Pro (2026-12-25). Bambu lists the AMS 2 Pro's maximum drying temperature as about 65°C (not yet checked against the unit's own documentation), which cannot reach the 68°C option but can run the supplier's lower-temperature option, 55°C for 24 to 48 hours (product page, 2026-12-25). Proposed: dry at 55°C for 48 hours and weigh the spool before and after to record mass loss. Whether this dries this product adequately is untested.

First run (Kevin, 2026-12-25): AMS 2 Pro at 65°C for 4 hours, started from 559 g gross. 65°C is inside the supplier's 55–68°C range; 4 hours is between its two stated options (68°C for at least 2 hours, 55°C for 24–48 hours), so adequacy is untested. Readings (Kevin, photographed; scale reads in 1 g steps, so each loss is ±1 g):

| Drying so far | Gross mass | Change |
| --- | --- | --- |
| 0 h | 559 g | — |
| about 2 h at 65°C (mid-run check) | 556 g | −3 g |
| about 2 h at 65°C, 0.5 h at 55°C, then about 1 h of the 24 h run, mostly at 45°C while PLA printed (reported 14:26) | 553 g | −6 g total, −3 g since last check |
| about 2 h at 65°C, 0.5 h at 55°C, then about 5.6 h of the 24 h run (Farmhand fleet read at 18:48: AMS A still at 45°C, 1103 min left, P2S-1 printing PLA) (reported 18:49) | 550 g | −9 g total, −3 g since last check |
| as above, plus the start of the new 55°C 24 h run (started about 20:41, reported about 21:00; a first report of 499 g was corrected by Kevin to 549 g) | 549 g | −10 g total, −1 g since last check |
| as above, plus about 18.0 h of the new 55°C run (reported 2026-12-26 14:43) | 542 g | −17 g total, −7 g since last check |
| as above; the 55°C run ended about 20:41 on 2026-12-26, then the spool sat unheated in the closed AMS at about 12% humidity (reported 2026-12-27 18:03) | 537 g | −22 g total, −5 g since last check |

Kevin stopped the dry after about 2 hours (a little past the 556 g reading) so P2S-1 could print the PETG segment, then restarted it during the print: AMS 2 Pro set for 2 hours, which the printer capped at 55°C while printing (Farmhand fleet read, 11:54). The 55°C restart was stopped about 90 minutes early (Farmhand), so drying before the long run was about 2 h at 65°C plus 0.5 h at 55°C. A 55°C, 24-hour run then started on P2S-1's AMS A at about 12:27 on 2026-12-25, ending about 12:27 on 2026-12-26; Kevin chose 24 h, the AMS's single-run maximum. That brings the total to about 26.5 h. A Farmhand fleet read at 13:44 showed AMS A drying at **45°C** (labelled PETG, 1408 min left) while P2S-1 printed a PLA job, and the TimeMass spool did not appear in any AMS A slot (A1 PETG, A2 PLA, A3 and A4 empty). Not yet resolved: whether the run restarted, what temperature it holds once the PLA job ends, and where the spool sits. Edition 2 of the manual (supplied later the same day) calls for 55°C for the full 24 to 48 hours for this optical filament, so the proposal is now: continue at 55°C until at least 24 hours in total, reweighing every few hours; treat the spool as dry when it loses less than about 1 g in 2 hours, then confirm with a test print. Update 20:57: Kevin reported the dryer "back at 55". The Farmhand fleet read at 20:57 confirms a new run on AMS A: 55°C, 24 h, 1424 min left (AMS at 51.2°C and heating), so it ends about 20:41 on 2026-12-26. P2S-1 is printing PETG frames (job frames-C-1B1B2-3, about 9.5 h), and the AMS is holding 55°C while it prints. The fleet read still lists no TimeMass spool in AMS A (A1–A3 PETG, A4 empty). Kevin thinks the spool sits unloaded in slot A4, which is why the AMS reads A4 as empty; the dryer heats the whole unit, so it still dries. Kevin also notes the spool is too small to feed from the AMS anyway, so printing uses an external spool holder regardless of the pull/push question. The 55°C run ended about 20:41 on 2026-12-26 (Farmhand showed the AMS A dryer idle at 10:40 on 2026-12-27, with humidity at 12%). Kevin is leaving the spool in the closed AMS and will weigh it that evening. After drying, feed from an external spool holder or dry box rather than through the AMS, per the manual guidance below.

## Supplier seed pod STL — digital checks only

Kevin supplied the seed pod STL from the subscription email (2026-12-25). It is a third-party file with unknown license terms, so it is kept only in ignored scratch space (`work/supplier-seed-pod/seed_pod.stl`), not committed.

Checks run 2026-12-25 with printing-toolkit v0.3.0 in a scratch virtual environment, plus ad-hoc measurement scripts:

- Binary STL exported from OpenSCAD; 1,480 triangles; every edge shared by exactly two triangles (closed mesh).
- Shape: open-topped cylinder with four vertical ribs. Outer diameter 100 mm (110 mm across the ribs), 125 mm tall, 4 mm walls, 3 mm floor with openings (likely drainage holes). Solid volume 202 cm³.
- `ptk-check-all`: watertight; flagged "off bed" because the mesh is centered on the origin rather than at the toolkit's P2S bed position. The base sits at z = 0, so this is a placement note, not a defect.
- `ptk-islands`: clean (worst unsupported reach 0.00 mm). The toolkit documents a blind spot for curved overhangs.
- `ptk-render`: looked at; matches the description above.
- Not run: `ptk-slicecheck`, because the toolkit's P2S slicer assumptions have not been checked for a 0.8 mm nozzle.

At the supplier's scales:

| Scale | Size (diameter × height) | Wall / floor | Solid volume | Rough mass at an assumed 1.3 g/cm³ |
| --- | --- | --- | --- | --- |
| 35% | 35 × 44 mm (39 mm across ribs) | 1.4 / 1.05 mm | 8.7 cm³ | about 11 g |
| 65% | 65 × 81 mm | 2.6 / 2.0 mm | 55.5 cm³ | about 72 g |
| 100% | 100 × 125 mm | 4.0 / 3.0 mm | 202 cm³ | about 260 g |

The density is an assumption, not a supplier figure. At 35% the wall is narrower than two 0.8 mm extrusion lines, so the slicer may print it as one or two lines; check the slice preview. A 100% pod could use most of the spool.

## Manual limitation

The older manual advised against Bambu push-type AMS feeding and recommended manual swaps. Edition 2 says AMS systems that pull filament work, without naming Bambu. Verify the feed path with Timeplast before using the AMS; the project has no validated P2S or H2C preset.

## Project implications — proposed, not validated

Use removable inserts with a separate structural body so insert changes can be measured and replacements fitted. First test extrusion and dry fit, then water exposure, then seed retention and growth with a comparison group. Define measurements and acceptance criteria before each trial.

Record batch, initial mass and dimensions, drying conditions, exposure duration, water conditions, retained fit, and standardized glow photographs. Keep the glow measurement separate from plant response.

## Still needed

- Exact spool/batch and product-specific technical/safety documentation.
- Confirmed feed path on the P2S (external spool, not AMS) and a validated P2S print profile with the 0.8 mm nozzle.
- Resolution of conflicting supplier instructions and a validated print profile.
- Species, growth medium, dose, dissolution rate, and exposure conditions.
- Physical fit, water-exposure, glow, and plant-growth evidence.

The product identity is established; full formulation and suitability for this design are not.
