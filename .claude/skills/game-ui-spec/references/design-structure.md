# Contract and document structure

The canonical source is the JSON workspace created by `ui-ref spec init`. The blanks in
`../templates/design-skeleton.md` and `../templates/per-screen.md` are checklists, and a fallback
when the CLI is unavailable; they are not a second source. `ui-ref spec build` compiles the
contracts into Markdown, HTML, and SVG.

The readable deliverable is an annotated specification (redline): callouts, states, input,
accessibility, evidence, bindings, and acceptance criteria over the intended visual. It is not final
art. Keep the stages distinct: wireframe (structure), mockup (visual direction), prototype
(interaction), engine build (runtime truth).

## Contents

- [Canonical workspace](#canonical-workspace)
- [Document skeleton](#document-skeleton)
- [Per-screen anatomy](#per-screen-anatomy): legend, state matrix, input parity, data binding
- [Hard rules](#hard-rules)
- [Sources](#sources)

## Canonical workspace

```text
ui_design/
  project.json                 project scope and quality gates
  tokens.json                  visual/input/motion assumptions and decisions
  flows.json                   screen transitions
  references.json              evidence catalog with hashes and source URLs
  decisions.json               review decisions and rationale
  approvals.json               revision/hash/dependency ledger
  screens/*.json               screen contracts
  components/*.json            reusable component contracts
  wireframes/*.uiwire          deterministic wireframe source
  build/                       generated; do not hand-edit
```

Lifecycle is `draft` → `reviewed` → `approved`. The approval rules are in `../SKILL.md`.

## Document skeleton

Use this order. Title, introduction, annotated wireframes, and version history are the minimum
(Kiess, *A Practical Guide to UX Specifications*).

```
0. Title                       document / feature / version / date / author / status
                               (draft, reviewed, approved)
1. Overview and goals          problem / measurable success metrics / in and out of scope
2. Users and context           personas / platforms and input devices / entry context / assumptions
3. Screen flow (wireflow)      screen = box, transition = arrow (event label), branch = diamond;
                               game state ↔ HUD mapping
4. Global component inventory  reusable components + variants + tokens; define once, cite by code
5. Per-screen specs            the per-screen template for each screen (the main body)
6. Common rules                navigation model / global empty, loading, error / global accessibility
7. Open questions              per-screen questions collected here (a live section)
8. Version history             changelog per version
Appendix                       full flow diagram / evidence, approval, and dependency trace links
```

Wireflow conventions (NN/g): give each screen an explicit entry trigger and success/error exits,
label every arrow with its event or condition, and tie each game state to HUD visibility (combat:
HUD shown; menu: HUD hidden).

## Per-screen anatomy

Order in `per-screen.md`: Purpose → References → Wireframe → Legend → State matrix → Input parity →
Data binding → Navigation → Edge cases → Accessibility → UX rationale → Open questions →
Acceptance criteria.

### Legend table

Resolves every number in the SVG. Columns: `# | Code | Element | Position | Shown when |
Behavior / states | Data binding | Acceptance criteria | UX rationale | Accessibility`.
UX rationale (one plain line, no framework names) and measurable acceptance criteria ("when …, then
… within 200 ms") are required on every row.

### State matrix

One row per interactive element: `Element (code) | default | hover/focus | pressed/active | selected
| disabled/locked | loading | empty | error`. For each non-default state give the exact microcopy,
the visual indicator (icon + color + text), and the recovery path. Never convey a state by color
alone. Missing states are the most common gap in these documents; a spec without empty, error, and
loading is incomplete.

### Input parity table

`Action | Mouse | Keyboard | Gamepad | Touch | Screen reader`. Shows the screen works on every
input device, gamepad focus above all for a Steam/PC game.

### Data-binding table

Event-driven, never polled: `Code | Data field (GDD §) | Update event (GDD §) | UI-proposed event
(not in GDD) | Format | Fallback`. Bind each widget to a named GDD event. Keep fields and events in
separate columns: `level_reached` is a field, not an event. A trigger the GDD does not define goes
in the UI-proposed column, never silently in the canonical one. See rule 7.

## Hard rules

1. **Immutable element codes.** Every annotated element gets a code: uppercase section letter,
   number, optional lowercase variant (`A1`, `D7`, `K4b`). A removed element's code is retired and
   never reused; new elements append at the end. The SVG badge carries the running number, the
   legend carries the code.

2. **Given-When-Then acceptance criteria** on every element code and every non-default state. Each
   is atomic, answerable yes or no, and measurable: "results load within 200 ms", not "quickly".

3. **States are mandatory.** Fill the full state matrix for each interactive element.

4. **Annotation marks use a distinct contrast color** so callouts are never mistaken for real UI
   (the kit uses blue `#5b8def` regions and `#1e3a8a` leaders).

5. **Information order:** critical real-time information is most prominent, then tactical, then
   strategic (in menus), with meta settings deepest.

6. **Keep open questions live.** The document supports conversation with developers; it does not
   replace it.

7. **Check names against the GDD.** Every name in a binding field or event column must be
   copy-verifiable in the GDD's event or field table. Do not invent plausible handler names
   (`OnHealthChanged`, `XpGained`) and present them as canonical; this is a common model failure.
   Collect events and fields the GDD lacks in a "UI events/fields requiring GDD additions" table and
   track them for the technical design. Each field and event cites its GDD section, so missing
   provenance is visible. Never write "bound to GDD events" when most names are not there.

8. **Cite or flag numbers.** Every threshold or guarantee (a phase-split HP%, a latency budget, a
   "Rare ≥ 1" rule) cites the GDD line that fixes it, or is tagged
   `[PLACEHOLDER: needs GDD confirmation]`.

9. **Condition criteria on state.** If behavior branches on game state (inventory full, first
   occurrence, co-op vs solo), write each branch: `Given owned < 6, Then 1 new + 1 upgrade
   guaranteed; Given owned = 6, Then upgrades only`. A single unconditioned criterion is wrong in
   the other branches.

10. **No contradiction across sections.** An element code has the same position and behavior
    everywhere. If the wireframe contradicts the text ("timer top-center" while the clock is drawn
    top-left), follow the GDD's placement, fix the other side, and state the deviation (see
    "Deviating from an exemplar" in `screen-exemplars.md`).

## Sources
Kiess "A Practical Guide to UX Specifications"; NN/g wireflows; UXMatters cascading UX design documents
(immutable codes, leader lines, legend); Stéphanie Walter (state matrix, a11y, interaction
parity); Material Design states; Parallel HQ / AltexSoft (Given-When-Then); Unreal
EventBasedUI / Unity UI Toolkit data-binding; UXPin / Balsamiq (artifact types).
