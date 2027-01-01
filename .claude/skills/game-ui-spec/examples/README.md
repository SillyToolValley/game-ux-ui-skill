# Examples

This skill folder does not ship a worked screenshot bundle, because third-party captures may carry
separate rights. Generate an example from your own GDD and from first-party or properly attributed
references.

## What a finished package contains

```
ui_design/screens/*.json            canonical screen contracts
ui_design/components/*.json         canonical reusable components
ui_design/wireframes/*.uiwire       editable wireframe sources
ui_design/build/design-spec.md      generated document (also .html)
ui_design/build/wireframes/*.svg    generated wireframes
ui_design/build/prototype/          generated interaction prototype
ui_design/build/exports/            engine handoff and capability reports
ui_design/build/design-spec.pdf     optional, from build_pdf.py (.docx from build_docx.py)
references/ui/<collection>/<category>/   reference images, shown inline in the document
```

## What to check it against

1. References appear inline per screen, as a real image with what was taken and why. No dead links.
2. Every UI element is numbered, boxed or circled, and joined by a leader line to a label outside
   the frame, with full detail in the legend table below.
3. The UX rationale is readable by a mixed team (design, art, engineering, production). Framework
   names, if any, appear once in an appendix.
4. It can be implemented: immutable element codes, measurable criteria, full state matrices, and
   bindings tied to verified GDD fields and events or marked as assumptions.
5. Final approval comes from a named human and is bound to revision, content hash, and dependencies.
6. Prototypes and engine exports state what is manual or lossy.
7. It matches the approved screen. Validation does not check this; a person has to.

To generate one, copy this skill into your game project's `.claude/skills/`, install `ui-ref`, and
ask for a UI spec of the screens you want. See `../SKILL.md` for the process.
