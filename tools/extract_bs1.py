#!/usr/bin/env python3
"""Extract every piece of narrative text from BLACK SOULS (BS1).

Source: YAML export of the game's RPG Maker VX Ace database
(Actors.yaml, MapXXX.yaml, CommonEvents.yaml, ...), produced by the
BLACK SOULS EDEN / MTool export in the local game folder.

Usage:
  python3 tools/extract_bs1.py --yaml-dir "/path/to/YAML" --out docs/texts/bs1 \
      --json _work/bs1.json
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import re
import sys

import yaml

sys.path.insert(0, os.path.dirname(__file__))
from common import (  # noqa: E402
    clean_text,
    condition_md,
    count_text_lines,
    norm_bs1,
    render_commands,
    safe_int,
    sanitize_filename,
    trigger_label,
)


class Loader(yaml.SafeLoader):
    pass


def _ruby_object(loader, suffix, node):
    return loader.construct_mapping(node, deep=True)


Loader.add_multi_constructor("!ruby/object:", _ruby_object)


def load_yaml(path):
    with open(path, "r", encoding="utf-8") as f:
        return yaml.load(f, Loader=Loader)


def parse_map_text(text):
    """Parse only the parts of MapNNN.yaml that carry text.

    The tile Table (`data: !ruby/object:Table`) can be several MB of numbers;
    parsing the whole YAML document is needlessly slow.  `events:` is the last
    key of the map doc, so slice from there and parse only that fragment.
    """
    events = {}
    idx = text.find("\nevents:")
    if idx >= 0:
        doc = yaml.load(text[idx + 1 :], Loader=Loader) or {}
        events = doc.get("events") or {}
    display = ""
    m = re.search(r"^display_name:\s*(.*)$", text, re.M)
    if m:
        raw = m.group(1).strip()
        if raw and raw not in ("''", '""'):
            try:
                display = yaml.safe_load(raw) or ""
            except Exception:
                display = raw.strip("'\"")
    return display, events


def get_page(cond):
    """Turn BS1 YAML event page condition into common helper format."""
    cond = cond or {}
    return {
        "switch1_valid": cond.get("switch1_valid"),
        "switch1_id": cond.get("switch1_id"),
        "switch2_valid": cond.get("switch2_valid"),
        "switch2_id": cond.get("switch2_id"),
        "variable_valid": cond.get("variable_valid"),
        "variable_id": cond.get("variable_id"),
        "variable_value": cond.get("variable_value"),
        "self_switch_valid": cond.get("self_switch_valid"),
        "self_switch_ch": cond.get("self_switch_ch"),
        "item_valid": cond.get("item_valid"),
        "item_id": cond.get("item_id"),
        "actor_valid": cond.get("actor_valid"),
        "actor_id": cond.get("actor_id"),
    }


def extract_maps(yaml_dir, out_dir, mapinfos):
    maps_dir = os.path.join(out_dir, "maps")
    os.makedirs(maps_dir, exist_ok=True)
    files = {}
    for p in glob.glob(os.path.join(yaml_dir, "Map*.yaml")):
        m = re.match(r"Map(\d+)\.yaml$", os.path.basename(p))
        if not m or os.path.basename(p) == "MapInfos.yaml":
            continue
        files[int(m.group(1))] = p

    index = []
    raw = {}
    for map_id in sorted(files):
        info = mapinfos.get(map_id, {})
        name = info.get("name") or ""
        with open(files[map_id], "r", encoding="utf-8") as f:
            display, events = parse_map_text(f.read())
        parent_id = safe_int(info.get("parent_id"))
        parent_name = (mapinfos.get(parent_id) or {}).get("name", "") if parent_id else ""
        lines = []
        title = f"{map_id:03d} · {name or display or '未命名'}"
        lines.append(f"# {title}")
        lines.append("")
        lines.append(f"- 地图 ID：{map_id}")
        if name:
            lines.append(f"- 地图名：{name}")
        if display:
            lines.append(f"- 显示名：{display}")
        if parent_id:
            lines.append(f"- 上级地图：{parent_id}（{parent_name or '未命名'}）")
        # Map note is not extracted; the tile/meta part is skipped on purpose.
        lines.append(f"- 事件数：{len(events)}")
        lines.append("")
        lines.append(f"> 文本来源：`Map{map_id:03d}.yaml` 中的事件指令（显示文本 / 选项 / 滚动文字 / 注释）。")
        lines.append("")

        event_raw = []
        total_lines = 0
        rendered_any = False
        for eid in sorted(events, key=lambda x: safe_int(x)):
            ev = events[eid] or {}
            ev_name = ev.get("name") or f"EV{eid:03d}"
            coords = f"({ev.get('x', '?')}, {ev.get('y', '?')})"
            pages = ev.get("pages") or []
            page_blocks = []
            for pi, page in enumerate(pages, 1):
                cmds = norm_bs1(page.get("list"))
                md = render_commands(cmds)
                if not md.strip():
                    continue
                total_lines += count_text_lines(cmds)
                cond = condition_md(get_page(page.get("condition")))
                head = (
                    f"#### 第 {pi} 页（触发：{trigger_label(page.get('trigger'))}；条件：{cond}）"
                )
                page_blocks.append(head + "\n\n" + md)
            if not page_blocks:
                continue
            rendered_any = True
            lines.append(f"### 事件 {eid}：{ev_name} {coords}")
            lines.append("")
            lines.extend(page_blocks)
            lines.append("")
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
            "note": "",
            "events": {
                str(eid): {
                    "name": (ev or {}).get("name", ""),
                    "x": (ev or {}).get("x"),
                    "y": (ev or {}).get("y"),
                    "pages": [
                        {
                            "trigger": p.get("trigger"),
                            "condition": get_page(p.get("condition")),
                            "commands": norm_bs1(p.get("list")),
                        }
                        for p in ((ev or {}).get("pages") or [])
                    ],
                }
                for eid, ev in events.items()
            },
        }
    return index, raw


def text_fields(obj, keys):
    parts = []
    for k in keys:
        v = obj.get(k)
        if v is None:
            continue
        if isinstance(v, str):
            v = v.strip("\n")
            if v.strip():
                parts.append((k, clean_text(v)))
    return parts


def write_db_list(path, title, items, keys, note):
    lines = [f"# {title}", "", note, ""]
    count = 0
    for i, obj in enumerate(items):
        if not obj or not isinstance(obj, dict):
            continue
        fields = text_fields(obj, keys)
        if not fields:
            continue
        count += 1
        name = obj.get("name", "")
        lines.append(f"## #{i} {clean_text(name) if name else '（无名）'}")
        lines.append("")
        for k, v in fields:
            label = {
                "description": "说明",
                "nickname": "别称",
                "profile": "人物简介",
                "message1": "战斗中显示 1",
                "message2": "战斗中显示 2",
                "message3": "战斗中显示 3",
                "message4": "战斗中显示 4",
                "note": "备注",
                "name": "名称",
            }.get(k, k)
            lines.append(f"**{label}**")
            lines.append("")
            lines.append(v)
            lines.append("")
    if not count:
        lines.append("（无文本条目）")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines).rstrip() + "\n")
    return count


def extract_troops(yaml_dir, out_dir):
    path = os.path.join(yaml_dir, "Troops.yaml")
    if not os.path.exists(path):
        return 0
    data = load_yaml(path)
    lines = [
        "# 敌群与战斗对话",
        "",
        "> 来自 `Troops.yaml`。敌群页面可以在战斗中显示文本，Boss 台词通常在这里。",
        "",
    ]
    n = 0
    for i, obj in enumerate(data):
        if not isinstance(obj, dict):
            continue
        blocks = []
        for pi, page in enumerate(obj.get("pages") or [], 1):
            cmds = norm_bs1((page or {}).get("list"))
            md = render_commands(cmds)
            if md.strip():
                blocks.append(f"### 第 {pi} 页\n\n{md}")
        if not blocks:
            continue
        n += 1
        lines.append(f"## 敌群 {i}：{clean_text(obj.get('name', ''))}")
        lines.append("")
        lines.extend(blocks)
        lines.append("")
    with open(os.path.join(out_dir, "database", "troops.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines).rstrip() + "\n")
    return n


def extract_database(yaml_dir, out_dir):
    db_dir = os.path.join(out_dir, "database")
    os.makedirs(db_dir, exist_ok=True)
    summary = {}
    note = "> 来自游戏数据库（RPG Maker VX Ace）的文本字段，去除空白条目。"
    jobs = [
        ("actors.md", "角色", "Actors.yaml", ["name", "nickname", "description", "profile"]),
        ("classes.md", "职业", "Classes.yaml", ["name", "note"]),
        ("items.md", "道具", "Items.yaml", ["name", "description", "note"]),
        ("weapons.md", "武器", "Weapons.yaml", ["name", "description", "note"]),
        ("armors.md", "防具", "Armors.yaml", ["name", "description", "note"]),
        (
            "skills.md",
            "技能",
            "Skills.yaml",
            ["name", "description", "message1", "message2", "note"],
        ),
        ("enemies.md", "敌人", "Enemies.yaml", ["name", "note"]),
        (
            "states.md",
            "状态",
            "States.yaml",
            ["name", "message1", "message2", "message3", "message4", "note"],
        ),
        ("animations.md", "动画", "Animations.yaml", ["name"]),
    ]
    for fname, title, src, keys in jobs:
        path = os.path.join(yaml_dir, src)
        if not os.path.exists(path):
            continue
        data = load_yaml(path)
        if isinstance(data, dict):
            data = list(data.values())
        n = write_db_list(os.path.join(db_dir, fname), title, data, keys, note)
        summary[fname] = n
        print(f"  database {fname}: {n} entries")

    summary["troops.md"] = extract_troops(yaml_dir, out_dir)
    print(f"  database troops.md: {summary['troops.md']} troops with text")

    sys_path = os.path.join(yaml_dir, "System.yaml")
    if os.path.exists(sys_path):
        s = load_yaml(sys_path)
        lines = ["# 系统文本（System）", "", note, ""]
        lines.append(f"- 游戏标题：{clean_text(s.get('game_title', ''))}")
        for key, label in [
            ("elements", "属性"),
            ("skill_types", "技能类型"),
            ("weapon_types", "武器类型"),
            ("armor_types", "防具类型"),
        ]:
            vals = [x for x in (s.get(key) or []) if isinstance(x, str) and x.strip()]
            if vals:
                lines.append(f"- {label}：{' ／ '.join(clean_text(x) for x in vals)}")
        terms = s.get("terms") or {}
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


def extract_common_events(yaml_dir, out_dir):
    path = os.path.join(yaml_dir, "CommonEvents.yaml")
    if not os.path.exists(path):
        return 0
    data = load_yaml(path)
    lines = [
        "# 公共事件文本",
        "",
        "> 来自 `CommonEvents.yaml`。公共事件由地图事件或脚本调用，也承载大量剧情对话。",
        "",
    ]
    raw = {}
    n = 0
    for i, ce in enumerate(data):
        if not isinstance(ce, dict):
            continue
        cmds = norm_bs1(ce.get("list"))
        md = render_commands(cmds)
        raw[str(i)] = {
            "name": ce.get("name", ""),
            "trigger": ce.get("trigger"),
            "switch_id": ce.get("switch_id"),
            "commands": cmds,
        }
        if not md.strip():
            continue
        n += 1
        lines.append(f"## 公共事件 {i}：{clean_text(ce.get('name', ''))}")
        lines.append("")
        lines.append(
            f"- 触发方式：{trigger_label(ce.get('trigger'))}；关联开关：{ce.get('switch_id')}"
        )
        lines.append("")
        lines.append(md)
        lines.append("")
    with open(os.path.join(out_dir, "common-events.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines).rstrip() + "\n")
    return raw, n


def write_index(out_dir, maps, counts, common_n):
    lines = [
        "# BLACK SOULS EDEN（BS1 同人改版）文本总索引",
        "",
        "本目录是从本机 `BLACK SOULS EDEN`（同人改版）的 YAML 数据中提取的全部剧情文本，按地图与数据库分类。它不是 2017 年日文原版一代的文本。",
        "",
        f"- 地图数：{len(maps)}",
        f"- 公共事件（有文本）：{common_n}",
        f"- 显示文本行数（地图 + 公共事件）：{sum(m['text_lines'] for m in maps) + counts.get('common', 0)}",
        "",
        "## 地图",
        "",
        "| 地图 | 名称 | 显示名 | 上级 | 文本行 |",
        "|---|---|---|---|---|",
    ]
    for m in maps:
        parent = m["parent"] or ""
        lines.append(
            f"| [{m['id']:03d}]({m['file']}) | {m['name'] or '—'} | {m['display'] or '—'} | {parent} | {m['text_lines']} |"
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
        ("database/troops.md", "敌群"),
        ("database/animations.md", "动画"),
        ("database/system.md", "系统文本"),
    ]:
        lines.append(f"- [{label}]({fname})")
    lines.append("")
    with open(os.path.join(out_dir, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines).rstrip() + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--yaml-dir", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--json", default="")
    args = ap.parse_args()

    os.makedirs(args.out, exist_ok=True)
    mapinfos = load_yaml(os.path.join(args.yaml_dir, "MapInfos.yaml"))
    maps, raw = extract_maps(args.yaml_dir, args.out, mapinfos)
    print(f"  maps: {len(maps)}")
    db_summary = extract_database(args.yaml_dir, args.out)
    raw_ce, common_n = extract_common_events(args.yaml_dir, args.out)
    common_lines = sum(
        count_text_lines(c["commands"]) for c in raw_ce.values() if c["commands"]
    )
    write_index(args.out, maps, {"common": common_lines}, common_n)
    print(f"  common events incl. text: {common_n}")

    if args.json:
        os.makedirs(os.path.dirname(args.json) or ".", exist_ok=True)
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump(
                {
                    "game": "BLACK SOULS (BS1)",
                    "maps": raw,
                    "common_events": raw_ce,
                    "mapinfos": {
                        str(k): (v or {}).get("name", "") for k, v in mapinfos.items()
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
