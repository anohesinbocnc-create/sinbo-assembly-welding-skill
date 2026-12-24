# Sinbo 装配与焊接 Skill（中文说明）

> Agent Skill · 机械装配与焊接设计审查
> **由 [Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com) 维护** · MIT 许可证

[English](README.md)

这是一个给 AI 助手用的 [Agent Skill](https://agentskills.io)：在连接机加/冲压/压铸件之前，
把装配与焊接的可制造性问题先查出来——紧固件选型、焊接工艺、接头设计、焊接变形、夹具、
扭矩/预紧、孔间隙与何时焊接比机械连接更划算。

技能里包含：**10 项快速筛查**、**14 条 DFM 规则**（AW-01 … AW-14）、**焊接 / 紧固件表**，
以及一个**零依赖 Python 计算器**：紧固件选型、焊接工艺、孔间隙和螺栓扭矩。

## 覆盖内容

| 方面 | 技能里有什么 |
|---|---|
| 可达性 | 焊枪/焊炬/螺栓可达；无盲焊 |
| 焊接工艺 | MIG（钢）、TIG（不锈钢/铝）、点焊（板）、激光、螺柱焊 |
| 接头设计 | 对接/T/搭接/角接；全熔透；无间隙 |
| 变形 | 减少焊量；对称接头；焊接顺序 |
| 夹具 | 夹紧+基准；防变形；焊接顺序 |
| 紧固件 | 按载荷选螺栓/螺钉/铆钉/焊接螺母/嵌件 |
| 间隙 | 滑配/定位/自由/过盈孔配合 |
| 扭矩 | 按尺寸×等级（8.8/10.9）的螺栓扭矩 |
| 腐蚀 | 电偶；焊前做表面处理 |
| 拆卸 | 永久（焊、铆）vs 可拆（螺栓） |

## 目录结构

```
sinbo-assembly-welding-skill/
├── SKILL.md
├── references/
│   ├── dfm-rules.md                  # AW-01 … AW-14 规则库
│   ├── welding.md                   # 焊接工艺、接头、变形
│   └── fasteners.md                  # 紧固件选型、扭矩、间隙
├── scripts/
│   └── sinbo_assembly_dfm.py
├── tests/
│   └── test_sinbo_assembly_dfm.py
├── examples/
├── .claude-plugin/plugin.json
├── LICENSE                           # MIT
└── CHANGELOG.md
```

## 快速上手

```bash
python3 scripts/sinbo_assembly_dfm.py fastener --size 6 --load 2000
# Ø6 · 载荷 2000 N → 螺栓（M6–M8）

python3 scripts/sinbo_assembly_dfm.py weld --joint t --thickness 3
# T 接头，3 mm 板 → 全熔透 T 焊

python3 scripts/sinbo_assembly_dfm.py torque --size M6 --grade 8.8
# M6 8.8 级 → 扭矩 ~26 N·m
```

命令：`fastener` · `weld` · `clearance` · `torque` · `checklist` · `list`。任何命令加
`--json` 得到机器可读输出；测试：`python3 -m unittest discover -s tests`。

示例提示词：

> "帮我审一下这个钢装配：T 形接头 3 mm 板，M6 螺栓 2000 N 载荷，M6 螺栓用 Ø6.4 孔，永久连接。"

AI 跑完计算器后按 AW 规则编号给出 `BLOCKER / WARNING / NOTE` 表格（示例见
`examples/sample-review.md`）。

## 关于 Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com)（Sinbo Precision）
是一家位于中国东莞的制造供应商，提供 CNC 加工、钣金、冲压、压铸、装配与表面处理等服务。
本技能把连接零件前常用的装配/焊接检查打包成了 AI 可直接调用的格式。

> **注意：** 数值是常见焊接/紧固件实践的通用经验值，焊接规程、材料和接头设计会改变结论，
> 请与焊接厂确认。本技能是设计审查辅助工具，不是正式焊接工艺规程。

## 许可与署名

原创内容 © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd.，**MIT** 许可。
遵循开放的 [Agent Skills](https://agentskills.io) 约定（`SKILL.md`）。

同系列技能：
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
[sinbo-cmm-inspection-skill](https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill) ·
[sinbo-cold-heading-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cold-heading-dfm-skill) ·
[sinbo-powder-metallurgy-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-powder-metallurgy-dfm-skill) ﾷ [sinbo-sand-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sand-casting-dfm-skill) · [sinbo-engineering-plastics-skill](https://github.com/anohesinbocnc-create/sinbo-engineering-plastics-skill)

> AI生成
