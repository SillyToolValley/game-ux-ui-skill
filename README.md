# game-ux-ui-skill

![Version](https://img.shields.io/badge/version-0.6.0-blue)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Core deps](https://img.shields.io/badge/core%20dependencies-0-brightgreen)

**English** · [中文](README.zh.md) · [한국어](README.ko.md) · [日本語](README.ja.md)

A skill for Claude Code, and any agent that reads SKILL.md, that makes **game** UI the way a UI artist does: read a good
reference, lay out a wireframe, make the UI parts, then build the screen from them.

<p>
  <a href="docs/showcase/grenade/clubhouse.jpg"><img src="docs/showcase/grenade/clubhouse.jpg" width="49%" alt="Club room screen"></a>
  <a href="docs/showcase/grenade/training-center.jpg"><img src="docs/showcase/grenade/training-center.jpg" width="49%" alt="Training Center screen"></a>
  <a href="docs/showcase/grenade/garage.jpg"><img src="docs/showcase/grenade/garage.jpg" width="49%" alt="Garage screen"></a>
  <a href="docs/showcase/grenade/lobby.jpg"><img src="docs/showcase/grenade/lobby.jpg" width="49%" alt="Game lobby with a room list, a selected room and large toy-like buttons"></a>
</p>

*Club room, training center and garage of Grenade Party, running in Unity. Bottom right: a lobby Claude built with this skill,
as one HTML page, from one finished screen and a list of what the lobby has to contain.*

## How a screen gets made

The character locker of Grenade Party, a Unity game. The skill writes down the
order this was made in. Apart from the redrawn first one, the pictures are from the real work; click to enlarge.

<table>
  <tr>
    <td width="58%"><a href="docs/showcase/grenade/step-1-reference.jpg"><img src="docs/showcase/grenade/step-1-reference.jpg" alt="1. Reference"></a></td>
    <td><b>1. Reference</b><br><br>Start from a screen that already does the job well. Measure it, and write down what to keep, what to change and what to leave out.<br><br><sub>The locker started from Fall Guys and Animal Crossing. Shown as blocks, because their screens are not ours to publish.</sub></td>
  </tr>
  <tr>
    <td width="58%"><a href="docs/showcase/grenade/step-2-wireframe.jpg"><img src="docs/showcase/grenade/step-2-wireframe.jpg" alt="2. Wireframe"></a></td>
    <td><b>2. Wireframe</b><br><br>Place every element at its real size with its real words. Order, missing things and things to drop are settled here, before any art.<br><br><sub>14 numbered elements, each with one line on what it does.</sub></td>
  </tr>
  <tr>
    <td width="58%"><a href="docs/showcase/grenade/step-3-concept.jpg"><img src="docs/showcase/grenade/step-3-concept.jpg" alt="3. Concept image"></a></td>
    <td><b>3. Concept image</b><br><br>Only while the look is still open. Pick one picture, then decide what to follow and what the image model made up.<br><br><sub>An AI-generated concept. It is never used as an asset.</sub></td>
  </tr>
  <tr>
    <td width="58%"><a href="docs/showcase/grenade/step-4-parts.jpg"><img src="docs/showcase/grenade/step-4-parts.jpg" alt="4. UI parts"></a></td>
    <td><b>4. UI parts</b><br><br>Make the buttons, tabs, panels, inputs, gauges, badges and icon keys once, in every state: normal, hover, pressed, selected, disabled.<br><br><sub>Rendered in Unity. One sheet serves every screen in the game.</sub></td>
  </tr>
  <tr>
    <td width="58%"><a href="docs/showcase/grenade/step-5-screen.jpg"><img src="docs/showcase/grenade/step-5-screen.jpg" alt="5. Screen"></a></td>
    <td><b>5. Screen</b><br><br>Fill the wireframe with those parts and live data, then check it in the running game.<br><br><sub>The finished locker. The layout is the one from step 2.</sub></td>
  </tr>
</table>

### Checked before it is called done

- The longest name, the highest number, an empty list, a full list, locked and error states
- Every button by click and by gamepad, and a way back out of every screen
- Every language the game ships, longest first
- Text height and contrast, measured on a capture of the running game
- What was *not* checked is listed too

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

## What is in the box

| Part | Use it for |
| --- | --- |
| [`game-ux-ui-design`](.claude/skills/game-ux-ui-design/) skill | Designing, overhauling and checking screens. Guides for [wireframes and parts](.claude/skills/game-ux-ui-design/references/wireframe-and-parts.md), [whole-game overhauls](.claude/skills/game-ux-ui-design/references/overhaul.md), [concept images](.claude/skills/game-ux-ui-design/references/concept-art.md), [states and motion](.claude/skills/game-ux-ui-design/references/feel-and-states.md), [languages](.claude/skills/game-ux-ui-design/references/text-and-localisation.md), [platform text sizes](.claude/skills/game-ux-ui-design/references/platform-numbers.md) and [Unity uGUI](.claude/skills/game-ux-ui-design/references/unity-ugui.md) |
| [`game-ui-spec`](.claude/skills/game-ui-spec/) skill | Written specifications, annotated redlines, clickable prototypes and engine scaffolds, once the screen exists |
| `ui-ref` command-line tool | Comparing a screen with its reference, and measuring text |

### The tool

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

- Guide to written specifications and engine scaffolds: [docs/spec-pipeline.md](docs/spec-pipeline.md)
- Sources, tests and limits: [docs/evidence.md](docs/evidence.md)
- Capture reference screens yourself, and never ship another game's assets. `ui-ref collect` refuses Game UI
  Database because its robots.txt bars AI agents.

## License

MIT — see [LICENSE](LICENSE). Grenade Party images are © SillyToolValley, shown as examples, and
not covered by the MIT license.

[Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Security policy](SECURITY.md)
