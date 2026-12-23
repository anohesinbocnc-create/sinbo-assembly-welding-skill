# Sinbo Precision — Assembly & Welding DFM Rule Book

Rule IDs `AW-01` … `AW-14`. Shop defaults for joining machined / stamped / cast
parts. Confirm with the welder / assembler: material, joint and procedure change
the limits.

**Severity scale:** `BLOCKER` = cannot weld / fastener inaccessible / joint impossible ﾷ
`WARNING` = distortion, clearance, fastener sizing · `NOTE` = suggestion.

---

### AW-01 — Joint accessibility

- The welder / torch / bolt must reach the joint — no blind welds, no bolts behind
  a wall.
- Weld access: torch angle, nozzle clearance, fixture clearance.
- **Fix:** design the joint for access; add a weld access hole / slot.

### AW-02 — Weld process

| Process | Material | Use |
|---|---|---|
| MIG (GMAW) | steel, stainless | general, fast |
| TIG (GTAW) | stainless, aluminium, thin | precise, cosmetic |
| Spot welding | sheet metal | fast, no filler |
| Laser welding | steel, SS, Al | precise, low distortion |
| Stud welding | steel | studs to plate |

- Pick the process that matches the material, thickness and access.
- **Fix:** state the weld process on the drawing.

### AW-03 — Weld joint design

- **Butt / T / lap / corner** — full penetration where strength matters.
- No gaps (fit-up); gaps cause lack of fusion / porosity.
- Weld size / throat per the joint strength.
- **Fix:** design a fit-up joint with no gaps; full penetration where needed.

### AW-04 — Weld distortion

- Weld volume and asymmetry cause distortion — minimize weld volume, symmetrical
  joints, balanced welds.
- Large / long welds distort → pre-heat, sequence, back-step, or fixture.
- **Fix:** minimize weld volume; symmetrical joints; weld sequence.

### AW-05 — Fixture / jigging

- Clamp + datum the part for weld accuracy; anti-warp fixture.
- Weld sequence in the fixture (weld one side, flip, weld the other).
- **Fix:** design a fixture; state the weld sequence.

### AW-06 — Fastener selection

| Fastener | Use |
|---|---|
| Bolt / screw (hex, socket) | removable, high clamp load |
| Rivet (blind, pop) | permanent, one-side access |
| Weld nut / stud | permanent, high load, no back access |
| Threaded insert (PEM) | thin sheet thread |
| Pin / dowel | locating, alignment |

- Match the fastener to the load, access and disassembly need.
- **Fix:** size the fastener to the load; pick permanent vs removable.

### AW-07 — Clearance & tolerance

- Bolt hole clearance: 0.1–0.3 mm (slip fit) or 0.5–1.0 mm (free fit).
- Weld fit-up: 0 gap; machined edges for fit.
- Stack the assembly tolerance (worst case / RSS).
- **Fix:** specify hole clearance; machine fit-up edges.

### AW-08 — Torque / preload

- Bolt torque per the fastener spec (grade 8.8, 10.9); lubricated threads.
- Preload = clamp load; don't over-torque (yield) or under-torque (loosen).
- **Fix:** state torque; use a torque spec / calibrated tool.

### AW-09 — Corrosion / finish

- Galvanic: dissimilar metals (steel + aluminium) corrode at the joint.
- Weld-adjacent finish: weld before plating / anodize (weld burns coating).
- Stainless welds are corrosion-resistant; mild steel welds rust.
- **Fix:** isolate dissimilar metals; weld before finish.

### AW-10 — Disassembly

- Permanent: weld, rivet, weld nut.
- Removable: bolt / screw, insert.
- **Fix:** pick per the service / maintenance need.

### AW-11 — Weld procedure (WPS)

- A weld procedure (WPS) defines the process, filler, parameters, pre-heat, PWHT.
- Critical / safety welds need a qualified WPS.
- **Fix:** state the WPS; qualify critical welds.

### AW-12 — Post-weld heat treatment (PWHT)

- Stress relief / PWHT for thick / restrained welds (distortion, cracking).
- **Fix:** specify PWHT for thick / critical welds.

### AW-13 — Inspection

- Visual, dimensional, NDT (radiograph / ultrasonic / dye penetrant) for critical welds.
- **Fix:** state inspection level for critical welds.

### AW-14 — Cost notes

Assembly / weld cost = **fixture** + **weld / fastener** + **inspection**:

1. **Fixture** — clamp + datum.
2. **Weld / fastener** — process, filler, fastener.
3. **Inspection** — visual / NDT.
4. **PWHT** — if required.
5. **Quantity** — fixture amortised; weld time dominates.

**When welding wins:** permanent, high-strength, no back access, no disassembly.
**When mechanical wins:** removable, dissimilar metals, low volume, no weld access.

> AI生成
