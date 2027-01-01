# {Game}: UI/UX numbers and decisions tracker (template)

> A living list of every number and undecided choice in the spec, classified by source, followed
> through REVIEW and VERIFY. Collect the `[PLACEHOLDER: needs GDD confirmation]` tags and assumed
> values from acceptance criteria and legends here.
> Source: **`GDD`** (cites a GDD line) · **`Standard`** (WCAG, platform, accessibility) ·
> **`Assumed`** (author's proposal; needs a design decision or playtest).
> Status: `OPEN` · `PROPOSED` (has a default) · `LOCKED` (decided).

## 1. Numbers fixed by the GDD (use as is)
| Value | GDD § | Used in the UI by |
| --- | --- | --- |
| {…} | {§} | {element code} |

## 2. Numbers from standards (cite the source)
| Value | Standard | Used by | Status |
| --- | --- | --- | --- |
| Body text contrast ≥ 4.5:1 | WCAG 2.2 AA (check which text it covers) | all text | PROPOSED |
| UI and focus contrast ≥ 3:1, plus a non-color mark | WCAG 2.2 (check scope) | focus, bars | PROPOSED |
| No meaning by color alone | Game Accessibility Guidelines | all states | LOCKED |

## 3. Assumed numbers: need a decision (with proposed defaults)
| # | Item | Screen | Current (proposed) | Source | Status | How to decide |
| --- | --- | --- | --- | --- | --- | --- |
| D-01 | {low-HP threshold, etc.} | {screen} | {value} | Assumed | OPEN | {playtest / GDD decision} |

## 4. GDD additions needed (data contract)
List the UI-proposed events and runtime state fields from the spec. Add them to the GDD's event and
field tables when handing off to the technical design.

## 5. Rules
- Every `OPEN` item is `LOCKED` before shipping. Change assumed numbers only here; the spec refers to
  this tracker.
- AI does not set `LOCKED`. Record the explicit human decision and the revision it applies to.
- When you add a number to the spec, label its source (GDD / Standard / Assumed) and register it here.
