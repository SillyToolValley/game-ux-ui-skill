---
name: game-ux-ui-design
description: >-
  Designs, builds, restyles, and critiques game UI: HUDs, menus, lobby, inventory, shop,
  results, settings, and any other game screen, in HTML or inside an engine (Unity, Godot,
  Unreal). Works from a reference to a layout wireframe, a set of UI parts, and the finished
  screen; carries an existing game's UI
  through a visual overhaul screen by screen, and verifies the result in the running game:
  states, focus, localisation, contrast. Use whenever the user asks to design, wireframe, mock up, build,
  restyle, overhaul, or review a game screen or HUD, says a game's UI looks cheap or
  inconsistent, or hands over a game screenshot as a reference. Not for non-game product UI.
  For written specs, redlines, or handoff documents use game-ui-spec.
---

# game-ux-ui-design

Game UI gets good by being looked at: next to a strong reference, in the running game, in its
worst state. This skill is three loops around that. Take the smallest one that fits.

| The user has | Do |
| --- | --- |
| No look yet, or one new screen in a new game | **A. Anchor loop** |
| A game whose UI needs a new look, not chosen yet | **B. Overhaul** — read `references/overhaul.md` first |
| A game with at least one finished screen in the look it wants, and another screen to build or redo | **Match it**: only "Matching a finished screen" in `references/overhaul.md`. Touch that one screen: no change to shared materials or other screens, no new directions, no concept art, no outside anchor. Then C |
| A screen to review | Capture it, then critique it with step 6 of A, against an anchor if there is one and the brief if not, then C |
| A small fix ("move this", "it overflows", "hard to read") | Measure or capture the fault, fix it, repeat the same check. From C take only what the change touches |
| A request for a written spec, redline set, or handoff | The `game-ui-spec` skill, after the screen exists |

## The order for a screen

Reference, wireframe, parts, screen, check. Each step settles one question, so a wrong answer is
found while it is still cheap.

| Step | Settles | Leaves behind |
| --- | --- | --- |
| Reference | What a good version of this screen does | The capture, and what to keep, change, and leave out |
| Wireframe | What is on the screen, where, and how big | Boxes at the real resolution with the real words in them |
| Concept image, only while the look is open | What it is made of | One chosen picture and its decision table |
| Parts | How every button, panel, and row looks in every state | One sheet of finished parts, made once for the whole game |
| Screen | Whether it works together | The wireframe filled with those parts and real data |
| Check | Whether it holds in the running game | Captures, numbers, and a list of what was not checked |

Show the user the wireframe and the parts sheet, as pictures, before composing a screen from them.
Go on without waiting if they asked for the finished result. When the game already has parts, reuse
them and make only what is missing. A small fix needs none of this.

## Rules that hold in every path

1. **Do what was said, in the place that already exists.** When the user names a structure,
   build that structure. Look for an existing row, panel, or part that can carry the change
   before adding a new layer, sub-tab, or style.
2. **A reskin is not a redesign.** If the target picture has a different layout, swapping
   sprites and materials under the old layout will be rejected. Say which one you are doing.
3. **Take away before you add.** For a crowded or small screen: is this needed here, must it
   always be visible, can it stack? Only then consider a second layout.
4. **Raised means pressable, and one accent means "next action" or "selected".** Titles,
   values, and info are flat or recessed. Do not label what the selection already shows.
5. **The style reference is the game as it looks today.** Not old captures, not dead concepts.
6. **The user picks the direction and confirms the first screen.** Show pictures, not
   descriptions. After that, show each finished screen and keep going; wait for a yes on every
   screen only if the user asked for that.
7. **Say what was not checked.** A capture you did not take, a language you did not run, a
   device you do not have.

## A. Anchor loop — new screens

**1. Brief.** The game's fiction in a sentence; the screen and the one thing the player does on
it; platform, input, viewing distance; engine; what is already decided. Ask once if a missing
answer changes the result, otherwise assume and say so. Then classify, because it sets how loud
the design may be: **operate** (in-play HUD: restraint, the game is the picture), **manage**
(inventory, shop, settings: density and scan speed), **experience** (title, rewards, results:
commit to the fantasy).

**2. Anchor.** One screenshot of one shipped game's screen that does the same job at the quality
you want. If the user gave none, propose two or three by game and screen, recommend one, and ask
them to capture it. One hero; at most two supports that each fill one named gap. Choosing,
reading, and capture rules: `references/anchor-workflow.md`, `references/finding-anchors.md`.

**No image to be had?** Then this whole loop runs against the brief. Skip `anchor add` and the
anatomy, and never write down pixel values from memory. In step 3 write the plan only. In step 6 take
plain captures (`ui-ref shot build.html --out round-1.png`), judge each against the brief and
`references/game-ui-tells.md` with the nine lenses, and compare it with your previous capture
instead of an anchor. If three rounds do not get there, the plan is wrong: rewrite it. Say in the
handover that there was no reference.

```bash
ui-ref anchor add captures/hades-boon.png --screen level-up --game "Hades" --capture own-capture
ui-ref anchor add captures/other.png --screen level-up --role support --borrow "how a locked card looks"
```

**3. Read and plan.** Fill in `ui_anchor/<screen>/ANATOMY.md` with measurements: region
shares, type sizes, accent share, how states differ. **Keep** proportion, hierarchy, density,
state logic. **Change** palette, type, material, icons, all content, from your game's fiction.
**Drop** what only the anchor's game needs. Write the plan in a few lines: four to six named
colours with roles, type roles, the one place the boldness goes. If the plan would fit any
similar game unchanged, revise it.

**4. Wireframe, then parts.** Draw the screen as boxes at its real resolution: every element, with
its real words and longest values, sized from the anatomy and numbered. Settle on it what is
missing, what can go, and what the eye meets first. Then make the parts the wireframe needs, each in every
state it can reach, on one sheet. Both are described in `references/wireframe-and-parts.md`.

**5. Build.** Read `references/game-ui-tells.md`, then fill the wireframe with the parts: real
names, awkward real numbers, real states, in the medium the user asked for (a single HTML file
if none was named). If the finished screen leaves the wireframe, say where and why.

**6. Compare.** Put the render beside the anchor and look at both.

```bash
ui-ref shot build/level-up.html --screen level-up            # HTML build
ui-ref compare captures/unity-levelup.png --screen level-up  # engine capture
```

- Open `compare.html` at the size and distance the game is played at, and fill in the
  `critique.md` beside it. Without the CLI, use the nine lenses in `references/anchor-workflow.md`.
- Critique by eye **first**, then run `ui-ref audit` or `measure`. Tool output read first
  narrows what you see.
- List **up to three** gaps, each tied to a crop or a number. Zero is a valid answer. Models
  asked for faults on a clean screen invent them; do not fill a quota.
- Fix them in one batch, then ask one question: is this round closer to the anchor's finish than
  the last one? If not, go back. **Ship the best round, not the latest.**
- A fresh reviewer who has not seen your reasoning may make this comparison, once per round.
- Stop after three rounds. If it is still short, the anchor or the plan is wrong: return to 2.
- Matching means finish and clarity. If it could be mistaken for another company's game, it fails.

Then run C.

## B. Overhaul — a game that already has a UI

`references/overhaul.md` has the detail and the mistakes behind it. The order:

1. **Inventory.** Capture every screen today, in play. Mark each keep, cut, or redo. Settle
   whether a feature survives before styling it.
2. **Direction.** Three material directions, each on the same three contrasting views (HUD,
   hub, parts kit). The user picks one. Take colour from several of the game's own levels.
3. **Decision table.** For each concept: element, what the game has now, follow or reject, why.
   Generated concepts invent features and redraw logos; list what was invented.
4. **Parts bench.** Build every part and state once in the engine, beside the concept kit.
5. **One screen to the end.** Wireframe it from the concept and the decision table, fill it with the parts, show concept, before, and after, get
   a yes. This screen is now the anchor for the rest.
6. **Roll out.** Swap shared materials everywhere, then recompose screen by screen, each one
   compared side by side with the finished screen. The swap alone is not the overhaul.
7. **C on every screen**, then retire the old look: archive dead concepts, and remove an asset
   only once nothing refers to it and the user agrees.

## C. Check it where it runs

`references/verify-in-engine.md` has the procedures. An HTML mock-up can pass the parts that apply to
it; call it a finished mock-up, not a finished screen. Before calling a screen in the game done:

- **Live capture.** From the running game with real data, not an edit-mode prefab or a mock.
- **States.** The stressed ones this screen can reach: zero, full, longest name, highest number,
  locked, error, most players, ties. `references/feel-and-states.md`.
- **Real input.** Click through the actual event path, walk focus with a pad, press back
  everywhere. Every screen can be left, and closing it brings back what was underneath.
- **Languages.** The ones the game ships, longest first, with the largest dynamic values.
  `references/text-and-localisation.md`.
- **Pixels.** Text height and contrast measured on full captures at native size, over the brightest and
  darkest level: `ui-ref measure capture.png --box x,y,w,h --platform handheld`. Floors:
  `references/platform-numbers.md`.

Hand over what exists of concept or anchor, before, and after in one sheet, plus the list of what
was not checked.

## Ground rules

- Anchors are for study. Record the source, never ship or redistribute another game's assets,
  and never reproduce a screen closely enough to be taken for the original.
- Respect each site's terms and robots rules. Game UI Database bars AI agents: do not fetch it
  or feed its images to a model. The user can browse it to choose what to capture.
- The user's direction outranks every default here.

## References

| File | Read when |
| --- | --- |
| `references/overhaul.md` | Changing an existing game's UI, or matching a finished screen of it |
| `references/anchor-workflow.md` | Choosing, reading, and translating an anchor |
| `references/finding-anchors.md` | The user has no reference image |
| `references/wireframe-and-parts.md` | Laying out a screen and making its buttons, panels, and icons |
| `references/concept-art.md` | Generating or reading UI concept images |
| `references/game-ui-tells.md` | Before building anything |
| `references/feel-and-states.md` | Timing, press and selected states, focus, HUD behaviour |
| `references/text-and-localisation.md` | Any screen that ships in more than one language |
| `references/platform-numbers.md` | Text size, contrast, safe area, touch floors, with sources |
| `references/verify-in-engine.md` | Capturing and testing in the running game |
| `references/unity-ugui.md` | The project uses Unity uGUI or TextMesh Pro |

The `ui-ref` CLI is optional. Without it, keep one anchor image and your notes in a folder, put
the two images side by side yourself, and measure crops in any image tool.
