### 5.{x} {Screen ID}: {screen name}   · State: `{GameState}`

> Manual checklist for when the CLI is unavailable. Normally you edit `ui_design/screens/<id>.json` and
> `ui-ref spec build` writes the document. Do not skip an item below.

#### Purpose

{What this screen lets the player do, 1–2 sentences}

| Item | Detail |
| --- | --- |
| Entry | {from where / on what event} |
| Exit | {to where / on what condition} |
| Input context | {real time during combat? paused? focus navigation?} |
| Display priority | {core / extended, per the GDD's experience priorities} |

#### References

> Keep reference images as separate files in `references/ui/` and show them inline through relative
> paths. They are study citations; keep the source and a rights note with each.

*Source: {game}, {capture source}.*

![{Game A: what was taken}](references/ui/{collection}/{category}/{a}.jpg)
**What:** {element referenced}. **Why:** {reason}. **Applied to:** {callout code}

![{Game B: what was taken}](references/ui/{collection}/{category}/{b}.jpg)
**What:** {…}. **Why:** {…}. **Applied to:** {…}

| Reference point | Our callout | Reason |
| --- | --- | --- |
| {…} | {…} | {plain reason} |

#### Wireframe

![{Screen ID} wireframe](wireframes/{screen-id}.svg)
> Number badges sit on elements inside the frame; leader lines run to labels in the gutters **outside**
> it. Details are in the legend below.

(ASCII map for quick scanning, optional)
```text
{ASCII layout map with (n) markers, same numbering as the SVG}
```

#### Legend

Explains every number in the wireframe. `UX rationale` and `Acceptance criteria` are required.
> Acceptance criteria are **measurable** ("within 200 ms", "within 1 s"), never "quickly". For elements
> that branch on state (inventory full, first occurrence, co-op vs solo), write **each case
> separately**. Thresholds and guarantees ("phase at 55% HP", "one Rare guaranteed") **cite the GDD line
> or carry `[PLACEHOLDER: needs GDD confirmation]`**. `UX rationale` is plain, with no framework names
> (e.g. "nothing may ever cover the time remaining").

| # | Code | Element | Position | Shown when | Behavior / states | Data binding | Acceptance criteria | UX rationale | Accessibility |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | {A1} | {element} | {position} | {condition} | {behavior / animation} | {GDD field / event} | {when … → then … (within 200 ms)} | {one plain line} | {non-color cue} |

#### State matrix

Each non-default state gets microcopy, a visual cue (icon + color + text), and a recovery path. No meaning by color alone. For `loading`, **distinguish the entry animation from data not yet received** (e.g. a remote co-op player's HP arriving late). Do not leave a cell blank; give the reason (e.g. "N/A: read-only, synchronous local value").

| Element (code) | default | hover/focus | pressed/active | selected | disabled/locked | loading | empty | error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| {card (A3)} | {normal} | {highlighted border / focus ring ≥3:1} | {pressed + SFX} | {selected mark} | {lock + reason} | {skeleton} | {"No choices available"} | {"Data error. Try again."} |

#### Input parity

| Action | Mouse | Keyboard | Gamepad | Touch | Screen reader |
| --- | --- | --- | --- | --- | --- |
| {pick a card} | click | Enter | A | tap | {"Steel Sword, attack +10, selected"} |

#### Data binding

Event-driven, no polling. Every name must be **copy-verifiable** in the GDD. Keep fields and events separate, and do not invent events: a UI event the GDD lacks goes in the UI-proposed column.

| Code | Data field (GDD §) | Update event (GDD §) | UI-proposed event (not in GDD) | Format | Fallback |
| --- | --- | --- | --- | --- | --- |
| {A1} | {run.timer (§4-1)} | {the real name, if the GDD has one} | {proposed name + assumption/decision ID} | {mm:ss} | {0:00} |

> If there is any proposed event, add a table named **"UI events/fields requiring GDD additions"** at the
> end of the screen or in the appendix, and track it for the technical design. Do not claim "bound to GDD
> events" when they are not.

#### Navigation

{Screen ID each control leads to, with the transition}

#### Edge cases

{0 choices, missing data, input flood, colliding events …}

#### Accessibility

{focus order (numbered dots) / label association / alt text / contrast ≥3:1 / color vision, screen shake, subtitles; only what applies to this screen}

#### UX rationale

Why the screen looks like this, in plain language with no framework names (use `ux-heuristics.md` only as a private check).
- **Readable at a glance**: {what to see first / eye path / how key information survives many enemies and projectiles}
- **Control and error prevention**: {visible button and key prompts, confirm and cancel, plain message when something goes wrong}
- **Fun and feel**: {feedback on key actions, limited so it never covers important information}
- **First play vs repeat play**: {essentials first, more over time / fast for experts; if out of scope, say so}
- **Accessibility**: {no color-only distinction (color + shape + text), subtitles, shake and flash toggles, remapping; what applies here}
- **What to watch on this screen (top 3–5) and mitigations**: {describe each risk plainly and how this design handles it. Refer to the game's risk list by description, not number. End with one line: which risks UX addresses and which belong to development or production}

#### Open questions

{open questions}

#### Acceptance criteria (test checklist)

- [ ] {testable item: when … → then …}
- [ ] {the screen can be completed with a gamepad alone}
- [ ] {key distinctions hold in color-vision modes}
