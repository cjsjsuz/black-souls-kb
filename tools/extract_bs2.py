#!/usr/bin/env python3
"""Extract every piece of narrative text from BLACK SOULS II.

Source: unpacked Data/*.rvdata2 files (RPG Maker VX Ace / RGSS3).

Usage:
  python3 tools/extract_bs2.py --data-dir "/path/to/Data" --out docs/texts/bs2 \
      --json _work/bs2.json
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import re
import sys

from rubymarshal.reader import loads
from rubymarshal.classes import RubyString

TEXT = (str, RubyString)

sys.path.insert(0, os.path.dirname(__file__))
from common import (  # noqa: E402
    clean_text,
    condition_md,
    count_text_lines,
    norm_bs2,
    render_commands,
    safe_int,
    sanitize_filename,
    trigger_label,
)


def attrs(obj):
    return getattr(obj, "attributes", None) or {}


def load(fn):
    with open(fn, "rb") as f:
        return loads(f.read())


def page_condition(cond):
    a = attrs(cond)
    if not a and isinstance(cond, dict):
        a = cond
    out = {}
    for k, v in a.items():
        out[k.lstrip("@")] = v
    return out


def extract_maps(data_dir, out_dir, mapinfos):
    maps_dir = os.path.join(out_dir, "maps")
    os.makedirs(maps_dir, exist_ok=True)
    index = []
    raw = {}
    files = {}
    for p in glob.glob(os.path.join(data_dir, "Map*.rvdata2")):
        m = re.match(r"Map(\d+)\.rvdata2$", os.path.basename(p))
        if m:
            files[int(m.group(1))] = p
    for map_id in sorted(files):
        info_obj = mapinfos.get(map_id)
        ia = attrs(info_obj)
        name = ia.get("@name") or ""
        parent_id = safe_int(ia.get("@parent_id"))
        parent_name = attrs(mapinfos.get(parent_id)).get("@name", "") if parent_id else ""
        md = load(files[map_id])
        ma = attrs(md)
        display = ma.get("@display_name") or ""
        events = ma.get("@events") or {}
        lines = []
        lines.append(f"# {map_id:03d} · {name or display or '未命名'}")
        lines.append("")
        lines.append(f"- 地图 ID：{map_id}")
        if name:
            lines.append(f"- 地图名：{name}")
        if display:
            lines.append(f"- 显示名：{display}")
        if parent_id:
            lines.append(f"- 上级地图：{parent_id}（{parent_name or '未命名'}）")
        if ma.get("@note"):
            lines.append(f"- 地图备注：{clean_text(ma['@note'])}")
        lines.append(f"- 事件数：{len(events)}")
        lines.append("")
        lines.append(
            f"> 文本来源：`Data/Map{map_id:03d}.rvdata2` 中的事件指令（显示文本 / 选项 / 滚动文字 / 注释）。"
        )
        lines.append("")

        event_raw = {}
        total_lines = 0
        rendered_any = False
        for eid in sorted(events, key=lambda x: safe_int(x)):
            ev = events[eid]
            ea = attrs(ev)
            ev_name = ea.get("@name") or f"EV{eid:03d}"
            coords = f"({ea.get('@x', '?')}, {ea.get('@y', '?')})"
            page_blocks = []
            for pi, page in enumerate(ea.get("@pages") or [], 1):
                pa = attrs(page)
                cmds = norm_bs2(pa.get("@list"))
                text_md = render_commands(cmds)
                if not text_md.strip():
                    continue
                total_lines += count_text_lines(cmds)
                cond = condition_md(page_condition(pa.get("@condition")))
                page_blocks.append(
                    f"#### 第 {pi} 页（触发：{trigger_label(pa.get('@trigger'))}；条件：{cond}）\n\n{text_md}"
                )
            if not page_blocks:
                continue
            rendered_any = True
            lines.append(f"### 事件 {eid}：{ev_name} {coords}")
            lines.append("")
            lines.extend(page_blocks)
            lines.append("")
            event_raw[str(eid)] = {
                "name": ea.get("@name", ""),
                "x": ea.get("@x"),
                "y": ea.get("@y"),
                "pages": [
                    {
                        "trigger": attrs(p).get("@trigger"),
                        "condition": page_condition(attrs(p).get("@condition")),
                        "commands": norm_bs2(attrs(p).get("@list")),
                    }
                    for p in (ea.get("@pages") or [])
                ],
            }
        if not rendered_any:
            lines.append("（本地图没有任何显示文本的事件指令。）")
            lines.append("")
        fname = f"{map_id:03d}-{sanitize_filename(name or display or '未命名')}.md"
        with open(os.path.join(maps_dir, fname), "w", encoding="utf-8") as f:
            f.write("\n".join(lines).rstrip() + "\n")
        index.append(
            {
                "id": map_id,
                "name": name,
                "display": display,
                "parent": parent_id,
                "file": f"maps/{fname}",
                "text_lines": total_lines,
            }
        )
        raw[str(map_id)] = {
            "name": name,
            "display_name": display,
            "note": ma.get("@note") or "",
            "events": event_raw,
        }
    return index, raw


def extract_common_events(data_dir, out_dir):
    path = os.path.join(data_dir, "CommonEvents.rvdata2")
    if not os.path.exists(path):
        return {}, 0
    data = load(path)
    lines = [
        "# 公共事件文本",
        "",
        "> 来自 `Data/CommonEvents.rvdata2`。公共事件由地图事件或脚本调用，也承载大量剧情对话。",
        "",
    ]
    raw = {}
    n = 0
    for i, ce in enumerate(data):
        if ce is None:
            continue
        ca = attrs(ce)
        cmds = norm_bs2(ca.get("@list"))
        text_md = render_commands(cmds)
        raw[str(i)] = {
            "name": ca.get("@name", ""),
            "trigger": ca.get("@trigger"),
            "switch_id": ca.get("@switch_id"),
            "commands": cmds,
        }
        if not text_md.strip():
            continue
        n += 1
        lines.append(f"## 公共事件 {i}：{clean_text(ca.get('@name', ''))}")
        lines.append("")
        lines.append(
            f"- 触发方式：{trigger_label(ca.get('@trigger'))}；关联开关：{ca.get('@switch_id')}"
        )
        lines.append("")
        lines.append(text_md)
        lines.append("")
    with open(os.path.join(out_dir, "common-events.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines).rstrip() + "\n")
    return raw, n


LABELS = {
    "description": "说明",
    "nickname": "别称",
    "profile": "人物简介",
    "message1": "战斗中显示 1",
    "message2": "战斗中显示 2",
    "message3": "战斗中显示 3",
    "message4": "战斗中显示 4",
    "note": "备注",
    "name": "名称",
}


def write_db_list(path, title, items, keys, note):
    lines = [f"# {title}", "", note, ""]
    count = 0
    for i, obj in enumerate(items):
        if obj is None:
            continue
        a = attrs(obj)
        if not a:
            continue
        fields = []
        for k in keys:
            v = a.get("@" + k)
            if isinstance(v, TEXT) and str(v).strip():
                fields.append((k, clean_text(v.strip("\n"))))
        if not fields:
            continue
        count += 1
        name = a.get("@name", "") or ""
        lines.append(f"## #{i} {clean_text(name) if name else '（无名）'}")
        lines.append("")
        for k, v in fields:
            lines.append(f"**{LABELS.get(k, k)}**")
            lines.append("")
            lines.append(v)
            lines.append("")
    if not count:
        lines.append("（无文本条目）")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines).rstrip() + "\n")
    return count


def extract_troops(data_dir, out_dir):
    path = os.path.join(data_dir, "Troops.rvdata2")
    if not os.path.exists(path):
        return 0
    data = load(path)
    lines = [
        "# 敌群与战斗对话",
        "",
        "> 来自 `Data/Troops.rvdata2`。敌群页面可以在战斗中显示文本，大量 Boss 台词在这里。",
        "",
    ]
    n = 0
    for i, obj in enumerate(data):
        if obj is None:
            continue
        ta = attrs(obj)
        blocks = []
        for pi, page in enumerate(ta.get("@pages") or [], 1):
            cmds = norm_bs2(attrs(page).get("@list"))
            md = render_commands(cmds)
            if md.strip():
                blocks.append(f"### 第 {pi} 页\n\n{md}")
        if not blocks:
            continue
        n += 1
        lines.append(f"## 敌群 {i}：{clean_text(ta.get('@name', ''))}")
        lines.append("")
        lines.extend(blocks)
        lines.append("")
    with open(os.path.join(out_dir, "database", "troops.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines).rstrip() + "\n")
    return n


def extract_database(data_dir, out_dir):
    db_dir = os.path.join(out_dir, "database")
    os.makedirs(db_dir, exist_ok=True)
    summary = {}
    note = "> 来自 `Data/*.rvdata2` 数据库的文本字段，去除空白条目。"
    jobs = [
        ("actors.md", "角色", "Actors.rvdata2", ["name", "nickname", "description", "profile"]),
        ("classes.md", "职业", "Classes.rvdata2", ["name", "note"]),
        ("items.md", "道具", "Items.rvdata2", ["name", "description", "note"]),
        ("weapons.md", "武器", "Weapons.rvdata2", ["name", "description", "note"]),
        ("armors.md", "防具", "Armors.rvdata2", ["name", "description", "note"]),
        (
            "skills.md",
            "技能",
            "Skills.rvdata2",
            ["name", "description", "message1", "message2", "note"],
        ),
        ("enemies.md", "敌人", "Enemies.rvdata2", ["name", "note"]),
        (
            "states.md",
            "状态",
            "States.rvdata2",
            ["name", "message1", "message2", "message3", "message4", "note"],
        ),
        ("animations.md", "动画", "Animations.rvdata2", ["name"]),
    ]
    for fname, title, src, keys in jobs:
        path = os.path.join(data_dir, src)
        if not os.path.exists(path):
            continue
        data = load(path)
        n = write_db_list(os.path.join(db_dir, fname), title, data, keys, note)
        summary[fname] = n
        print(f"  database {fname}: {n} entries")
    summary["troops.md"] = extract_troops(data_dir, out_dir)
    print(f"  database troops.md: {summary['troops.md']} troops with text")

    sys_path = os.path.join(data_dir, "System.rvdata2")
    if os.path.exists(sys_path):
        s = attrs(load(sys_path))
        lines = ["# 系统文本（System）", "", note, ""]
        lines.append(f"- 游戏标题：{clean_text(s.get('@game_title', ''))}")
        for key, label in [
            ("@elements", "属性"),
            ("@skill_types", "技能类型"),
            ("@weapon_types", "武器类型"),
            ("@armor_types", "防具类型"),
            ("@currency_unit", "货币单位"),
        ]:
            v = s.get(key)
            if isinstance(v, list):
                vals = [x for x in v if isinstance(x, TEXT) and str(x).strip()]
                if vals:
                    lines.append(f"- {label}：{' ／ '.join(clean_text(x) for x in vals)}")
            elif isinstance(v, TEXT) and str(v).strip():
                lines.append(f"- {label}：{clean_text(v)}")
        terms = attrs(s.get("@terms"))
        for key, label in [
            ("@basic", "基础用语"),
            ("@params", "能力值"),
            ("@etypes", "装备类型"),
            ("@commands", "指令"),
        ]:
            vals = [x for x in (terms.get(key) or []) if isinstance(x, TEXT) and str(x).strip()]
            if vals:
                lines.append(f"- {label}：{' ／ '.join(clean_text(x) for x in vals)}")
        for key, label in [("@switches", "开关名"), ("@variables", "变量名")]:
            vals = s.get(key) or []
            lines.append("")
            lines.append(f"## {label}")
            lines.append("")
            for i, v in enumerate(vals):
                if isinstance(v, TEXT) and str(v).strip():
                    lines.append(f"- {i}：{clean_text(v)}")
        lines.append("")
        with open(os.path.join(db_dir, "system.md"), "w", encoding="utf-8") as f:
            f.write("\n".join(lines).rstrip() + "\n")
    return summary


def write_index(out_dir, maps, common_n, common_lines):
    lines = [
        "# BLACK SOULS II（BS2）文本总索引",
        "",
        "本目录是从 BLACK SOULS II 中提取的全部剧情文本，按地图与数据库分类。",
        "",
        f"- 地图数：{len(maps)}",
        f"- 公共事件（有文本）：{common_n}",
        f"- 显示文本行数（地图 + 公共事件）：{sum(m['text_lines'] for m in maps) + common_lines}",
        "",
        "## 地图",
        "",
        "| 地图 | 名称 | 显示名 | 上级 | 文本行 |",
        "|---|---|---|---|---|",
    ]
    for m in maps:
        lines.append(
            f"| [{m['id']:03d}]({m['file']}) | {m['name'] or '—'} | {m['display'] or '—'} | {m['parent'] or ''} | {m['text_lines']} |"
        )
    lines += ["", "## 数据库与公共事件", ""]
    for fname, label in [
        ("common-events.md", "公共事件文本"),
        ("database/actors.md", "角色"),
        ("database/classes.md", "职业"),
        ("database/items.md", "道具"),
        ("database/weapons.md", "武器"),
        ("database/armors.md", "防具"),
        ("database/skills.md", "技能"),
        ("database/enemies.md", "敌人"),
        ("database/states.md", "状态"),
        ("database/troops.md", "敌群与战斗对话"),
        ("database/animations.md", "动画"),
        ("database/system.md", "系统文本"),
    ]:
        lines.append(f"- [{label}]({fname})")
    lines.append("")
    with open(os.path.join(out_dir, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines).rstrip() + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--json", default="")
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)
    mapinfos = load(os.path.join(args.data_dir, "MapInfos.rvdata2"))
    maps, raw = extract_maps(args.data_dir, args.out, mapinfos)
    print(f"  maps: {len(maps)}")
    db_summary = extract_database(args.data_dir, args.out)
    raw_ce, common_n = extract_common_events(args.data_dir, args.out)
    common_lines = sum(
        count_text_lines(c["commands"]) for c in raw_ce.values() if c["commands"]
    )
    write_index(args.out, maps, common_n, common_lines)
    print(f"  common events incl. text: {common_n}")

    if args.json:
        os.makedirs(os.path.dirname(args.json) or ".", exist_ok=True)
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump(
                {
                    "game": "BLACK SOULS II (BS2)",
                    "maps": raw,
                    "common_events": raw_ce,
                    "mapinfos": {
                        str(k): attrs(v).get("@name", "") for k, v in mapinfos.items()
                    },
                    "database": db_summary,
                },
                f,
                ensure_ascii=False,
                indent=1,
                default=str,
            )
        print(f"  raw json: {args.json}")


if __name__ == "__main__":
    main()
