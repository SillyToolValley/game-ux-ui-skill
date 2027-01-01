---
name: game-ui-spec
description: >-
  Writes and validates game UI specifications with the `ui-ref spec` CLI: screen contracts,
  annotated wireframes, flow prototypes, approval trails, engine handoff scaffolds (Unity, Godot,
  Cocos), and structured reverse-engineering of game screenshots or video. Use when the user asks
  for a spec, design document, wireframe, redline, clickable flow prototype, sign-off record, or
  engineering handoff for a game's UI. Not for making a screen look good or building it; use the
  sibling skill game-ux-ui-design for that.
---

# game-ui-spec

Turns a game's UI into a package that design, art, engineering, QA, and production can review
without guessing. The source is a set of JSON contracts under `ui_design/`; Markdown, HTML, SVG,
prototypes, and engine files are generated from them.

## What this does not do

Validation proves the contract is consistent, not that the screen is good. In one real project
one edition of the lobby contract disagreed with the approved concept in all five placements it
named, and a later 13-screen edition validated with 0 errors and 0 warnings. Validation compares a
contract with itself, not with the picture.

- Lay out, build, and approve the screen first with `game-ux-ui-design`, then record it here. Its quick
  layout wireframe comes before the screen; the contract and the redline made from it come after. A
  contract written before anyone has seen the screen is a guess with a schema.
- Keep one source of truth. Do not maintain a contract and a concept that disagree: when the
  approved screen changes, change the contract or retire it.

Links to `references/` and `templates/` are relative to this skill's directory. Run every `ui-ref`
command from the game project's root: `ui_design/` and `references/ui/` are folders in that project.

## Rules

- Keep reference images as separate files under `references/ui/` so origin and hash stay
  traceable, and display them inline in generated documents through relative paths.
- A GDD statement, direct observation, inference, assumption, standard, and human decision are
  different provenance classes. Never present an inference as a fact.
- Screen, component, element, reference, and decision IDs are immutable. Retire them; do not
  reuse them.
- AI may draft and mark work reviewed. Only a named human approves a revision. Never pass
  `--human-confirmed` unless the user explicitly approved that exact revision.
- Approval is bound to the contract hash and its token, flow, reference, and component hashes. A
  dependency change makes it stale and blocks release output.
- Do not invent runtime field or event names and attribute them to the GDD. New names are UI
  proposals until the game adopts them.
- Every interactive element needs input, default/focused/pressed/disabled states, accessibility
  metadata, and measurable acceptance criteria before review.
- Numbers carry a unit and a source (GDD, standard, or decision ID). If evidence, a font, an
  engine version, or a human decision is missing, name the gap and its effect.
- Exporters create scaffolds, not production UI. Always report the `manual_or_lossy` items.
- Do not redistribute collected screenshots.

## Workflow

Use these stage names in notes and handoffs.

### ORIENT: scope

Read the GDD or brief. Identify platforms, aspect ratios, locales, input devices, engine, screen
list, core flow, game state per screen, and exclusions. Ask only for what materially changes the
result; record other gaps as assumptions in the contracts.

```bash
ui-ref init --project-name "<game>"
ui-ref spec init --project-name "<game>" --locale <locale>
```

`ui-ref init` can be re-run. A second `spec init` stops unless you add `--force`, which refreshes starter metadata and keeps authored content.

### EVIDENCE: register references

Follow `references/ui-ref-cli.md`. To choose what to reference, use `finding-anchors.md` in the
`game-ux-ui-design` skill. Copy selected captures into `references/ui/<collection>/<category>/`:

```bash
ui-ref scan-local
ui-ref spec import-references
```

For each applied pattern, record what is visible, why it transfers to this game, and where it may
not. With no reference, set an explicit `evidence_exception`.

### OBSERVE: reverse-engineer screenshots or video (optional)

```bash
ui-ref analyze media <screenshots-or-video> --interval 2 --frame-limit 120
```

This indexes evidence and writes a bounded analysis packet; it does not call an AI provider. Give
`analysis-prompt.md`, `analysis-packet.json`, and `analysis-result.schema.json` to a vision model.
Its result must name provider, model, prompt version, input hash, evidence IDs, and confidence, and
label every claim `observed`, `inferred`, or `unknown`. Then:

```bash
ui-ref analyze import <result.json> --packet <analysis-packet.json>
```

Imported screens stay `draft`. Facts a still image cannot show (pause behavior, first focus,
cancel/back, destructive confirmation, missing/error behavior) become open questions.

### SPEC: write the contract

```bash
ui-ref spec add-screen "<name>" --id <screen-id> --author "<who>"
ui-ref spec add-component "<name>" --id <component-id> --author "<who>"
```

`--author` defaults to `human`. If you are an agent, give your own name, so the record stays true.

Edit the JSON. Each screen covers purpose, entry and exit, viewport and safe area, evidence,
elements and geometry, interactions, states, data bindings with provenance, accessibility, edge
cases, open questions, and acceptance criteria. `references/design-structure.md` and
`templates/per-screen.md` are checklists, not a second source.

Write the UX rationale in plain language: what the player notices first and why, how the layout
prevents mistakes on each input device, how feedback adds feel without hiding critical information,
first-time vs repeat use, accessibility, and the top risks with the cheapest test that could
disprove the design. Reason with `references/ux-heuristics.md`; keep framework names out of the text.

### VALIDATE

Make the wireframe once the contract has its elements; one made earlier is empty and fails the
check. To start it over after larger changes, add `--force`.

```bash
ui-ref wireframe new <screen-id>
ui-ref spec validate --strict
ui-ref wireframe lint ui_design/wireframes/<screen>.uiwire
ui-ref wireframe render ui_design/wireframes/<screen>.uiwire
ui-ref spec check --strict
```

`.uiwire` is the wireframe source and SVG is generated from it; see
`references/annotated-wireframe-svg.md`. Fix every error, look at each render, compare it with the
approved screen, and summarize remaining warnings and open questions for the reviewer.

### REVIEW: record approval

```bash
ui-ref spec promote screen <screen-id> --to reviewed --by "<reviewer>" --note "<scope>"
```

Show the user the exact revision, remaining assumptions, evidence limits, and manual engine work.
Only after the named human approves it:

```bash
ui-ref spec promote screen <screen-id> --to approved --by "<human>" \
  --note "<approval scope>" --human-confirmed
```

Components work the same way. To change an approved artifact, move it back to draft and review it
again; never edit the approval ledger by hand.

### RENDER: build documents

`ui-ref spec build` writes `design-spec.md`, `design-spec.html`, wireframe SVGs, and a manifest
under `ui_design/build/`. Do not edit them by hand. For a wide PDF or an editable Word file, run
from the game project root:

```bash
pip install markdown python-docx
python .claude/skills/game-ui-spec/templates/build_pdf.py ui_design/build/design-spec.md --lang <lang>
python .claude/skills/game-ui-spec/templates/build_docx.py ui_design/build/design-spec.md --lang <lang>
```

Adjust the path if the skill is installed elsewhere. The PDF needs Chrome or Edge; the DOCX embeds
SVGs through a sibling PNG, CairoSVG, or Chrome/Edge, and leaves a visible note if none works.

### PROTO: exercise flows and states

Run `ui-ref prototype build`; `--release` requires current approval for every screen. The static
prototype covers screen transitions, state scenarios, keyboard focus, basic gamepad confirm/back,
and safe-area preview, and shows the contract hash.

### EXPORT: engine scaffolds

Run `ui-ref export unity-uitoolkit` (or `unity-ugui`, `godot`, `cocos`). Read
`capability-report.json` and `export-manifest.json` each time. `references/engine-export.md` covers
options, what each engine gets, and runtime integration.

### VERIFY

Run `ui-ref spec trace screen <screen-id>` and `ui-ref spec check --strict`. Check source hashes,
evidence links, bindings, focus order, states, and acceptance criteria. View wireframes and
prototypes at the target ratios, and re-test dense screens in an engine build: a wireframe cannot
show combat legibility or feel.

## Without the CLI

Write a clearly labeled draft from `templates/design-skeleton.md`, `templates/per-screen.md`, and
`templates/wireframe-kit.svg`, with the same IDs, provenance, and coverage. State that hashes,
approvals, deterministic builds, prototypes, and exports are pending.

## Files

- `references/ui-ref-cli.md`: collecting, curating, and importing evidence; rights notes.
- `references/design-structure.md`: contract coverage and document anatomy.
- `references/annotated-wireframe-svg.md`: `.uiwire` grammar and manual SVG redlines.
- `references/engine-export.md`: runtime integration, performance, choosing a Unity UI system.
- `references/ux-heuristics.md`: checklist for reasoning about a screen.
- `references/screen-exemplars.md`: per-screen patterns, mostly from roguelites.
- `templates/`: fallback documents (also `design-tokens.md`, `decisions-tracker.md`,
  `usability-test.md`, `legend-table.md`), `validate_wireframe.py`, PDF/DOCX converters.
- `examples/README.md`: what a finished package contains.
