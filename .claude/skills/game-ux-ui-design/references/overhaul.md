# Overhauling the UI of an existing game

Contents: [What went wrong](#what-went-wrong-first) · [1 Inventory](#1-inventory) ·
[2 Direction](#2-direction) · [3 Decision table](#3-decision-table) ·
[4 Parts bench](#4-parts-bench) · [5 First screen](#5-one-screen-to-the-end) ·
[6 Roll-out](#6-roll-out) ·
[Matching a finished screen](#matching-a-finished-screen) · [7 Clean up](#7-clean-up)

Most of this file comes from one project: a Unity party game whose UI changed direction several
times between August and December 2026 before one overhaul held. It is one team's experience, not a study.
Numbers are from that project's own captures.

## What went wrong first

| Attempt | Result |
| --- | --- |
| Port the old layout to a new UI framework | Stopped by the owner: "no different from before" |
| Swap in a new sprite kit, more than once | Rejected. New skin, same composition |
| Build from a written specification | One edition of the lobby specification disagreed with the concept art in all five placements it named. A later 13-screen edition validated with 0 errors. Validation compares a specification with itself, not with the picture |
| Produce a 101-asset pack before finishing a screen | It was finished before any screen used it, and the look changed again later |
| Restyle eight canvases before looking at one | Wrong judgements piled up unseen; the whole batch was thrown away |
| Restyle four screens whose features were cut the same day | Thrown away |

What held was the order below.

## 1. Inventory

- Capture every screen in play today, at shipping size. These are the "before" images and the
  only valid style reference for what the game currently is.
- For each screen decide **keep** (structure works, material changes), **redo** (structure
  changes), or **cut**. Ask the user about features that look doomed; do not style them first.
- Write down which things must not change and why: flows people have learned, a HUD element
  kept hollow so players see through it, shared parts that hundreds of nodes use.
- If the new direction overrides something the user asked for earlier, list it in a
  "superseded" table. Otherwise the old instruction comes back later as a bug report.

## 2. Direction

- Three directions that differ in **material**, not in hue. "Moulded plastic with screws",
  "stitched felt", "printed card" gives a real choice; three palettes does not.
- Show each on the same three views: the in-play HUD, a busy menu, and a parts sheet with
  buttons, tabs, inputs, and panels in several states. A direction that only works on a title
  screen fails here.
- Condition concept images on **today's game captures** and the logo. See `concept-art.md`.
- Take colour from several levels, not one. A palette sampled from a single pastel level made
  the whole UI look washed out; retaking colour from the game's bolder levels fixed it without
  moving a panel.
- One round of variations on the pick is enough. Toning down everything a reviewer mentions in
  passing removes the material character that made the direction win. When feedback is mild,
  change that one thing.

## 3. Decision table

A concept image is an argument, not a drawing to trace. Number its elements and decide each one:

| # | In the concept | In the game now | Follow? | Why |
| --- | --- | --- | --- | --- |
| 1 | Title on a raised plate | Flat text | No: flat strip | Raised is reserved for things you can press |
| 2 | Lineup across 87% of the width | 53% | Yes | This is what makes the screen read as a lineup |
| 3 | "Edit schedule" button | No such feature | No | Invented by the generator |
| 4 | Seven yellow elements | One yellow key | No: one | Yellow means the next action |

Measure what makes the concept look the way it does. "It looks like a different game" usually
comes from proportion before colour: panel width share, row aspect ratio, and shared baselines.
In one lobby the list panel was 63% of the width in the concept and 94% in the build, so rows
that should have been 10:1 became 19:1 slivers.

The same applies to a sketch from the user. It says what to show. The finish comes from how the
game already draws such things.

## 4. Parts bench

How to make each part is in `wireframe-and-parts.md`. One scene or page that shows every part in every state next to the concept's parts sheet:
primary, secondary, positive, destructive and disabled keys; hover, pressed, selected; tabs,
toggles, inputs, sliders, panels, list rows, badges, locks, tooltips.

- Fix the rules here: corner radius by size, edge weight, how far a key sinks, minimum size at
  which a decoration appears. Write them as named values, not numbers in screens.
- Choose the text colour for each face by measuring both options. On bright casual palettes dark
  text wins on nearly every colour: cream text measured 1.2:1 on yellow, 2.3:1 on green, 2.6:1
  on sky, and 2.9:1 on coral; navy measured 5.8:1 or better on all four.
- Change text and plate as a **pair**. Swapping plates alone left cream text on cream panels
  more than once.
- Measure the usable inside of every frame sprite. Insets differ per side and some frames have two
  lines: a 90 px row left 51 px for text, and a 44 px outlined button left 13 px.
- Disabled is its own face with its own ink. Multiplying the colour down gave 1.96:1; a
  dedicated grey face with dark ink fixed it.

## 5. One screen to the end

Pick a busy screen, not the title. Wireframe it from the concept and the decision table: move, resize,
and regroup. Then fill it with the parts (`wireframe-and-parts.md`). Run section C of `SKILL.md` on it. Show the user one sheet: concept, before,
after. Their yes makes this screen the anchor for every later screen, ahead of the concept.

## 6. Roll-out

1. Swap shared materials and sprites everywhere at once, keeping asset names and references.
   This is the cheap part. Do not present it as the overhaul.
2. Recompose one screen at a time, in the order players see them. Show the same sheet each time.
   Wait for a yes on each only if the user wants that.
3. Build each screen as in [Matching a finished screen](#matching-a-finished-screen).
4. Popups are part of the overhaul. Left in the old style they stop reading as popups.
5. Once a few screens are done, new screens need a wireframe and the parts, not concept art.

Make conversion scripts safe to run twice. The usual failure on the second run is sibling order:
a new plate moves in front of the text or portrait it belongs behind.

## Matching a finished screen

For one more screen in a game that already has a finished one. On its own this changes nothing but
that screen.

1. **Read the finished screen as the anchor.** List each part and the job it does there: which plate
   carries a panel title, which one names the picture, how a status, a count, the main action, and
   a selected row look. This is your own game, so palette, type, materials, icons, and parts all
   stay. `ui-ref anchor add finished.png --screen lobby --game "<yours>" --own-game` writes a
   template for this.
2. **Wireframe the new screen, then give every element the part that already has its job.** Before building a
   header, wallet chip, popup, or tab row, find the finished one and copy its values. A second
   format for the same job is a defect even when it looks good. Keep icons in one row to one
   family. Having the right colours is not the same as using the same parts.
3. **Put the two side by side** (`ui-ref compare lobby.png --screen lobby`) and fix up to three gaps,
   for at most three rounds. Keep the best round.

## 7. Clean up

Archive concept images that no longer apply, and update the document that says what the current
look is. Before removing a sprite or material, check two things: that no scene, prefab, or theme
refers to it, and that no code loads it by name or path. An editor's "unused" list misses the second
kind. In this project 196 files were archived, 16 icons kept, and others left in place because code
looked them up by name. Move first, delete only when the user agrees.
 Agents and people keep citing whatever is still in the folder: here,
work was stopped more than once because an obsolete concept image was used as the reference.
