# {Game} UI/UX design document: {feature / screen group}

> Manual fallback for when the CLI is unavailable. Normally `ui_design/*.json` is the only source and
> `ui-ref spec build` generates this view. Keep wireframes and reference images as separate files and
> show them inline through relative paths.
> Authoring rules: `references/design-structure.md`, `references/ux-heuristics.md`.

---

## 0. Title

| Item | Value |
| --- | --- |
| Document | {Game} UI/UX design document: {screen group} |
| Game / build | {game} / {milestone, e.g. vertical slice} |
| Version / date / author | v0.1 / {date} / {author} |
| Status | one of draft, reviewed, approved; approved revision and hash in `approvals.json` |
| Source GDD | `{path}` ({section refs}) |

## 1. Overview and goals

- **Problem this document solves**: {what UI problem this design answers}
- **Core experience goal**: {1–2 sentences, from the GDD's core experience section}
- **Measurable success metrics**: {testable, from the GDD's pass criteria, e.g. "at any moment the player can tell the remaining time within 1 s"}
- **In scope / out of scope**: {screens in and out}

## 2. Users and context

- **Player persona**: {target audience, skill range from new to expert}
- **Platform / input devices**: {PC/Steam; keyboard and mouse + gamepad (+ touch?)}
- **Entry context / assumptions**: {when and where each screen is encountered}

### 2-1. Design principles (held on every screen)
Check each screen's UX rationale against these. (Methodologies behind them go in the appendix.)

| # | Principle | What it means in this game | If broken |
| --- | --- | --- | --- |
| P1 | Immediate feedback | {every action and state change gets a visible and audible response} | {weak feel, lost awareness} |
| P2 | Readable danger | {player, then threats, then pickups, in that order of visibility} | {danger goes unseen} |
| P3 | Readable when crowded | {key information stays distinct among many enemies and projectiles} | {lethal patterns get buried} |
| P4 | Consistency | {same positions, colors, icons, and controls across screens} | {confusion on every screen} |
| P5 | Little at first | {essentials first, the rest when needed} | {new players overloaded} |
| P6 | Accessibility | {no color-only meaning, subtitles, screen-shake toggle, remapping} | {color-blind and sensitive players excluded} |

## 3. Screen flow (wireflow)

```text
{paste the GDD screen flow; annotate each node with its game STATE and section number here}
```
![screen flow](wireframes/flow.svg)

| Transition | Trigger (event / condition) | Destination | State ↔ HUD |
| --- | --- | --- | --- |
| {Title→Main} | {any key} | {Main Menu} | {HUD hidden} |

### 3-1. Reference overview
Shipped game UI the wireframes draw on. Image files stay in `references/ui/`; each screen's
`#### References` section shows them inline with an explanation. This table is the overview.

| Screen type | Game / source | What was taken | Section |
| --- | --- | --- | --- |
| In-game HUD | {Vampire Survivors, Dead Cells} | {timer position, 4-slot loadout…} | see §5.1 |

## 4. Global component inventory

Define reusable components once, with variants and tokens, and cite them by code in each screen.

| Code | Component | Variants | Tokens (color / type / spacing) | State matrix |
| --- | --- | --- | --- | --- |
| C-CARD | choice card | common/uncommon/rare/epic | {…} | §6 or per screen |
| C-BAR | horizontal meter | hp/xp/progress/boss | {…} | n/a |

## 5. Per-screen specs

> Each screen is one `per-screen.md` block, in this order: Purpose → References → Wireframe → Legend →
> State matrix → Input parity → Data binding → Navigation → Edge cases → Accessibility →
> UX rationale → Open questions → Acceptance criteria.

- 5.1 {In-game HUD}
- 5.2 {Level-up / item pick}
- 5.3 {Boss reward (skill tree + pick 1 of 4 items)}
- 5.4 {Results / summary (win and loss branches)}
- 5.5 {Boss fight HUD variant}
- 5.6 {Character select} …

## 6. Common rules

- **Navigation model**: {focus movement, default selection, back/cancel, stick vs mouse}
- **Global empty / loading / error patterns**: {shared handling}
- **Global accessibility**: {color-vision palettes, screen-shake and flash toggles, hitbox display, reduced cut-ins, subtitles; cite the GDD's accessibility section}
- **Layout / safe area**: {16:9 base, 21:9 and 4:3 handling, HUD scale}

### 6-1. Cross-screen UX rationale
UX risks and decisions that span screens, tied to the GDD's risk register.

| UX risk (and GDD risk) | Screens | Decision / mitigation | How to verify |
| --- | --- | --- | --- |
| {too much on screen, danger goes unseen} | HUD, boss fight | {layer by color, shape, and sound} | {playtest in color-vision modes} |

## 7. Open questions

Collect each screen's open questions here. This section stays live.

## 8. Version history

| Version | Date | Change |
| --- | --- | --- |
| v0.1 | {date} | first draft |

## Appendix

- Full flow diagram / sitemap
- `references/ui` manifest: `ui_research/manifests/local_ui_refs_manifest.md`
- Contract, approval, and dependency trace: output of `ui-ref spec trace screen <screen-id>`
- Methodologies used (once, here only)
