# Safety review

This is an unfinished review checklist, not a safety certification.

Before building or testing, document:

- Applicable supplier instructions and safety data for each material.
- Intended users, location, and foreseeable contact with people, pets, or plants. The household has a dog: check every plant against the ASPCA toxic-plant list, and review chewable or detachable parts and insert-material ingestion. The TimeMass product page says its filaments should be kept out of reach of children and pets at all times.
- Printing and post-processing requirements from equipment and material suppliers.
- Stability, sharp edges, small detachable parts, and mechanical failure modes.
- Water containment, drainage, cleaning access, and any nearby electrical equipment.
- Whether the exact insert product is intended for the proposed plant and water exposure.
- Experiment stop criteria and disposal procedures based on the materials used.

Record unresolved issues and their disposition in the build log. Do not label parts production-ready until the relevant checks have been completed.

## Supplier safety documents (read 2026-12-25)

Supplier statements, not project findings. Sources: TimeMass User Manual Edition 2 (October 2026) and Safety Data Sheet TPLST0021 (revised 2026-07-23); local copies in `work/supplier-docs-2026-12-25/`, not committed.

**Manual, all TimeMass filaments:** "Not toys. Keep filaments and prints away from children and pets." "Not for food contact, human consumption or animal consumption." "Comprehensive toxicity testing of the finished products is not complete yet." Ventilate, open the printer door to release water vapor, avoid long nozzle dwell at high temperature, and wear gloves when handling filaments with active ingredients.

**SDS scope:** it covers only Timeplast's generic water-based PVA co-polymer (70–95% water; CAS 25213-24-5 at 5–30%; a CMIT/MIT preservative at 0.0038%). It lists H317 (may cause an allergic skin reaction) for industrial use, an oral acute toxicity estimate above 2000 mg/kg, "not intended for food contact", a California Prop 65 methanol notice, and PFAS non-detect for 40 analytes. It has no pet, plant, soil or biodegradability data, and it does **not** cover any additive: strontium aluminate, plant nutrients, zinc oxide or carbon nanotubes, or cinnamon oil.

**Per filament on hand:**

- **Glowing Plant Vitamin** (the planned insert material): no product safety notes beyond "follow local rules for products placed in soil or water" (Plant Vitamin page). Strontium aluminate is not covered by the SDS.
- **Photovoltaic:** when a print dissolves it releases zinc oxide nanoparticles, carbon nanotubes and graphite into the water. The manual says to wear gloves and eye protection, not to pour waste water down drains or onto the ground, to filter and dispose of solids as chemical waste, not to burn prints, and to keep filament, prints and solution away from children and pets. **Proposed: do not use Photovoltaic in any part of the planter that meets soil or watering water.**
- **Cinnamon Detergent:** external use only; avoid eyes; do not ingest; concentrated cinnamon oil. Not a planter material.

**Consequences for this project, proposed:** treat anything grown in a TimeMass insert as not for eating, by people or the dog. Keep the planter and spare inserts out of the dog's reach. Wear gloves when handling filament and wet inserts. Ask Timeplast for additive-specific safety data before any plant or water trial, and dispose of drain water from Photovoltaic tests as the manual directs.

Kevin's decision (2026-12-25): he is not concerned about the dog and the TimeMass inserts, so the project will not wait on additive safety data from Timeplast. The supplier warnings above still stand as the supplier's own guidance, and the "not for eating" point is unchanged.
