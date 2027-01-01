# game-ux-ui-skill

![Version](https://img.shields.io/badge/version-0.6.0-blue)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Core deps](https://img.shields.io/badge/core%20dependencies-0-brightgreen)

**English** · [中文](README.zh.md) · [한국어](README.ko.md) · [日本語](README.ja.md)

A skill that helps Claude Code and other SKILL.md-compatible agents design, overhaul, and check
**game** UI: HUDs, lobbies, shops, results, settings. It comes with `ui-ref`, a small command-line
tool for comparing and measuring screenshots.

Version 0.6 is rewritten around what happened when the UI of a real Unity game was overhauled, and
around a review of current public design skills and research.

![Four lobby captures: before, the chosen concept, materials swapped only, and the recomposed screen](docs/showcase/grenade/01-lobby-reskin-vs-recompose.jpg)

*Grenade Party, December 2026. In step 3 every button is new and the screen still is not the
concept. Step 4 rebuilds the layout.*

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

Then ask in your own words: "Our lobby looks cheap. Overhaul it to match the new shop screen", or
"Design the level-up screen. Here is a capture of a game that does it well."

## What it does

| You have | The skill's path |
| --- | --- |
| A new screen in a new game | **Anchor loop.** Pick one shipped game's screen, measure it, build yours, compare the two side by side, keep the best of at most three rounds. |
| A game whose UI needs a new look | **Overhaul.** Inventory, three directions on the same three views, a decision table, a parts bench in the engine, one screen to the end, then the rest. |
| A game with one finished screen | **Match it.** List what each part of that screen does, reuse the parts, and compare the two side by side. |
| A finished-looking screen | **Check it where it runs.** Live captures, stressed states, real clicks and pad focus, long languages, measured text height and contrast. |

A small fix only gets the checks it touches.

### Rules it holds

- A reskin is not a redesign. Swapping materials under the old layout does not reach a concept
  with a different layout.
- Raised means pressable. One accent per screen: the next action or the selection.
- Take away before adding a second layout for small screens.
- The style reference is the game as it looks today, not last year's concept art.
- List up to three gaps per round, each with a crop or a number. Zero is allowed.
- Say what was not checked.

## The tool

| Command | What it does | Needs |
| --- | --- | --- |
| `ui-ref anchor add` / `show` | Keeps one reference screen per screen of yours, with its source and a measuring template | Python |
| `ui-ref compare` | Side-by-side page with blur, greyscale, guides, overlay, and the previous round | Python |
| `ui-ref measure` | **New.** Text height and contrast in any screenshot, including engine captures. The worst spot is estimated from the pixels around the text. `--versus` checks whether two areas still differ without colour | Python for 8-bit, non-interlaced PNG |
| `ui-ref shot` | Screenshots an HTML build and starts a round | Browser extra |
| `ui-ref audit` | Text size, contrast, safe area, clipping, and focus on an HTML build. **New:** `--stress-text` lengthens each visible piece of text of two letters or more to the low end of average translations from English | Browser extra |

```text
$ ui-ref measure capture.png --box 390,246,106,36
Text #dedbcd on #2f6db5
Height: 18 px top to bottom
Contrast: 3.8:1 typical, 3.8:1 at the worst spot nearby
FAIL: contrast 3.8:1 is under 4.5:1
```

`measure` takes one line of text, in one colour and size, at a time. An outline, a glow, or a busy scene can mislead it, so check
the two colours it prints. `measure` and `audit` find floors that are broken. They cannot say a screen is good.

## Where the advice comes from

**One real game, still in development.** Grenade Party's UI changed direction several times between August and
December 2026 before one overhaul held. The failed attempts are listed in
[`overhaul.md`](.claude/skills/game-ux-ui-design/references/overhaul.md): rejected sprite swaps, a
specification that disagreed with its own concept art, and an asset pack finished before any screen
used it. This is one team's experience, not a study.

![The finished Training Center screen in English](docs/showcase/grenade/02-training-center.jpg)

**Platform documents.** Text, contrast, and touch numbers were re-read at the source on 2027-01-01
and are linked in
[`platform-numbers.md`](.claude/skills/game-ux-ui-design/references/platform-numbers.md).

**Research**, with its limits:

- A visual critic helps most in the first round, and keeping the best round beats keeping the last
  ([2604.05839](https://arxiv.org/abs/2604.05839)).
- Models report faults on clean screens ([2611.10234](https://arxiv.org/abs/2611.10234)), so the
  critique has no quota.
- Compact skills helped agents far more than exhaustive ones, on a small sample of the latter
  ([2602.12670](https://arxiv.org/abs/2602.12670)), so the specification pipeline is now a separate
  skill.
- We found no controlled test showing that a reference screenshot improves generated game UI. The
  anchor loop is practice, not proof.

**Other skills**, for ideas: Anthropic's `frontend-design` and `skill-creator`,
[impeccable](https://github.com/pbakaus/impeccable),
[hallmark](https://github.com/Nutlope/hallmark),
[emilkowalski/skills](https://github.com/emilkowalski/skills),
[taste-skill](https://github.com/Leonxlnx/taste-skill),
[Unity's skills](https://github.com/Unity-Technologies/skills), and
[Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios). No text was copied.

## One small blind test

Same task, one build each: rebuild an old lobby in the look of a finished screen. Claude Opus agents
built them; fresh agents judged shuffled screenshots without knowing which was which.

| Round | Result |
| --- | --- |
| First 0.6 draft, 0.5, no skill | 0.5 first with both judges, by a small margin. 0.6 tied with no skill |
| Revised 0.6, 0.5, no skill | One judge put 0.6 first, the other 0.5 |
| The same three, judged by a GPT model | 0.6 first, no skill second, 0.5 last |

The first draft no longer told the agent to compare its work with the finished screen; 0.6 now does.
All builds were close: a good finished screen to copy from did most of the work. This is too small to
prove anything, and it does not test the engine checks or a full overhaul.
The wording was edited further afterwards and not tested again.

## Specifications and handoff

Screen contracts, wireframes, clickable prototypes, and engine scaffolds moved to their own skill,
[`game-ui-spec`](.claude/skills/game-ui-spec/). The `ui-ref spec` commands are unchanged; see
[docs/spec-pipeline.md](docs/spec-pipeline.md). Use it to record a screen that exists.

## Reference images

Use gallery sites to find out which game does a screen best, then capture that screen yourself.
Game UI Database's robots.txt (checked November 2026) bars AI agents, so `ui-ref collect` refuses it.
Never ship another game's assets.

## License

MIT — see [LICENSE](LICENSE). Grenade Party images are © SillyToolValley, shown as examples, and
not covered by the MIT license.

[Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Security policy](SECURITY.md)
