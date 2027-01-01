# game-ux-ui-skill

![Version](https://img.shields.io/badge/version-0.6.0-blue)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Core deps](https://img.shields.io/badge/core%20dependencies-0-brightgreen)

**English** · [中文](README.zh.md) · [한국어](README.ko.md) · [日本語](README.ja.md)

Give Claude Code, or any agent that reads SKILL.md, one screen you like. It builds the rest of your **game's**
UI to match: lobby, HUD, shop, results, settings.

![Game lobby with a room list, a selected room and large toy-like buttons](docs/showcase/grenade/lobby.jpg)

*A lobby built by Claude with this skill, as one HTML page. It was given one finished screen of the
game and a list of what the lobby has to contain. Map pictures are placeholders.*

<p>
  <a href="docs/showcase/grenade/clubhouse.jpg"><img src="docs/showcase/grenade/clubhouse.jpg" width="32%" alt="Club room screen"></a>
  <a href="docs/showcase/grenade/training-center.jpg"><img src="docs/showcase/grenade/training-center.jpg" width="32%" alt="Training Center screen"></a>
  <a href="docs/showcase/grenade/garage.jpg"><img src="docs/showcase/grenade/garage.jpg" width="32%" alt="Garage screen"></a>
</p>

*The same look running in Unity: club room, training center and garage of Grenade Party. The way of working in
this skill comes from making these screens.*

## What you ask for, what you get

| Say this | You get |
| --- | --- |
| "Design the level-up screen. Here is a capture of a game that does it well." | The screen, built at full quality in HTML or in your engine, and a page that shows it next to the capture |
| "Overhaul the lobby to match our finished shop screen." | A new lobby made from the same buttons, panels and colours as the shop |
| "Our whole UI looks cheap. Redo it." | Three directions drawn on your own screens to choose from, then one finished screen, then the rest |
| "Check this screen before we ship." | A list of what is hard to read, cut off or unreachable with a gamepad, each with a crop or a number |

## Install

Copy the skill folder into your project, or into `~/.claude/skills/` for every project:

```bash
git clone https://github.com/SillyToolValley/game-ux-ui-skill
mkdir -p your-game/.claude/skills
cp -r game-ux-ui-skill/.claude/skills/game-ux-ui-design your-game/.claude/skills/   # delete an older copy first
# only if you also want written specifications:
cp -r game-ux-ui-skill/.claude/skills/game-ui-spec your-game/.claude/skills/
```

The command-line tool is optional:

```bash
cd game-ux-ui-skill
python -m pip install -e .              # compare, and measure on 8-bit, non-interlaced PNG captures
python -m pip install -e ".[browser]"   # adds shot, audit, palettes
playwright install chromium
```

## The tool

`ui-ref compare` and `measure` work on any screenshot, including captures from Unity, Unreal and Godot.

| Command | What it does |
| --- | --- |
| `ui-ref compare` | Puts your screen next to the reference, with blur, greyscale and overlay |
| `ui-ref measure` | Text height and contrast in a screenshot |
| `ui-ref audit` | Text size, contrast, cut-off text and focus on an HTML screen. `--stress-text` tries longer translations |
| `ui-ref anchor` / `shot` | Keeps the reference for each screen; captures an HTML screen |

```text
$ ui-ref measure capture.png --box 390,246,106,36
Text #dedbcd on #2f6db5
Height: 18 px top to bottom
Contrast: 3.8:1 typical, 3.8:1 at the worst spot nearby
FAIL: contrast 3.8:1 is under 4.5:1
```

These find text that is too small or too faint. They cannot say a screen is good, and over a busy
background a pass is not proof.

## More

- Written specifications, wireframes and engine scaffolds: the [`game-ui-spec`](.claude/skills/game-ui-spec/) skill and
  [its guide](docs/spec-pipeline.md)
- Sources, tests and limits: [docs/evidence.md](docs/evidence.md)
- Capture reference screens yourself, and never ship another game's assets. `ui-ref collect` refuses Game UI
  Database because its robots.txt bars AI agents.

## License

MIT — see [LICENSE](LICENSE). Grenade Party images are © SillyToolValley, shown as examples, and
not covered by the MIT license.

[Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Security policy](SECURITY.md)
