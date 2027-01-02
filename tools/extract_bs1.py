#!/usr/bin/env python3
"""Extract every piece of narrative text from the original BLACK SOULS (BS1).

Source: `original-data/bs1/mv-converted/` from the public repository
IsraelSGarcia/black-souls-database.  That repository contains the original
RPG Maker data converted to JSON, with an English fan translation.  The
phone-installed "BLACK SOULS EDEN" fan build is NOT used.

Usage:
  python3 tools/extract_bs1.py --data-dir "/path/to/mv-converted" \
      --out docs/texts/bs1 --json _work/bs1.json
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from common import (  # noqa: E402
    clean_text,
    condition_md,
    count_text_lines,
    render_commands,
    safe_int,
    sanitize_filename,
    trigger_label,
)

TEXT_SOURCE = """> 文本来源：`original-data/bs1/mv-converted/`
> （[IsraelSGarcia/black-souls-database](https://github.com/IsraelSGarcia/black-souls-database)，
> 原版 BLACK SOULS 数据的英文翻译转换版）。"""


def attrs(obj):
    return obj if isinstance(obj, dict) else {}


def load(fn):
    with open(fn, "r", encoding="utf-8") as f:
        return json.load(f)


def norm_mv(cmds):
    out = []
    for c in cmds or []:
        if not isinstance(c, dict):
            continue
        out.append(
            {
                "code": c.get("code", 0),
                "indent": c.get("indent", 0),
                "params": c.get("parameters", []) or [],
            }
        )
    return out


def page_condition(cond):
    cond = attrs(cond)
    return {
        "switch1_valid": cond.get("switch1Valid"),
        "switch1_id": cond.get("switch1Id"),
        "switch2_valid": cond.get("switch2Valid"),
        "switch2_id": cond.get("switch2Id"),
        "variable_valid": cond.get("variableValid"),
        "variable_id": cond.get("variableId"),
        "variable_value": cond.get("variableValue"),
        "self_switch_valid": cond.get("selfSwitchValid"),
        "self_switch_ch": cond.get("selfSwitchCh"),
        "item_valid": cond.get("itemValid"),
        "item_id": cond.get("itemId"),
        "actor_valid": cond.get("actorValid"),
        "actor_id": cond.get("actorId"),
    }


def extract_maps(data_dir, out_dir, mapinfos):
    maps_dir = os.path.join(out_dir, "maps")
    os.makedirs(maps_dir, exist_ok=True)
    info_by_id = {}
    for x in mapinfos:
        if isinstance(x, dict):
            info_by_id[x.get("id")] = x
    files = {}
    for p in glob.glob(os.path.join(data_dir, "Map*.json")):
        m = re.match(r"Map(\d+)\.json$", os.path.basename(p))
        if m:
            files[int(m.group(1))] = p

    index = []
    raw = {}
    for map_id in sorted(files):
        info = info_by_id.get(map_id, {})
        name = info.get("name") or ""
        parent_id = safe_int(info.get("parentId"))
        parent_name = (info_by_id.get(parent_id) or {}).get("name", "") if parent_id else ""
        md = load(files[map_id])
        display = md.get("displayName") or ""
        events = md.get("events") or []
        lines = [f"# {map_id:03d} · {name or display or '未命名'}", ""]
        lines.append(f"- 地图 ID：{map_id}")
        if name:
            lines.append(f"- 地图名：{name}")
        if display:
            lines.append(f"- 显示名：{display}")
        if parent_id:
            lines.append(f"- 上级地图：{parent_id}（{parent_name or '未命名'}）")
        if md.get("note"):
            lines.append(f"- 地图备注：{clean_text(md['note'])}")
        lines.append(f"- 事件数：{sum(1 for e in events if e)}")
        lines.append("")
        lines.append(TEXT_SOURCE)
        lines.append("")

        event_raw = {}
        total_lines = 0
        rendered_any = False
        for e in events:
            if not e:
                continue
            eid = e.get("id")
            ev_name = e.get("name") or f"EV{eid}"
            coords = f"({e.get('x', '?')}, {e.get('y', '?')})"
            page_blocks = []
            for pi, page in enumerate(e.get("pages") or [], 1):
                cmds = norm_mv(page.get("list"))
                text_md = render_commands(cmds)
                if not text_md.strip():
                    continue
                total_lines += count_text_lines(cmds)
                cond = condition_md(page_condition(page.get("conditions")))
                page_blocks.append(
                    f"#### 第 {pi} 页（触发：{trigger_label(page.get('trigger'))}；条件：{cond}）\n\n{text_md}"
                )
            if not page_blocks:
                continue
            rendered_any = True
            lines.append(f"### 事件 {eid}：{ev_name} {coords}")
            lines.append("")
            lines.extend(page_blocks)
            lines.append("")
            event_raw[str(eid)] = {
                "name": e.get("name", ""),
                "x": e.get("x"),
                "y": e.get("y"),
                "pages": [
                    {
                        "trigger": p.get("trigger"),
                        "condition": page_condition(p.get("conditions")),
                        "commands": norm_mv(p.get("list")),
                    }
                    for p in (e.get("pages") or [])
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
            "note": md.get("note") or "",
            "events": event_raw,
        }
    return index, raw


def extract_common_events(data_dir, out_dir):
    path = os.path.join(data_dir, "CommonEvents.json")
    if not os.path.exists(path):
        return {}, 0
    data = load(path)
    lines = [
        "# 公共事件文本",
        "",
        "> 来自 `CommonEvents.json`。公共事件由地图事件或脚本调用，也承载大量剧情对话。",
        "",
    ]
    raw = {}
    n = 0
    for ce in data:
        if not ce:
            continue
        cmds = norm_mv(ce.get("list"))
        text_md = render_commands(cmds)
        raw[str(ce.get("id", len(raw)))] = {
            "name": ce.get("name", ""),
            "trigger": ce.get("trigger"),
            "switch_id": ce.get("switchId"),
            "commands": cmds,
        }
        if not text_md.strip():
            continue
        n += 1
        lines.append(f"## 公共事件 {ce.get('id')}：{clean_text(ce.get('name', ''))}")
        lines.append("")
        lines.append(
            f"- 触发方式：{trigger_label(ce.get('trigger'))}；关联开关：{ce.get('switchId')}"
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
        if not isinstance(obj, dict):
            continue
        fields = []
        for k in keys:
            v = obj.get(k)
            if isinstance(v, str) and v.strip():
                fields.append((k, clean_text(v.strip("\n"))))
        if not fields:
            continue
        count += 1
        name = obj.get("name", "") or ""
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
    path = os.path.join(data_dir, "Troops.json")
    if not os.path.exists(path):
        return 0
    data = load(path)
    lines = [
        "# 敌群与战斗对话",
        "",
        "> 来自 `Troops.json`。敌群页面可以在战斗中显示文本，Boss 台词通常在这里。",
        "",
    ]
    n = 0
    for troop in data:
        if not isinstance(troop, dict):
            continue
        blocks = []
        for pi, page in enumerate(troop.get("pages") or [], 1):
            cmds = norm_mv(page.get("list"))
            md = render_commands(cmds)
            if md.strip():
                blocks.append(f"### 第 {pi} 页\n\n{md}")
        if not blocks:
            continue
        n += 1
        lines.append(f"## 敌群 {troop.get('id')}：{clean_text(troop.get('name', ''))}")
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
    note = (
        "> 来自 `original-data/bs1/mv-converted/*.json` 的文本字段，去除空白条目。"
        "英文名称/说明与日文残留并存，按数据原样保留。"
    )
    jobs = [
        ("actors.md", "角色", "Actors.json", ["name", "nickname", "description", "profile"]),
        ("classes.md", "职业", "Classes.json", ["name", "note"]),
        ("items.md", "道具", "Items.json", ["name", "description", "note"]),
        ("weapons.md", "武器", "Weapons.json", ["name", "description", "note"]),
        ("armors.md", "防具", "Armors.json", ["name", "description", "note"]),
        (
            "skills.md",
            "技能",
            "Skills.json",
            ["name", "description", "message1", "message2", "note"],
        ),
        ("enemies.md", "敌人", "Enemies.json", ["name", "note"]),
        (
            "states.md",
            "状态",
            "States.json",
            ["name", "message1", "message2", "message3", "message4", "note"],
        ),
        ("animations.md", "动画", "Animations.json", ["name"]),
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

    sys_path = os.path.join(data_dir, "System.json")
    if os.path.exists(sys_path):
        s = attrs(load(sys_path))
        lines = ["# 系统文本（System）", "", note, ""]
        lines.append(f"- 游戏标题：{clean_text(s.get('gameTitle', ''))}")
        for key, label in [
            ("elements", "属性"),
            ("skillTypes", "技能类型"),
            ("weaponTypes", "武器类型"),
            ("armorTypes", "防具类型"),
            ("equipTypes", "装备类型"),
            ("currencyUnit", "货币单位"),
        ]:
            v = s.get(key)
            if isinstance(v, list):
                vals = [x for x in v if isinstance(x, str) and x.strip()]
                if vals:
                    lines.append(f"- {label}：{' ／ '.join(clean_text(x) for x in vals)}")
            elif isinstance(v, str) and v.strip():
                lines.append(f"- {label}：{clean_text(v)}")
        terms = attrs(s.get("terms"))
        for key, label in [
            ("basic", "基础用语"),
            ("params", "能力值"),
            ("etypes", "装备类型"),
            ("commands", "指令"),
        ]:
            vals = [x for x in (terms.get(key) or []) if isinstance(x, str) and x.strip()]
            if vals:
                lines.append(f"- {label}：{' ／ '.join(clean_text(x) for x in vals)}")
        for key, label in [("switches", "开关名"), ("variables", "变量名")]:
            vals = s.get(key) or []
            lines.append("")
            lines.append(f"## {label}")
            lines.append("")
            for i, v in enumerate(vals):
                if isinstance(v, str) and v.strip():
                    lines.append(f"- {i}：{clean_text(v)}")
        lines.append("")
        with open(os.path.join(db_dir, "system.md"), "w", encoding="utf-8") as f:
            f.write("\n".join(lines).rstrip() + "\n")
    return summary


def write_index(out_dir, maps, common_n, common_lines):
    lines = [
        "# BLACK SOULS（原版 BS1）文本总索引",
        "",
        "本目录来自公开仓库 [IsraelSGarcia/black-souls-database](https://github.com/IsraelSGarcia/black-souls-database) 的 `original-data/bs1/mv-converted/`：原版 BLACK SOULS 的 RPG Maker 数据（英文翻译版，地图/系统名混有日文原文）。**不使用手机里的 BLACK SOULS EDEN 同人版。**",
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
    mapinfos = load(os.path.join(args.data_dir, "MapInfos.json"))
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
                    "game": "BLACK SOULS (original, English translation data)",
                    "source": "https://github.com/IsraelSGarcia/black-souls-database original-data/bs1/mv-converted",
                    "maps": raw,
                    "common_events": raw_ce,
                    "mapinfos": {
                        str(x.get("id")): x.get("name", "")
                        for x in mapinfos
                        if isinstance(x, dict)
                    },
                    "database": db_summary,
                },
                f,
                ensure_ascii=False,
                indent=1,
            )
        print(f"  raw json: {args.json}")


if __name__ == "__main__":
    main()
