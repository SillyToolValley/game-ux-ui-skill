# game-ux-ui-skill

![Version](https://img.shields.io/badge/version-0.6.0-blue)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Core deps](https://img.shields.io/badge/core%20dependencies-0-brightgreen)

[English](README.md) · **中文** · [한국어](README.ko.md) · [日本語](README.ja.md)

一个帮助 Claude Code 及其他兼容 SKILL.md 的智能体设计、翻新和检查**游戏** UI（HUD、大厅、商店、结算、设置）的技能。
附带小型命令行工具 `ui-ref`，用于对比和测量截图。

0.6 版根据一款真实 Unity 游戏的 UI 翻新经历，以及对近期公开设计技能和研究的调查重新编写。

![四张大厅截图：翻新前、选定的概念图、只换材质、重新布局后的画面](docs/showcase/grenade/01-lobby-reskin-vs-recompose.jpg)

*Grenade Party，2026 年 12 月。第 3 步中按钮全是新的，画面却仍不是概念图。第 4 步重做了布局。*

## 安装

把技能文件夹复制到项目中；若要在所有项目中使用，则放入 `~/.claude/skills/`：

```bash
git clone https://github.com/SillyToolValley/game-ux-ui-skill
mkdir -p your-game/.claude/skills
cp -r game-ux-ui-skill/.claude/skills/game-ux-ui-design your-game/.claude/skills/   # 如有旧文件夹，请先删除
# 仅在还需要书面规格时：
cp -r game-ux-ui-skill/.claude/skills/game-ui-spec your-game/.claude/skills/
```

命令行工具是可选的：

```bash
cd game-ux-ui-skill
python -m pip install -e .              # compare，以及对 8 位非隔行 PNG 截图的 measure
python -m pip install -e ".[browser]"   # 增加 shot、audit、调色板
playwright install chromium
```

然后用平常的话提出要求即可：“我们的大厅看起来很廉价，照新的商店界面翻新一下”，或“设计升级界面，这是一张做得好的游戏截图”。

## 它做什么

| 你的情况 | 技能的路径 |
| --- | --- |
| 新游戏的新界面 | **锚点循环。** 选一款已发售游戏的一个界面，测量它，做出自己的界面，并排对比，最多三轮，保留最好的一轮。 |
| 需要换新面貌的现有游戏 | **翻新。** 盘点，在同样三个画面上做三个方向，决策表，引擎内的部件测试台，先把一个界面做完，再做其余。 |
| 已有一个完成界面的游戏 | **照它来做。** 列出该界面每个部件的用途，沿用这些部件，再并排对比两个界面。 |
| 看上去已完成的界面 | **在运行环境中检查。** 实机截图、极端状态、真实点击与手柄焦点、译文较长的语言、实测文字高度与对比度。 |

小修改只做与之相关的检查。

### 它坚持的规则

- 换皮不是重新设计。概念图的布局不同，在旧布局上换材质就无法还原概念图。
- 看起来凸起的就应该能按。每个界面只有一个强调色：下一步操作或当前选择。
- 在为小屏幕增加第二套布局之前，先做减法。
- 风格基准是游戏今天的样子，不是去年的概念图。
- 每轮最多列三个差距，每个都附截图局部或数字。可以是零个。
- 没检查的要说明没检查。

## 工具

| 命令 | 作用 | 需要 |
| --- | --- | --- |
| `ui-ref anchor add` / `show` | 为你的每个界面保存一张参考画面，附来源和测量模板 | Python |
| `ui-ref compare` | 并排对比页面，含模糊、灰度、参考线、叠加和上一轮 | Python |
| `ui-ref measure` | **新增。** 测量任意截图（包括引擎截图）中的文字高度和对比度。最差位置由文字周围的像素估算。`--versus` 检查两个区域去掉颜色后是否仍可区分 | 8 位非隔行 PNG 只需 Python |
| `ui-ref shot` | 为 HTML 版本截图并开始一轮 | browser 附加包 |
| `ui-ref audit` | 检查 HTML 版本的字号、对比度、安全区、裁切和焦点。**新增：** `--stress-text` 把每段两个字母以上的可见文字加长到从英语翻译成欧洲语言时平均长度的下限 | browser 附加包 |

```text
$ ui-ref measure capture.png --box 390,246,106,36
Text #dedbcd on #2f6db5
Height: 18 px top to bottom
Contrast: 3.8:1 typical, 3.8:1 at the worst spot nearby
FAIL: contrast 3.8:1 is under 4.5:1
```

`measure` 每次测量颜色和字号相同的一行文字。描边、光晕或杂乱的背景可能误导它，请把输出的两种颜色与画面核对。`measure` 和 `audit` 只能找出未达最低标准之处，不能说明一个界面好不好。

## 建议的来源

**一款仍在开发的真实游戏。** Grenade Party 的 UI 在 2026 年 8 月到 12 月间多次改变方向，才最终确定了现在的改版方案。失败的尝试列在
[`overhaul.md`](.claude/skills/game-ux-ui-design/references/overhaul.md) 中：被否决的贴图替换、一份与自己的概念图不符的规格，以及一套在界面用上之前就已做完的素材。这是一个团队的经验，不是研究。

![完成后的训练中心界面（英文）](docs/showcase/grenade/02-training-center.jpg)

**平台文档。** 文字、对比度和触控数值已于 2027-01-01 重新核对原文，并在
[`platform-numbers.md`](.claude/skills/game-ux-ui-design/references/platform-numbers.md) 中附上链接。

**研究**及其局限：

- 视觉评审在第一轮帮助最大，保留最好的一轮胜过保留最后一轮（[2604.05839](https://arxiv.org/abs/2604.05839)）。
- 模型会在没有问题的界面上报告缺陷（[2611.10234](https://arxiv.org/abs/2611.10234)），所以评审不设数量指标。
- 精简的技能比面面俱到的技能帮助大得多，不过后者样本很小（[2602.12670](https://arxiv.org/abs/2602.12670)），所以规格流程现在是单独的技能。
- 我们没有找到对照实验证明参考截图能改进生成的游戏 UI。锚点循环是实践做法，不是证明。

**参考过思路的其他技能：** Anthropic 的 `frontend-design` 和 `skill-creator`、
[impeccable](https://github.com/pbakaus/impeccable)、
[hallmark](https://github.com/Nutlope/hallmark)、
[emilkowalski/skills](https://github.com/emilkowalski/skills)、
[taste-skill](https://github.com/Leonxlnx/taste-skill)、
[Unity 的技能](https://github.com/Unity-Technologies/skills)、
[Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios)。没有复制任何文字。

## 一次小型盲测

任务相同，每种方式各做一份：把旧大厅改成一个已完成界面的样子。由 Claude Opus 智能体制作；由新的智能体在不知来源的情况下评审打乱顺序的截图。

| 轮次 | 结果 |
| --- | --- |
| 0.6 初稿、0.5、无技能 | 两位评审都把 0.5 排第一，差距很小。0.6 与无技能并列 |
| 修订后的 0.6、0.5、无技能 | 一位选 0.6 第一，另一位选 0.5 |
| 同样三份，由 GPT 模型评审 | 0.6 第一，无技能第二，0.5 最后 |

初稿漏掉了“与已完成界面对比”的要求，现在已补回。各份成品都很接近：有一个可以参照的完成界面，起了大部分作用。这次测试规模太小，证明不了什么，也没有测试引擎内检查或整个游戏的翻新。此后文字又有修改，未再测试。

## 规格与交接

界面契约、线框图、可点击原型和引擎脚手架已移到单独的技能
[`game-ui-spec`](.claude/skills/game-ui-spec/)。`ui-ref spec` 命令没有变化，参见
[docs/spec-pipeline.zh.md](docs/spec-pipeline.zh.md)。用它来记录已经存在的界面。

## 参考图片

用图库网站找出哪款游戏的某个界面做得最好，然后自己截图。Game UI Database 的 robots.txt（2026 年 11 月核对）禁止
AI 智能体访问，因此 `ui-ref collect` 会拒绝该站。切勿在自己的游戏中发布其他游戏的素材。

## 许可证

MIT，见 [LICENSE](LICENSE)。Grenade Party 图片 © SillyToolValley，仅作示例展示，不在 MIT 许可范围内。

[更新日志](CHANGELOG.md) · [参与贡献](CONTRIBUTING.md) · [安全政策](SECURITY.md)
