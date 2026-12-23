#!/usr/bin/env python3
"""
sinbo_assembly_dfm.py — quick assembly & welding DFM calculators.

Sinbo Precision · https://sinbo-machining.com
MIT License · Python 3.8+, zero third-party dependencies.

Usage examples:
    python sinbo_assembly_dfm.py fastener --size M6 --load 2000
    python sinbo_assembly_dfm.py weld     --joint t --thickness 3
    python sinbo_assembly_dfm.py clearance --dia 6 --hole 6.4
    python sinbo_assembly_dfm.py torque   --size M6 --grade 8.8
    python sinbo_assembly_dfm.py checklist
    python sinbo_assembly_dfm.py list
"""
from __future__ import annotations

import argparse
import json
import sys

CHECKLIST = [
    ("AW-01", "Joint accessibility", "welder / torch / bolt access"),
    ("AW-02", "Weld process", "MIG steel, TIG SS/Al, spot sheet"),
    ("AW-03", "Weld joint design", "full penetration, no gaps"),
    ("AW-04", "Weld distortion", "minimize weld volume; symmetrical joints"),
    ("AW-05", "Fixture / jigging", "clamp + datum; anti-warp"),
    ("AW-06", "Fastener selection", "bolt / rivet / weld nut per load"),
    ("AW-07", "Clearance & tolerance", "hole clearance, stack-up"),
    ("AW-08", "Torque / preload", "per fastener spec"),
    ("AW-09", "Corrosion / finish", "galvanic; weld before finish"),
    ("AW-10", "Disassembly", "permanent vs removable"),
]

# approximate bolt torque (N·m) by size × grade
TORQUE = {
    "8.8": {"M4": 7, "M5": 14, "M6": 26, "M8": 52, "M10": 97, "M12": 170},
    "10.9": {"M4": 9, "M5": 19, "M6": 35, "M8": 70, "M10": 130, "M12": 220},
}


def _r(x, nd=2):
    return round(float(x), nd)


def fastener(size, load):
    """Suggest a fastener family by load (N, single shear)."""
    if size <= 0 or load <= 0:
        raise SystemExit("size and load must be > 0")
    dia = float(size)
    if load < 1000:
        fam = "machine screw / small bolt"
    elif load < 3000:
        fam = "bolt (M6–M8)"
    elif load < 8000:
        fam = "bolt (M8–M10) or weld nut"
    else:
        fam = "weld nut / high-strength bolt (M10–M12)"
    return {"size_mm": _r(dia), "load_N": _r(load), "suggested": fam,
            "note": "verify shear / clamp load per fastener datasheet"}


def weld(joint, thickness):
    if thickness <= 0:
        raise SystemExit("thickness must be > 0")
    j = (joint or "t").strip().lower()
    if j in ("butt", "t", "lap", "corner"):
        process = {"butt": "full penetration butt weld", "t": "full penetration T weld",
                   "lap": "lap weld (sheet)", "corner": "corner weld"}[j]
    else:
        raise SystemExit("joint must be butt / t / lap / corner")
    return {"joint": j, "thickness_mm": _r(thickness), "process": process,
            "note": "no gaps; full penetration where strength matters"}


def clearance(dia, hole):
    if dia <= 0 or hole <= 0:
        raise SystemExit("dia and hole must be > 0")
    c = hole - dia
    if c < 0:
        verdict = "interference / press"
    elif c <= 0.3:
        verdict = "slip / locating"
    elif c <= 1.0:
        verdict = "free"
    else:
        verdict = "loose"
    return {"fastener_dia_mm": _r(dia), "hole_dia_mm": _r(hole),
            "clearance_mm": _r(c, 2), "verdict": verdict}


def torque(size, grade):
    key = (grade or "8.8").strip()
    if key not in TORQUE:
        raise SystemExit("grade must be 8.8 or 10.9")
    size_l = (size or "").strip().upper()
    if size_l not in TORQUE[key]:
        raise SystemExit(f"size must be one of {', '.join(TORQUE[key])}")
    return {"size": size_l, "grade": key, "torque_N_m": TORQUE[key][size_l],
            "note": "approximate; lubricate threads; use a torque spec"}


def main(argv=None):
    p = argparse.ArgumentParser(prog="sinbo_assembly_dfm.py",
                               description="Sinbo Precision — assembly & welding DFM calculators.")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--json", action="store_true", help="print JSON")
    sub = p.add_subparsers(dest="cmd", required=True)

    def add(name, help_text):
        return sub.add_parser(name, help=help_text, parents=[common])

    s = add("fastener", "suggest a fastener family by load")
    s.add_argument("--size", type=float, required=True, help="fastener nominal size, mm")
    s.add_argument("--load", type=float, required=True, help="load, N")

    s = add("weld", "weld process by joint")
    s.add_argument("--joint", default="t", help="butt / t / lap / corner")
    s.add_argument("--thickness", type=float, required=True)

    s = add("clearance", "bolt hole clearance")
    s.add_argument("--dia", type=float, required=True, help="fastener dia, mm")
    s.add_argument("--hole", type=float, required=True, help="hole dia, mm")

    s = add("torque", "bolt torque")
    s.add_argument("--size", required=True, help="M4 / M5 / M6 / M8 / M10 / M12")
    s.add_argument("--grade", default="8.8")

    add("checklist", "print the 10-point quick screen")
    add("list", "dump all data as JSON")

    args = p.parse_args(argv)

    def emit(r, txt):
        if args.json:
            print(json.dumps(r, indent=2))
        else:
            print(txt)

    if args.cmd == "fastener":
        r = fastener(args.size, args.load)
        emit(r, f"size Ø{r['size_mm']:g} · load {r['load_N']:g} N → {r['suggested']}")
        return 0

    if args.cmd == "weld":
        r = weld(args.joint, args.thickness)
        emit(r, f"{r['joint']} joint, T{r['thickness_mm']:g} mm → {r['process']}")
        return 0

    if args.cmd == "clearance":
        r = clearance(args.dia, args.hole)
        emit(r, f"fastener Ø{r['fastener_dia_mm']:g}, hole Ø{r['hole_dia_mm']:g} → clearance {r['clearance_mm']:+g} mm ({r['verdict']})")
        return 0

    if args.cmd == "torque":
        r = torque(args.size, args.grade)
        emit(r, f"{r['size']} grade {r['grade']} → torque ~{r['torque_N_m']} N·m")
        return 0

    if args.cmd == "checklist":
        rows = [f"{i + 1:>2}. {rid:<6} {name:<26} {rule}"
                for i, (rid, name, rule) in enumerate(CHECKLIST)]
        if args.json:
            print(json.dumps([{"id": a, "check": b, "guideline": c} for a, b, c in CHECKLIST], indent=2))
        else:
            print("Sinbo assembly & welding quick screen\n" + "\n".join(rows))
        return 0

    if args.cmd == "list":
        print(json.dumps({"torque": TORQUE}, indent=2))
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())