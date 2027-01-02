# BLACK SOULS 知识库（BS1 & BS2）

《BLACK SOULS》系列（黑魂 / 黑色灵魂）的非官方中文资料库。把两作游戏里的全部显示文本按**地图、事件、数据库**拆成 Markdown，并整理主要人物、主线剧情、结局与解析。

> ⚠️ 全库包含 **R-18 内容与完整剧透**。

## 从这里开始

| 作品 | 总览 | 剧情 | 人物 | 结局 | 解析 | 全文 |
|---|---|---|---|---|---|---|
| BLACK SOULS（BS1） | [总览](docs/bs1/README.md) | [主线剧情](docs/bs1/story.md) | [主要人物](docs/bs1/characters.md) | [结局](docs/bs1/endings.md) | [解析](docs/bs1/analysis.md) | [文本索引](docs/texts/bs1/README.md) |
| BLACK SOULS II（BS2） | [总览](docs/bs2/README.md) | [主线剧情](docs/bs2/story.md) | [主要人物](docs/bs2/characters.md) | [结局](docs/bs2/endings.md) | [解析](docs/bs2/analysis.md) | [文本索引](docs/texts/bs2/README.md) |

跨作品内容：

- [世界观与术语](docs/shared/world.md)
- [两作对照与版本差异](docs/shared/differences.md)
- [提取方法、字段说明与数据来源](docs/guide.md)

## 收录内容

| 项目 | BS1 | BS2 |
|---|---|---|
| 地图 | 150 张 | 410 张 |
| 地图事件 | 1229 个 | 5906 个 |
| 公共事件（含文本） | 151 个 | 259 个 |
| 显示文本行（显示文本 + 滚动文字） | 11541 行 | 28269 行 |
| 数据库文本 | 角色、职业、道具、武器、防具、技能、敌人、状态、敌群战斗台词、动画、系统词条 | 同左，另有敌群战斗台词 479 组 |
| 文本文件 | 163 个 Markdown | 423 个 Markdown |

“显示文本行”按 RPG Maker 的 `401 Show Text` 与 `405 Scroll Text` 指令计数，不含选项、注释与数据库名称。实际可读字数远大于行数。

## 数据来源与版本

- **BS1**：原版《BLACK SOULS》的公开数据提取，来源 [IsraelSGarcia/black-souls-database](https://github.com/IsraelSGarcia/black-souls-database) 的 `original-data/bs1/mv-converted/`，共 150 张地图。该仓库提供的是原版游戏数据的**英文翻译版**：对话为英文，部分地图名、武器名、系统名保留日文原文。**本库不再使用手机里的 `BLACK SOULS EDEN` 同人版。** 如果你要的是原版中文文本，需要换成中文版数据后重跑 `tools/extract_bs1.py`。
- **BS2**：`BLACK SOULS II Full Ver.` 的 `Game.rgss3a` 解包数据（`Data/*.rvdata2`），共 410 张地图。数据自带中文翻译；数据库中的地图名、开关名、变量名仍是日文原文，未被翻译。
- 剧情、结局与解析部分参考了游戏内文本，以及萌娘百科、Black Souls Wiki（atwiki）、Reko Wiki、玩家攻略与讨论。具体来源见各页脚注。

## 文本是怎么整理的

1. BS1 使用公开仓库的 MV 转换 JSON（`original-data/bs1/mv-converted/` 下的 `Map*.json`、`CommonEvents.json`、数据库 JSON）。
2. BS2 先用自写的 RGSS3A 解包器解开 `Game.rgss3a`，再用 `rubymarshal` 读取 `rvdata2`。
3. 两作都按事件页（`pages`）读取指令列表，识别说话人（`101`）与文本（`401`），连同选项（`102` / `402`）、滚动文字（`405`）、注释（`108` / `408`）和公共事件调用（`117`）渲染。
4. 只清除了影响阅读的表现控制码（如 `\c[2]` 颜色、`\{` `\}` 放大），保留了 `\n[1]`（主角名）、`\v[1]`（变量）等有语义的替换码。

字段和脚本细节见 [docs/guide.md](docs/guide.md)，脚本在 [tools/](tools/)。

## 重新生成

```bash
# BS1（目录为从 IsraelSGarcia/black-souls-database 取得的 original-data/bs1/mv-converted/）
python3 tools/extract_bs1.py --data-dir "/path/to/bs1/mv-converted" --out docs/texts/bs1 --json _work/bs1.json

# BS2（Data 目录为解包后的 Data/）
python3 tools/extract_bs2.py --data-dir "/path/to/Data" --out docs/texts/bs2 --json _work/bs2.json
```

BS2 的 `Game.rgss3a` 解包器源码见 [tools/rgss3a_data.c](tools/rgss3a_data.c)。

## 来源与致谢

- 原作：寿司勇者トロ / サークル「イニミニマニモ?」
- 数据与翻译：BS1 的英文翻译数据来自 [IsraelSGarcia/black-souls-database](https://github.com/IsraelSGarcia/black-souls-database)；BS2 数据内注释为 AI 汉化
- 参考：萌娘百科《BLACK SOULS》《BLACK SOULS II》条目、[Black Souls 攻略 Wiki（atwiki）](https://w.atwiki.jp/iniminimanimo/)、[Reko Wiki](https://rekowiki.org/wiki/BLACKSOULS)、[BLACK SOULS 百科（yuegu7800）](https://github.com/yuegu7800/black-souls)、NGA 与贴吧玩家讨论

## 声明

- 游戏文本、角色与设定版权归原作者及权利方所有。本库仅作粉丝向资料整理与检索用途，**禁止商用**。
- 若权利方要求，相关文本会立即移除。
- 剧情解析部分包含推断，已尽量与原作事实区分；冲突时以游戏原文为准。
