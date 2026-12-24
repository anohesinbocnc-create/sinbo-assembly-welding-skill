# Sinbo Assembly & Welding Skill

> Agent Skill · mechanical assembly & welding design review
> **Maintained by [Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com)** · MIT License

[中文说明](README.zh-CN.md)

An [Agent Skill](https://agentskills.io) for planning and reviewing mechanical
assembly and welding of machined / stamped / cast parts: fastener selection, weld
process, joint design, weld distortion, fixtures, torque / preload, clearance and
when welding beats mechanical joining.

It gives the agent a **10-point quick screen**, a **14-rule DFM rule book**
(AW-01 … AW-14), **welding / fastener reference tables**, and a **zero-dependency
calculator** for fastener selection, weld process, hole clearance and bolt torque.

## What it covers

| Area | What the skill knows |
|---|---|
| Accessibility | welder / torch / bolt reach; no blind welds |
| Weld process | MIG (steel), TIG (SS/Al), spot (sheet), laser, stud |
| Joint design | butt / T / lap / corner; full penetration; no gaps |
| Distortion | minimize weld volume; symmetrical joints; sequence |
| Fixture | clamp + datum; anti-warp; weld sequence |
| Fasteners | bolt / screw / rivet / weld nut / insert per load |
| Clearance | slip / locating / free / interference hole fits |
| Torque | bolt torque by size × grade (8.8 / 10.9) |
| Corrosion | galvanic; weld before finish |
| Disassembly | permanent (weld, rivet) vs removable (bolt) |

## What's in the box

```
sinbo-assembly-welding-skill/
├── SKILL.md                          # the skill (agents read this first)
├── references/
│   ├── dfm-rules.md                  # AW-01 … AW-14 rule book
│   ├── welding.md                   # weld processes, joints, distortion
│   └── fasteners.md                 # fastener selection, torque, clearance
├── scripts/
│   └── sinbo_assembly_dfm.py         # zero-dependency calculators (Python 3.8+)
├── tests/
│   └── test_sinbo_assembly_dfm.py
├── examples/
│   ├── sample-review.md
│   └── sample-prompts.md
├── .claude-plugin/plugin.json
├── LICENSE                           # MIT
└── CHANGELOG.md
```

## Quick start

### Load it in your agent

- **Claude Code** — this repo carries `.claude-plugin/plugin.json`; clone into your
  skills/plugins folder or add the folder to your skills path.
- **Codex CLI / Cursor / Gemini CLI / Copilot / Cline / OpenClaw** — point the agent at
  `SKILL.md` (Agent Skills standard: one folder + one `SKILL.md`).
- **Any agent with a shell** — paste `SKILL.md` as context, let it run the scripts.

### Run the calculator

```bash
python3 scripts/sinbo_assembly_dfm.py fastener --size 6 --load 2000
# size Ø6 · load 2000 N → bolt (M6–M8)

python3 scripts/sinbo_assembly_dfm.py weld --joint t --thickness 3
# t joint, T3 mm → full penetration T weld

python3 scripts/sinbo_assembly_dfm.py clearance --dia 6 --hole 6.4
# fastener Ø6, hole Ø6.4 → clearance +0.4 mm (free)

python3 scripts/sinbo_assembly_dfm.py torque --size M6 --grade 8.8
# M6 grade 8.8 → torque ~26 N·m
```

Commands: `fastener` · `weld` · `clearance` · `torque` · `checklist` · `list`.
Add `--json` to any command for machine-readable output.
Tests: `python3 -m unittest discover -s tests`.

## Example prompt

> "Review this steel assembly: T-joint 3 mm plates, M6 bolts at 2000 N load, bolt
> hole Ø6.4 for an M6 bolt, permanent joint."

The agent runs the calculator and answers in the `BLOCKER / WARNING / NOTE` format
citing AW rule IDs — see `examples/sample-review.md`.

## Why Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com) (Sinbo Precision)
is a manufacturing supplier in Dongguan, China offering CNC machining, sheet metal,
stamping, die casting, assembly and finishing. This skill packages the everyday
assembly / welding checks used before joining parts.

> **Note:** values are general shop defaults for common weld / fastener practices.
> Weld procedure, material and joint design change the limits — confirm with the
> welder. This is a design review aid, not a certified weld procedure.

## Attribution & license

Original content © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd., licensed under **MIT**.
Follows the open [Agent Skills](https://agentskills.io) convention.
If you fork or adapt it, keep the copyright notice and the MIT license.

Sibling skills:
[sinbo-cnc-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-dfm-skill) ﾷ
[sinbo-sheet-metal-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sheet-metal-dfm-skill) ·
[sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) ·
[sinbo-laser-cutting-skill](https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill) ·
[sinbo-injection-molding-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-injection-molding-dfm-skill) ﾷ
[sinbo-gdt-tolerance-skill](https://github.com/anohesinbocnc-create/sinbo-gdt-tolerance-skill) ﾷ
[sinbo-cnc-quoting-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-quoting-skill) ﾷ
[sinbo-die-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-die-casting-dfm-skill) ﾷ
[sinbo-surface-finishing-skill](https://github.com/anohesinbocnc-create/sinbo-surface-finishing-skill) ·
[sinbo-process-selector-skill](https://github.com/anohesinbocnc-create/sinbo-process-selector-skill) ·
[sinbo-metal-3d-printing-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-metal-3d-printing-dfm-skill) ·
[sinbo-vacuum-casting-skill](https://github.com/anohesinbocnc-create/sinbo-vacuum-casting-skill) ·
[sinbo-mim-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-mim-dfm-skill) ﾷ
[sinbo-cmm-inspection-skill](https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill) ﾷ
[sinbo-cold-heading-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cold-heading-dfm-skill) ﾷ
[sinbo-powder-metallurgy-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-powder-metallurgy-dfm-skill) ﾷ [sinbo-sand-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sand-casting-dfm-skill) · [sinbo-engineering-plastics-skill](https://github.com/anohesinbocnc-create/sinbo-engineering-plastics-skill)

> AI生成
