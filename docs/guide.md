# 提取方法、字段说明与数据来源

## 1. 数据来源

### BS1：原版《BLACK SOULS》的公开英文翻译数据

来源：[IsraelSGarcia/black-souls-database](https://github.com/IsraelSGarcia/black-souls-database) 的 `original-data/bs1/mv-converted/`。这是原版《BLACK SOULS》的 RPG Maker 数据（RPG Maker VX Ace 数据转换为 MV 风格的 JSON），包含：

- `Map001.json` – `Map150.json`：150 张地图与事件
- `MapInfos.json`：地图名与父子关系
- `CommonEvents.json`：公共事件
- `Actors.json` / `Classes.json` / `Items.json` / `Weapons.json` / `Armors.json` / `Skills.json` / `Enemies.json` / `States.json` / `Troops.json` / `Animations.json` / `System.json`

该数据集是**英文翻译版**：事件对话与多数道具/技能说明为英文，部分地图名（`MapInfos`）、武器名、系统词条保留日文原文。它对应的是原版 BS1 的内容，不是手机里的 `BLACK SOULS EDEN` 同人改版；本库**不使用** EDEN 文本。本库没有取得原版中文版的全文数据。

### BS2：`BLACK SOULS II Full Ver.`

原始文件为 `Game.rgss3a`（700 MB）。解包后得到 `Data/` 下 425 个文件，其中地图 410 张、数据库与脚本若干。数据自带中文翻译；地图名、开关名、变量名多为日文原文。

两个来源都不是官方脚本，而是游戏运行时使用的数据；BS1 是英文翻译数据，BS2 是自带中文翻译的数据。

## 2. 事件指令与渲染规则

RPG Maker VX Ace 的事件由指令列表组成。提取器只关心显示类指令：

| 指令码 | 含义 | 渲染方式 |
|---|---|---|
| 101 | 显示文本头部（说话人、脸图等） | `**说话人**`；名字为空时视为旁白 |
| 401 | 显示文本正文 | 引用块 `>`，同一说话人的连续行合并 |
| 102 | 显示选项 | `- 选项：A ／ B ／ C` |
| 402 | 选项分支 | `- **▶ 分支「选项文本」**`（按 102 的选项表还原） |
| 405 | 滚动文字 | 引用块 |
| 108 / 408 | 注释 | `*（注释）…*` |
| 117 | 调用公共事件 | `*（调用公共事件 #N）*` |

其他指令（移动路线、战斗处理、开关变量、画面效果等）不显示叙事文本，不写入文本页，但会中断当前消息块以保持顺序。

控制码处理：

- 删除 `\c[n]` / `\C[n]`（颜色）与 `\{` / `\}`（字号）。
- 还原 `\\`、`\|`、`\!`、`\>`、`\<`、`\^`、`\$` 等转义。
- **保留** `\n[1]`（角色名）、`\N[1]`、`\v[1]`（变量）等有语义的替换码。

选项分支的还原依赖前一个 `102` 指令的选项列表；若同一页内分支索引超出列表，会退回显示数字索引（BS1 数据中极少见）。

## 3. 文件结构

```
docs/texts/bs1/
  README.md            文本索引（地图表 + 数据库链接）
  maps/010-聖森.md      每张地图一个文件
  common-events.md     公共事件
  database/
    actors.md          角色（名称、别称、说明、简介）
    classes.md         职业
    items.md           道具
    weapons.md         武器
    armors.md          防具
    skills.md          技能
    enemies.md         敌人
    states.md          状态
    troops.md          敌群与战斗台词
    animations.md      动画名
    system.md          系统文本（属性、用语、开关/变量名）
```

BS1 的地图名来自 `MapInfos`（日文），`显示名` 是地图 JSON 里的英文 `displayName`；正文是英文翻译。BS2 结构相同，但地图名是日文原文、显示名是中文，正文为中文；BS2 的敌群战斗台词最多（479 个敌群有文本），这是 Boss 台词的主要来源之一。

## 4. BS2 的 `Game.rgss3a` 解包

RGSS3A 是 RPG Maker VX Ace 的资源包格式。解包步骤（实现见 [tools/rgss3a_data.c](../tools/rgss3a_data.c)）：

1. 文件头为 `RGSSAD\0` + 版本字节 `3`，随后是 4 字节种子。
2. 元数据密钥 `key = seed * 9 + 3`（32 位无符号溢出）。
3. 循环读取 4 个 32 位字段（偏移、大小、文件密钥、文件名长度），分别与 `key` 异或；偏移为 0 时结束。
4. 文件名逐字节与 `key` 的 4 个字节循环异或。
5. 文件内容每 4 字节为一个块：第一块用文件密钥，之后每块 `key = key * 7 + 3`，与密钥的 4 个字节循环异或。

解包器只输出 `Data/*.rvdata2` 与说明文件，不导出图片和音频。

之后用 `rubymarshal` 读取 `.rvdata2`。注意该库把 Ruby 字符串解析为 `RubyString` 对象而不是 Python `str`，提取脚本做了类型兼容。

## 5. 已知限制

- **不含脚本文本**：RPG Maker 的 `Scripts.rvdata2` 中硬编码的系统提示、菜单文字大部分没有进入事件指令，因此不在本库中。BS2 的脚本数据为二进制压缩，未单独提取。
- **不含图片/音频中的文字**：CG、立绘、音频不提取。
- **未翻译的名称**：BS1 的地图名（如 `聖森`）、部分武器名与系统词条仍是日文；BS2 的地图名、开关名、变量名是日文，未做统一替换，便于与数据源核对。
- **重复文本**：同一段对话可能因多个事件页、条件分支或公共事件调用重复出现；本库按数据原样保留，没有全局去重。
- **动态文本**：`\n[1]`、`\v[...]` 等替换码保留原样，实际显示会随角色名和变量变化。
- **版本差异**：BS1 使用公开的英文翻译数据；BS2 使用本机 `Full Ver.` 中文数据。不同汉化/翻译版本的用词可能不同。

## 6. 重新生成与校验

依赖：Python 3.10+、`rubymarshal`（读取 BS2 的 `rvdata2`）。

```bash
pip install rubymarshal

# BS1（先把 IsraelSGarcia/black-souls-database 的 original-data/bs1/mv-converted/ 放到本地）
python3 tools/extract_bs1.py --data-dir "/path/to/original-data/bs1/mv-converted" \
  --out docs/texts/bs1 --json _work/bs1.json

# BS2
gcc -O2 -o /tmp/rgss3a_data tools/rgss3a_data.c
/tmp/rgss3a_data "/path/to/Game.rgss3a" /tmp/bs2_data
python3 tools/extract_bs2.py --data-dir /tmp/bs2_data/Data \
  --out docs/texts/bs2 --json _work/bs2.json
```

`_work/*.json` 是提取器的中间结果（含所有事件指令），不纳入文本目录，也不会被文档直接引用，但便于二次分析。

## 7. 参考来源

- [萌娘百科 · BLACK SOULS](https://moegirl.icu/zh-my/BLACK_SOULS)
- [萌娘百科 · BLACK SOULS II](https://moegirl.icu/zh-my/BLACK_SOULS_II)
- [Black Souls 攻略 Wiki（atwiki）](https://w.atwiki.jp/iniminimanimo/)
- [Reko Wiki · BLACKSOULS](https://rekowiki.org/wiki/BLACKSOULS)
- [IsraelSGarcia/black-souls-database](https://github.com/IsraelSGarcia/black-souls-database)：BS1 原版数据的英文翻译/转换版
- [yuegu7800/black-souls](https://github.com/yuegu7800/black-souls)：一代 Steam 中文版玩家百科
- NGA、百度贴吧等玩家讨论与攻略
