# game-ux-ui-skill

![Version](https://img.shields.io/badge/version-0.6.0-blue)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Core deps](https://img.shields.io/badge/core%20dependencies-0-brightgreen)

[English](README.md) · **中文** · [한국어](README.ko.md) · [日本語](README.ja.md)

把一张你喜欢的界面交给 Claude Code（或其他读取 SKILL.md 的智能体），它会照着做出你**游戏**的其余 UI：大厅、HUD、商店、结算、设置。

![带房间列表、选中房间和玩具风大按钮的游戏大厅](docs/showcase/grenade/lobby.jpg)

*Claude 用这个技能做的大厅（一个 HTML 页面）。给它的是游戏的一张完成界面和大厅必须包含的功能清单。地图图片是占位图。*

<p>
  <a href="docs/showcase/grenade/clubhouse.jpg"><img src="docs/showcase/grenade/clubhouse.jpg" width="32%" alt="活动室界面"></a>
  <a href="docs/showcase/grenade/training-center.jpg"><img src="docs/showcase/grenade/training-center.jpg" width="32%" alt="训练中心界面"></a>
  <a href="docs/showcase/grenade/garage.jpg"><img src="docs/showcase/grenade/garage.jpg" width="32%" alt="车库界面"></a>
</p>

*同样的风格在 Unity 中实际运行：Grenade Party 的活动室、训练中心和车库。这个技能整理的正是制作这些界面时的做法。*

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

## 附带的工具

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

- 书面规格、线框图和引擎脚手架：[`game-ui-spec`](.claude/skills/game-ui-spec/) 技能及其
  [说明](docs/spec-pipeline.zh.md)
- 来源、测试结果与局限：[docs/evidence.md](docs/evidence.md)（英文）
- 参考画面请自己截图，切勿在自己的游戏中发布其他游戏的素材。Game UI Database 的 robots.txt 禁止 AI 智能体访问，因此
  `ui-ref collect` 会拒绝该站。

## 许可证

MIT，见 [LICENSE](LICENSE)。Grenade Party 图片 © SillyToolValley，仅作示例展示，不在 MIT 许可范围内。

[更新日志](CHANGELOG.md) · [参与贡献](CONTRIBUTING.md) · [安全政策](SECURITY.md)
