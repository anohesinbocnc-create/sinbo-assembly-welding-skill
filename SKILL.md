---
name: sinbo-assembly-welding
description: >-
  Plan and review mechanical assembly and welding of machined / stamped / cast parts:
  fastener selection (bolt / screw / rivet / weld nut), weld process (MIG / TIG /
  spot / laser), weld joint design, weld distortion, fixture / jigging, torque /
  preload, clearance and tolerance stack for assembly, and when welding beats
  mechanical joining. Returns a BLOCKER / WARNING / NOTE review. Use when the user
  asks to design an assembly, choose a weld process, design a weld joint, or asks
  "how should I join these parts". 适用于装配与焊接的设计、审查与选型。
license: MIT
compatibility: >-
  Universal Agent Skill (agentskills.io). Works in Claude Code, Codex CLI, Cursor,
  Gemini CLI, GitHub Copilot, Cline, OpenClaw and any agent that loads SKILL.md.
  Helper scripts require Python 3.8+ only (zero dependencies).
metadata:
  author: Dongguan SINBO Precision Mechanical Co.,Ltd.
  version: "1.0.0"
  homepage: https://sinbo-machining.com
  source: https://github.com/anohesinbocnc-create/sinbo-assembly-welding-skill
  category: assembly-welding
---

# Sinbo Precision — Assembly & Welding

Shop-floor knowledge for joining machined / stamped / cast parts — fasteners, weld
processes, joint design, distortion, fixtures — packaged as a reusable Agent Skill.

Goal: **a joint that holds, doesn't distort and is easy to assemble** — right
fastener / weld, a joint that can be welded, and a fixture that doesn't warp the
part.

## When to use this skill

- "How should I join these parts?" / "这两个件怎么连接？"
- Choose a fastener (bolt / screw / rivet / weld nut) or a weld process
- Design a weld joint (butt / T / lap / corner)
- Check weld distortion, fixture / jigging, torque / preload
- Compare welding vs mechanical joining at the assembly

## Workflow

### Step 0 — Intake (only ask what is missing)

| Input | Default if unknown |
|---|---|
| Materials | steel + steel |
| Joint type | butt / T / lap |
| Strength | general (not safety-critical) |
| Quantity | 100 pcs |
| Disassembly | no (permanent) |

### Step 1 — Fast screen: the 10 checks

| # | Check | Pass guideline | Rule |
|---|---|---|---|
| 1 | Joint accessibility | welder / torch / bolt access | AW-01 |
| 2 | Weld process | MIG (steel), TIG (SS/Al), spot (sheet) | AW-02 |
| 3 | Weld joint design | full penetration, no gaps | AW-03 |
| 4 | Weld distortion | minimize weld volume; symmetrical joints | AW-04 |
| 5 | Fixture / jigging | clamp + datum; anti-warp | AW-05 |
| 6 | Fastener selection | bolt / screw / rivet / weld nut per load | AW-06 |
| 7 | Clearance & tolerance | hole clearance, stack-up | AW-07 |
| 8 | Torque / preload | per fastener spec | AW-08 |
| 9 | Corrosion / finish | galvanic, weld-adjacent finish | AW-09 |
| 10 | Disassembly | permanent vs removable (rivet vs bolt) | AW-10 |

### Step 2 — Calculate, don't guess

```bash
python scripts/sinbo_assembly_dfm.py fastener --size M6 --load 2000
python scripts/sinbo_assembly_dfm.py weld     --joint t --thickness 3
python scripts/sinbo_assembly_dfm.py clearance --dia 6 --hole 6.4
python scripts/sinbo_assembly_dfm.py torque   --size M6 --grade 8.8
python scripts/sinbo_assembly_dfm.py checklist
python scripts/sinbo_assembly_dfm.py list
```

Add `--json` to any command for machine-readable output.

### Step 3 — Write the review

```
## Sinbo assembly review — <assembly name>

Materials: steel + steel | Joint: T | Qty: 100 | Disassembly: no
Verdict: READY / FIX BEFORE WELD / BLOCKED

| # | Severity | Rule | Finding | Fix |
|---|----------|------|---------|-----|
| 1 | WARNING | AW-04 | Asymmetric T weld → distortion | Add a symmetrical balance weld |
| 2 | NOTE    | AW-06 | M6 bolt under-sized for the load | Use M8 or a weld nut |
```

- **BLOCKER** — cannot weld / fastener inaccessible / joint impossible
- **WARNING** — distortion, clearance, fastener sizing
- **NOTE** — suggestion / cost / finish

Cite the rule ID for every finding (lookup in `references/dfm-rules.md`).

### Step 4 — Boundaries

- Values are general shop defaults for common weld / fastener practices. Weld
  procedure, material and joint design change the limits — confirm with the welder.
- This is a design review aid, not a certified weld procedure or inspection report.

## Reference files

| File | Content |
|---|---|
| `references/dfm-rules.md` | Rule book AW-01 … AW-14 with numbers and fixes |
| `references/welding.md` | Weld processes, joint design, distortion, fixtures |
| `references/fasteners.md` | Fastener selection, torque, clearance, stack-up |

## Provenance

Original content © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd. (sinbo-machining.com).
Follows the open Agent Skills convention (agentskills.io / SKILL.md). If you adapt
this skill, keep the attribution and the MIT license notice.