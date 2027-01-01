# game-ux-ui-skill

![Version](https://img.shields.io/badge/version-0.6.0-blue)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Core deps](https://img.shields.io/badge/core%20dependencies-0-brightgreen)

[English](README.md) · **中文** · [한국어](README.ko.md) · [日本語](README.ja.md)

让 Claude Code（或其他读取 SKILL.md 的智能体）像 UI 美术一样按顺序制作**游戏** UI 的技能：先读懂好的参考画面，搭线框图，制作
UI 素材，再用这些素材排布界面。

<p>
  <a href="docs/showcase/grenade/clubhouse.jpg"><img src="docs/showcase/grenade/clubhouse.jpg" width="49%" alt="活动室界面"></a>
  <a href="docs/showcase/grenade/training-center.jpg"><img src="docs/showcase/grenade/training-center.jpg" width="49%" alt="训练中心界面"></a>
  <a href="docs/showcase/grenade/garage.jpg"><img src="docs/showcase/grenade/garage.jpg" width="49%" alt="车库界面"></a>
  <a href="docs/showcase/grenade/lobby.jpg"><img src="docs/showcase/grenade/lobby.jpg" width="49%" alt="带房间列表、选中房间和玩具风大按钮的游戏大厅"></a>
</p>

*在 Unity 中运行的 Grenade Party 活动室、训练中心和车库。右下角的大厅是 Claude 用本技能做的一个 HTML 页面，依据是一张完成界面和所需功能清单。*

## 一个界面是怎样做出来的

以 Unity 游戏 Grenade Party 的储物柜界面为例。本技能整理的正是这个界面的制作顺序。除重新绘制的第 1 张外，图片全部来自
实际制作过程，点击可放大。

<table>
  <tr>
    <td width="58%"><a href="docs/showcase/grenade/step-1-reference.jpg"><img src="docs/showcase/grenade/step-1-reference.jpg" alt="1. 参考画面"></a></td>
    <td><b>1. 参考画面</b><br><br>从一个已经把这件事做好的游戏界面开始。测量尺寸和布局，写下要保留、要改变、要舍弃的内容。<br><br><sub>储物柜参考了 Fall Guys 和《集合啦！动物森友会》。他人的游戏画面不便刊登，这里只用色块重画了布局。</sub></td>
  </tr>
  <tr>
    <td width="58%"><a href="docs/showcase/grenade/step-2-wireframe.jpg"><img src="docs/showcase/grenade/step-2-wireframe.jpg" alt="2. 线框图"></a></td>
    <td><b>2. 线框图</b><br><br>按真实尺寸和真实文字放好每个元素。顺序、遗漏和可删减的内容，都在动手画图之前在这里定下来。<br><br><sub>14 个元素都有编号，并各用一行说明用途。</sub></td>
  </tr>
  <tr>
    <td width="58%"><a href="docs/showcase/grenade/step-3-concept.jpg"><img src="docs/showcase/grenade/step-3-concept.jpg" alt="3. 概念图"></a></td>
    <td><b>3. 概念图</b><br><br>只在外观尚未确定时才做。选定一张，再分清哪些照做，哪些是图像模型凭空添加的。<br><br><sub>AI 生成的概念图，不会直接当素材使用。</sub></td>
  </tr>
  <tr>
    <td width="58%"><a href="docs/showcase/grenade/step-4-parts.jpg"><img src="docs/showcase/grenade/step-4-parts.jpg" alt="4. UI 素材"></a></td>
    <td><b>4. UI 素材</b><br><br>按钮、标签页、面板、输入框、进度条、徽章、图标按键只做一次，并做齐普通、悬停、按下、选中、禁用各状态。<br><br><sub>在 Unity 中渲染的实物。全部界面共用这一套。</sub></td>
  </tr>
  <tr>
    <td width="58%"><a href="docs/showcase/grenade/step-5-screen.jpg"><img src="docs/showcase/grenade/step-5-screen.jpg" alt="5. 排布界面"></a></td>
    <td><b>5. 排布界面</b><br><br>在线框图的位置放入素材和真实数据，再到运行中的游戏里检查。<br><br><sub>完成后的储物柜，布局与第 2 步一致。</sub></td>
  </tr>
</table>

### 完成之前要检查的内容

- 最长的名字、最大的数字、空列表、满列表、锁定和错误状态
- 每个按钮都用点击和手柄试过，每个界面都能退出
- 游戏支持的所有语言，从文字最长的开始
- 在运行中的游戏截图上测得的文字高度和对比度
- *没有*检查的内容也会列出来

## 这样说，就能得到

| 这样说 | 你会得到 |
| --- | --- |
| “设计升级界面，这是一张做得好的游戏截图。” | 用 HTML 或在引擎中完整做好的界面，以及与截图并排查看的对比页面 |
| “照我们做好的商店界面翻新大厅。” | 用与商店相同的按钮、面板和颜色重新搭建的大厅 |
| “整个 UI 看起来很廉价，全部重做。” | 在你自己的游戏画面上画出的三个方案。选定一个后，先做完一个界面，再推广到其余界面 |
| “上线前检查一下这个界面。” | 看不清的文字、被截断的文字、手柄到不了的按钮清单，每项都附截图局部或数字 |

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

## 包含的内容

| 组成 | 用途 |
| --- | --- |
| [`game-ux-ui-design`](.claude/skills/game-ux-ui-design/) 技能 | 设计、翻新和检查界面。附有[线框图与素材](.claude/skills/game-ux-ui-design/references/wireframe-and-parts.md)、[整个游戏的翻新](.claude/skills/game-ux-ui-design/references/overhaul.md)、[概念图](.claude/skills/game-ux-ui-design/references/concept-art.md)、[状态与动效](.claude/skills/game-ux-ui-design/references/feel-and-states.md)、[多语言](.claude/skills/game-ux-ui-design/references/text-and-localisation.md)、[各平台字号](.claude/skills/game-ux-ui-design/references/platform-numbers.md)和 [Unity uGUI](.claude/skills/game-ux-ui-design/references/unity-ugui.md) 指南（英文） |
| [`game-ui-spec`](.claude/skills/game-ui-spec/) 技能 | 界面完成后的书面规格、带编号的标注图、可点击原型和引擎脚手架 |
| `ui-ref` 命令行工具 | 把界面与参考画面对比，测量文字 |

### 附带的工具

`compare` 和 `measure` 可用于任何截图，包括 Unity、Unreal 和 Godot 的截图。

| 命令 | 作用 |
| --- | --- |
| `ui-ref compare` | 把你的界面与参考界面并排显示，支持模糊、灰度和叠加 |
| `ui-ref measure` | 测量截图中文字的高度和对比度 |
| `ui-ref audit` | 检查 HTML 界面的字号、对比度、被截断的文字和焦点。`--stress-text` 会试用翻译后变长的文字 |
| `ui-ref anchor` / `shot` | 为每个界面保存参考画面；为 HTML 界面截图 |

```text
$ ui-ref measure capture.png --box 390,246,106,36
Text #dedbcd on #2f6db5
Height: 18 px top to bottom
Contrast: 3.8:1 typical, 3.8:1 at the worst spot nearby
FAIL: contrast 3.8:1 is under 4.5:1
```

这些工具用来找出太小或太淡的文字，不能说明界面好不好。背景杂乱时，即使通过也请再用眼睛确认。

## 更多

- 书面规格与引擎脚手架说明：[docs/spec-pipeline.zh.md](docs/spec-pipeline.zh.md)
- 来源、测试结果与局限：[docs/evidence.md](docs/evidence.md)（英文）
- 参考画面请自己截图，切勿在自己的游戏中发布其他游戏的素材。Game UI Database 的 robots.txt 禁止 AI 智能体访问，因此
  `ui-ref collect` 会拒绝该站。

## 许可证

MIT，见 [LICENSE](LICENSE)。Grenade Party 图片 © SillyToolValley，仅作示例展示，不在 MIT 许可范围内。

[更新日志](CHANGELOG.md) · [参与贡献](CONTRIBUTING.md) · [安全政策](SECURITY.md)
