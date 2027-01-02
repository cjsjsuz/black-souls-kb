"""Shared helpers for BLACK SOULS text extraction.

Both games use RPG Maker VX Ace event command codes:
  101 Show Text header (speaker / face)
  401 Show Text line
  102 Show Choices
  402 When [choice]
  405 Scroll Text
  108 / 408 Comment
  117 Call Common Event

The extractors normalise both data sources to:
  {"code": int, "indent": int, "params": [...]}
and render them to Markdown with render_commands().
"""
from __future__ import annotations

import re

TRIGGERS = {
    0: "确定键",
    1: "玩家接触",
    2: "事件接触",
    3: "自动执行",
    4: "并行处理",
}

# Only strip presentation control codes that make the raw text unreadable.
# Meaningful substitutions such as \n[1] (actor name), \v[1] (variable),
# \N[1] etc. are intentionally kept.
_COLOR_RE = re.compile(r"\\[cC]\[\d+\]")
_ESCAPE_RE = re.compile(r"\\([.\\|!>^$])")
_BRACE_RE = re.compile(r"\\[{}]")


def clean_text(s):
    if not isinstance(s, str):
        s = str(s)
    s = _COLOR_RE.sub("", s)
    s = _ESCAPE_RE.sub(r"\1", s)
    s = _BRACE_RE.sub("", s)
    return s


def sanitize_filename(name, fallback="untitled"):
    name = (name or "").strip()
    name = name.replace("/", "／").replace("\\", "＼")
    name = name.replace(":", "：").replace("*", "＊").replace("?", "？")
    name = name.replace('"', "＂").replace("<", "＜").replace(">", "＞")
    name = name.replace("|", "｜").replace("\n", " ").replace("\r", " ")
    name = name.replace(" ", " ").strip(" .")
    return name or fallback


def norm_bs1(cmds):
    out = []
    for c in cmds or []:
        out.append(
            {
                "code": c.get("c", 0),
                "indent": c.get("i", 0),
                "params": c.get("p", []) or [],
            }
        )
    return out


def norm_bs2(cmds):
    out = []
    for c in cmds or []:
        a = getattr(c, "attributes", None) or {}
        out.append(
            {
                "code": a.get("@code", 0),
                "indent": a.get("@indent", 0),
                "params": a.get("@parameters", []) or [],
            }
        )
    return out


def render_commands(cmds):
    """Return Markdown lines for one event page / common event."""
    lines = []

    def flush(speaker, buf):
        if not buf:
            return
        if speaker:
            lines.append(f"**{clean_text(speaker)}**")
        lines.append("> " + "  \n> ".join(clean_text(x) for x in buf))
        lines.append("")

    speaker = None
    buf = []
    last_choices = []
    choice_lists = {}
    pending_speaker = None
    for c in cmds:
        code = c["code"]
        p = c["params"]
        if code == 101:
            flush(speaker, buf)
            buf = []
            speaker = p[0] if p else ""
            if not speaker and pending_speaker:
                speaker = pending_speaker
            pending_speaker = None
            if not speaker:
                speaker = None
        elif code == 401:
            buf.append(p[0] if p else "")
        elif code == 102:
            flush(speaker, buf)
            buf = []
            speaker = None
            choices = list(p[0]) if p and isinstance(p[0], list) else []
            last_choices = [str(x) for x in choices]
            choice_lists[c["indent"]] = last_choices
            lines.append("- 选项：" + " ／ ".join(clean_text(x) for x in choices))
            lines.append("")
        elif code == 402:
            flush(speaker, buf)
            buf = []
            speaker = None
            raw_index = p[0] if p else ""
            # BS1's YAML export stores [index, choice_text]; BS2 only stores
            # [index]. Prefer the embedded label when it exists.
            label = p[1] if len(p) > 1 and isinstance(p[1], str) and p[1] else raw_index
            if label == raw_index:
                candidates = choice_lists.get(c["indent"], last_choices)
                try:
                    idx = int(raw_index)
                    if 0 <= idx < len(candidates):
                        label = candidates[idx]
                except (TypeError, ValueError):
                    pass
            lines.append(f"- **▶ 分支「{clean_text(label)}」**")
            lines.append("")
        elif code == 404:
            # End Choices: drop choice lists opened at this or deeper indent.
            for k in [k for k in choice_lists if k >= c["indent"]]:
                del choice_lists[k]
        elif code == 405:
            flush(speaker, buf)
            buf = []
            speaker = None
            text = clean_text(p[0] if p else "")
            lines.append("> " + text.replace("\n", "  \n> "))
            lines.append("")
        elif code in (108, 408):
            flush(speaker, buf)
            buf = []
            speaker = None
            comment = clean_text(p[0] if p else "")
            # Original BS1 uses a custom name-window plugin: a comment like
            # "NW名前指定 兎騎士ルミラージ" sets the speaker for the next 101.
            if comment.startswith("NW名前指定"):
                name = comment[len("NW名前指定") :].strip()
                if name:
                    pending_speaker = name
            else:
                lines.append(f"*（注释）{comment}*")
                lines.append("")
        elif code == 117:
            flush(speaker, buf)
            buf = []
            speaker = None
            lines.append(f"*（调用公共事件 #{p[0] if p else '?'}）*")
            lines.append("")
        else:
            # Other codes do not display narrative text. If a message is
            # interrupted by one (e.g. a move route), flush it so ordering stays
            # correct.
            if buf:
                flush(speaker, buf)
                buf = []
                speaker = None
    flush(speaker, buf)
    return "\n".join(lines).rstrip() + ("\n" if lines else "")


def count_text_lines(cmds):
    return sum(1 for c in cmds if c["code"] in (401, 405))


def condition_md(cond, switch_name=None):
    """cond is a dict with switch1_valid etc. (BS1 page) or built similarly."""
    parts = []
    if cond.get("switch1_valid"):
        parts.append(f"开关 {cond.get('switch1_id')} 为 ON")
    if cond.get("switch2_valid"):
        parts.append(f"开关 {cond.get('switch2_id')} 为 OFF")
    if cond.get("variable_valid"):
        parts.append(f"变量 {cond.get('variable_id')} ≥ {cond.get('variable_value')}")
    if cond.get("self_switch_valid"):
        parts.append(f"独立开关 {cond.get('self_switch_ch')} 为 ON")
    if cond.get("item_valid"):
        parts.append(f"持有道具 {cond.get('item_id')}")
    if cond.get("actor_valid"):
        parts.append(f"队伍含角色 {cond.get('actor_id')}")
    return "、".join(parts) if parts else "无条件"


def trigger_label(v):
    return TRIGGERS.get(v, f"未知({v})")


def safe_int(v, default=0):
    try:
        return int(v)
    except Exception:
        return default
