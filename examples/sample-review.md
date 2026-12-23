# Example — Sinbo assembly review

**Input prompt:** "Review this steel assembly: T-joint 3 mm plates, M6 bolts at
2000 N load, bolt hole Ø6.4 for an M6 bolt, permanent joint."

**Calculator runs**

```text
$ python3 scripts/sinbo_assembly_dfm.py fastener --size 6 --load 2000
size Ø6 · load 2000 N → bolt (M6–M8)

$ python3 scripts/sinbo_assembly_dfm.py weld --joint t --thickness 3
t joint, T3 mm → full penetration T weld

$ python3 scripts/sinbo_assembly_dfm.py clearance --dia 6 --hole 6.4
fastener Ø6, hole Ø6.4 → clearance +0.4 mm (free)

$ python3 scripts/sinbo_assembly_dfm.py torque --size M6 --grade 8.8
M6 grade 8.8 → torque ~26 N·m
```

**Output**

## Sinbo assembly review — steel frame

Materials: steel + steel | Joint: T | Qty: 100 | Disassembly: no
Verdict: **READY**

| # | Severity | Rule | Finding | Fix |
|---|----------|------|---------|-----|
| 1 | NOTE | AW-06 | M6 bolt at 2000 N is borderline | Use M8 or a weld nut if higher load |
| 2 | NOTE | AW-07 | Hole Ø6.4 for M6 → free fit (0.4 mm) | Use Ø6.2 for slip / locating |
| 3 | NOTE | AW-04 | Asymmetric T weld → distortion | Add a symmetrical balance weld |
| 4 | NOTE | AW-08 | Torque not stated | State M6 8.8 → ~26 N·m |

**Cost hints:** a full-penetration T weld is structural; if the load is higher, a
weld nut avoids bolt sizing risk.

> General shop defaults — confirm with the welder / assembler.

> AI生成
