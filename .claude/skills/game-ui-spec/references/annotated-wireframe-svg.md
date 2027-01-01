# Annotated wireframes: `.uiwire` and manual SVG

Every screen gets an annotated wireframe: the screen drawn as boxes, each UI element numbered, its
region marked by a rectangle or circle, and a leader line pulled outside the frame to a short label.
The full description of each number lives in a legend table below the image.

## Contents

- [`.uiwire` source](#uiwire-source): commands and grammar
- [Why SVG](#why-svg)
- [Manual SVG: coordinates](#manual-svg-coordinates)
- [Manual SVG: the five pieces](#manual-svg-the-five-pieces)
- [Manual SVG: routing mistakes](#manual-svg-routing-mistakes)
- [Rectangle or circle](#rectangle-or-circle)
- [Legibility](#legibility)
- [The legend table](#the-legend-table)
- [Optional ASCII layout map](#optional-ascii-layout-map)
- [Authoring loop](#authoring-loop) and [validation](#validation)

## `.uiwire` source

Prefer the `.uiwire` file created from the screen contract. SVG is generated from it:

```bash
ui-ref wireframe new <screen-id>
ui-ref wireframe lint ui_design/wireframes/<screen-id>.uiwire
ui-ref wireframe render ui_design/wireframes/<screen-id>.uiwire
```

Use `../templates/wireframe-kit.svg` only for a redline the v1 grammar cannot express. The
"Manual SVG" sections below apply to that case.

### Grammar (v1)

```text
uiwire 1
canvas 1920 1080 title="Combat HUD"
panel HUD x=32 y=32 w=520 h=160 label="Survival status"
bar A1 x=16 y=20 w=420 h=28 parent=HUD label="HP" value=0.65 bind=player.hp
button A2 x=1712 y=32 w=176 h=72 label="Pause" action=pause.open
callout A1 side=left text="Health remains readable during combat"
```

Supported nodes: `panel`, `rect`, `text`, `button`, `bar`, `image`, `icon`, `slot`, `input`,
and `toggle`. IDs begin with a letter and remain immutable. Geometry is in canvas pixels;
children use parent-relative coordinates. Unknown attributes, non-finite numbers, duplicate IDs,
parent cycles, missing callout targets, and out-of-canvas nodes are errors. v1 has no includes,
expressions, scripts, or code evaluation. The same input renders the same SVG bytes.

## Why SVG

It renders as a file in GitHub, VS Code, and browsers; it can be diffed and edited as text; and it can
draw a leader line outside the frame, which ASCII and Mermaid cannot. Always ship the SVG view, but
when a `.uiwire` exists, that is the file you edit.

> Link the `.svg` as a **file**, `![HUD](wireframes/hud.svg)`, so its internal `<style>` applies.

> Two silent failures:
> 1. **No background rect: labels vanish.** The gutter labels are light text; on a transparent canvas
>    they disappear in GitHub light mode. Keep the kit's first drawn element, a full-canvas
>    `<rect ... fill="#0b0f1a"/>`.
> 2. **Inline `<svg>` in Markdown: nothing renders.** GitHub strips it. Also avoid `<script>`, CSS
>    animation, and `<foreignObject>`.

## Manual SVG: coordinates

```
viewBox: 0 0 1760 820
┌─ left gutter ─┐┌──────────── SCREEN FRAME 16:9 ────────────┐┌── right gutter ──┐
 x: 0 .. 190      x: 200 .. 1480  (w=1280)  y: 50 .. 770       x: 1490 .. 1760
 labels           the game screen you are specifying           labels
                                                               (270px, ~12 CJK glyphs)
```

- **Frame**: `x=200 y=50 w=1280 h=720`. This is the playable 16:9 screen (1920×1080 ref).
- **Gutters**: left `0–190`, right `1490–1760`. A label goes in the gutter nearest its element.
- **Label length is a pixel budget, not a character count.** At font-size 18 a CJK glyph is ~18px,
  about twice a Latin character. Keep right-gutter text to ~12 CJK glyphs or ~22 Latin characters;
  text past `x=1760` is cut off. If it does not fit, shorten it and move detail to the legend, or
  right-anchor it (`text-anchor:end` at x=1742).
- **Stagger** labels vertically — keep label rows ≥ 44px apart so leader lines never
  collide.
- **Balance the gutters**: roughly even, at most 6 labels per side and a difference of at most 2.
  With 10 callouts, aim for 5 and 5. If one side is full, move the lowest-priority callouts across
  even if the leader is longer. Left-gutter crowding is the most common first-draft mistake.
- Leader lines must not cross.

## Manual SVG: the five pieces

Copy these from `wireframe-kit.svg`. Each callout is one `<g id="cN">` containing:

1. **Region** — `rect` (panels, bars, areas) or `circle` (single icon/button/dot):
   ```svg
   <rect x=".." y=".." width=".." height=".." rx="6" class="region"/>
   <circle cx=".." cy=".." r=".." class="regionC"/>
   ```
2. **Numbered badge** on the region (so the eye links picture→number):
   ```svg
   <g transform="translate(X,Y)"><circle r="15" class="badge"/><text class="badgeT">N</text></g>
   ```
3. **Leader line** from the region edge to the gutter. Always exactly 4 points: horizontal out of the
   region, one vertical move in the gutter channel, horizontal to the label. No extra stubs:
   ```svg
   <polyline class="lead" points="REGION_EDGE_X,Y  OUT_X,Y  OUT_X,LABEL_Y  GUTTER_X,LABEL_Y"/>
   ```
4. **Gutter label** — badge + short name + tiny meta (position · condition):
   ```svg
   <g transform="translate(GUTTER_X,LABEL_Y)">
     <circle cx="14" cy="0" r="13" class="badge"/><text x="14" y="0" class="badgeT">N</text>
     <text x="34" y="0"  class="callTb">Short name</text>
     <text x="34" y="20" class="callT">top-left · always</text>
   </g>
   ```
5. **Layout zones** (optional, drawn first) — faint boxes so the wireframe reads like a
   real screen before callouts go on top (`class="zone"`).

Numbering order: **top→bottom, then left→right** (reading order). Keep numbers sequential
with no gaps; the legend table uses the same numbers.

Use at most 8-10 callouts per frame. If a screen has more, split it into two diagrams (e.g.
`hud.svg` and `hud-boss.svg`).

Give each element an immutable code in the legend as well (`A1`, `D7`, `K4b`); see rule 1 in
`design-structure.md`. The badge number can change when the wireframe is redrawn; the code cannot.

## Manual SVG: routing mistakes

- **Leader across the play center.** A central element (boss bar, on-player combo) that needs a long
  run across the empty middle is a sign to split it into a second diagram.
- **Shared vertical channels.** If every left leader runs through `x=150`, one leader's horizontal
  run lands on a neighbor's vertical. Offset the channels (`x=150 / 158 / 166`) or order callouts so
  no label row falls inside a neighbor's vertical span.
- **The left-gutter sweep.** A left callout's last horizontal run goes from its channel to the label
  at `x≈60` and sweeps that band at the label's y. It crosses any other channel in the band that
  spans that y. Move the crossing label above or below the other's exit y, or move its channel. The
  right gutter mirrors this toward `x=1530`. Re-run `validate_wireframe.py` after each move; it
  prints the crossing point.
- **Geometry that contradicts the text.** If the document says the boss bar takes over the timer's
  top-center slot, both must be drawn in that region. Otherwise fix the drawing or state the
  deviation (see `screen-exemplars.md`).

## Rectangle or circle

- **Rectangle** (`class="region"`): panels, bars, meters, card rows, lists, multi-element
  clusters, anything with area (HP bar, XP bar, ability tray, boss bar, card grid).
- **Circle/ellipse** (`class="regionC"`): a single point element — one icon, one button,
  a status dot, an avatar, a single resource pip.

## Legibility

| Do | Don't |
| --- | --- |
| Keep gutter label text ≤ ~22 chars; detail goes in the legend table | Write paragraphs inside the SVG |
| Group every callout in `<g id="cN">` | Leave loose elements ungrouped |
| Use dashed strokes + `rx` so regions read as overlays | Solid fills that hide the wireframe |
| Stagger labels; one bend per leader; no crossings | Spaghetti leaders that cross |
| Font ≥ 16px; badges r=13–15 | Tiny text, micro badges |
| Reuse the palette classes from the kit | Re-style every element ad hoc |

## The legend table

Directly under the SVG; every number resolves here. Full column set in
`../templates/legend-table.md`.

```markdown
| # | Code | Element | Position | Shown when | Behavior / states | Data binding | Acceptance criteria | UX rationale | Accessibility |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | A1 | Run timer | top-left | always | second hand turns; pulses at 60 s left | run.timer 0–1200 s | When 60 s remain, then the pulse starts within 200 ms | The time left is the main goal, so it is always visible | numeric time beside the dial |
```

- **UX rationale** is required on every row. Write a plain reason; `ux-heuristics.md` helps you find
  it.
- **Data binding** ties the element to a game state, event, or field so it can be implemented (e.g.
  `BossPattern.telegraph_time`).

## Optional ASCII layout map

A fenced block above the SVG link, for readers skimming in plain text. It does not replace the SVG.

```text
┌───────────────────────────── 16:9 ─────────────────────────────┐
│ (1) run timer  (2) seal gauge             (9) boss HP bar       │
│ (3) HP/shield                                                   │
│ (5) energy                                                      │
│                           · player ·                            │
│                        (8) combo count                          │
│                                                                 │
│       (4) progress bar     (6) skill slots   (7) ultimate gauge │
└─────────────────────────────────────────────────────────────────┘
```

## Authoring loop

1. Set the layout zones from the approved screen, or from the GDD and references if there is none
   yet (the GDD often gives positions).
2. Copy `wireframe-kit.svg` to `wireframes/<screen>.svg` and lay out the zone boxes.
3. For each UI element, in reading order, draw region, badge, leader, and gutter label.
4. Write the legend table.
5. Validate, then compare the render with the approved screen.

## Validation

Do both the structural and the visual check.

**Structural.** For `.uiwire`, run `ui-ref wireframe lint` and `ui-ref wireframe render`. For manual
SVG, run the validator (standard library only):

```bash
python .claude/skills/game-ui-spec/templates/validate_wireframe.py wireframes/hud.svg wireframes/results.svg
```

It checks XML, the background rect, at most 10 callouts, each number appearing exactly twice (badge
and label), 4-point non-crossing leaders, gutter balance, and off-canvas text. Fix every FAIL. It
cannot see the legend, so match badges to legend rows by eye.

**Visual.** The lint cannot see clipped labels or crowding, so look at a render whenever Chrome or
Edge is available. The manual SVG has no intrinsic size; wrap it in HTML at the viewBox size. In Git
Bash on Windows, use `$(pwd -W)` instead of `$PWD`:

```bash
printf '<!doctype html><body style="margin:0"><img src="file:///%s" width="1760" height="820">' "$PWD/wireframes/<screen>.svg" > _v.html
chrome --headless=new --hide-scrollbars --window-size=1760,820 --screenshot=_v.png _v.html   # or msedge
```

In `_v.png`, confirm that no leaders cross, no label is clipped at the right edge, labels are
legible, and the geometry matches the document's text.
