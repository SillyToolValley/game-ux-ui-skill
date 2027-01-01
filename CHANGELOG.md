# Changelog

All notable changes to game-ux-ui-skill are documented here. The project follows semantic versioning.

## [0.6.0] - Unreleased

Rewritten around a real overhaul of a Unity game's UI and a review of current public skills, platform documents, and research. The anchor loop stays for new screens. It no longer pretends to cover a game that already has a UI.

### Added

- **Overhaul path** (`references/overhaul.md`): inventory, three directions on three views, a decision table, a parts bench in the engine, one screen to the end, roll-out, clean-up, and the failed attempts behind it. Matching one finished screen is its own shorter path.
- **Checks in the running game** (`references/verify-in-engine.md`): capture recipes per engine, state over time, real input, never stranding the player.
- **A wireframe and a parts sheet before the finished screen** (`references/wireframe-and-parts.md`): what to draw, which UI assets to make, and how to put a screen together from them.
- `references/text-and-localisation.md` and `references/unity-ugui.md`.
- `ui-ref measure`: height and contrast of one line of text in any screenshot, against the main background colour and, as an estimate, at the worst spot around the text. On synthetic backgrounds the estimate missed about one low-contrast case in eight, all small highlights behind the letters, so a pass over a busy scene is not proof. An outline around the letters is counted when `--text` gives the fill. A crop needs `--capture-height`. `--versus` compares two areas without colour. 8-bit, non-interlaced PNG needs no extra dependency.
- `ui-ref audit --stress-text`: lengthens each visible piece of text of two letters or more to the low end of average translations from English and reports what no longer fits. `translate="no"` skips a label.
- `ui-ref compare`: a Previous toggle that shows the last round.
- `ui-ref anchor add --own-game`: for a finished screen of your own game; its template keeps the look instead of changing it.

### Changed

- The critique asks for up to three gaps, each with a crop or a number, instead of exactly three; compares with the previous round; and ships the best round, not the last.
- Judge by eye before running `audit` or `measure`.
- **The specification pipeline is now a separate skill, `game-ui-spec`**, in English throughout. If you copied the old skill folder, delete it and copy both; files that moved would otherwise stay behind. `ui-ref spec` commands are unchanged.
- `concept-art.md` replaces `art-concept-imagegen.md` and the art-concept brief template.
- READMEs open with finished screens and what to ask for. Sources, the blind test and limits moved to `docs/evidence.md`. Pipeline and reference-collection documentation moved to `docs/spec-pipeline.md` (four languages).
- The Lucid Dawn example no longer contains screenshots of other companies' games. It names each screen and links to the page that shows it.
- The Grenade showcase shows the current direction. The earlier concept images belonged to a dropped one.

### Fixed

- **`ui-ref compare` drew the anchor over the candidate**, so the side-by-side view of 0.5 showed the same picture twice. Sheets made with 0.5 are worth making again.
- `platform-numbers.md`, re-read at the source: text inside glyphs has the same floor as other text (it said 13 and 9 px); the flat 40% localisation budget is too small for labels under about 50 characters; added the 1080p handheld requirement, disabled-text and high-contrast ratios, line length, subtitles, tvOS and iOS minimums, and Steam Machine.
- `audit --platform handheld` compared font size with a character-height requirement and did not scale to 1080p. It now asks for 12 px at 720 and 800 lines and 19 px at 1080. `mobile` warns under 17 px instead of 14.
- A comparison round that lost its `round.json` is no longer overwritten by the next one.
- `audit` uses XAG's large-text sizes on `tv` and `desktop` as font sizes, which is an approximation, and 3:1 for disabled text. It no longer passes contrast a hair under the floor. Some builds that passed 0.5 will fail.
- `audit` reported screen-reader-only labels as clipped, low-contrast text. It now warns that the visible words were not checked.
- `.gitignore` would have hidden new files in `.claude/skills/game-ui-spec/`.
- `build_pdf.py` turned relative links into full paths on the author's computer inside the PDF. They now point to `--link-base`, or are plain text without it.
- `ui-ref compare` accepted an HTML file as a picture, failed on names with `#` or `%`, and halved ultrawide anchors. A page or picture that cannot be opened now gives a message instead of a traceback.

## [0.5.0] - 2026-11-19

The default workflow changes from "collect many references, compile contracts, render wireframes" to an anchor loop: one shipped screen as the anchor, a full-fidelity build, and screenshot comparison against that anchor. In use, the contract-first path produced plausible but generic screens; a single strong reference handed to a capable model did better.

### Added

- `ui-ref anchor add` / `anchor show`: one hero anchor per screen with source, hash, size, and browser-extracted palette; at most two supports, each with a named `--borrow`; an `ANATOMY.md` template for measured anatomy, keep/change/drop translation, and a short plan.
- `ui-ref shot`: screenshot an HTML build or URL at the anchor's size and start a numbered comparison round.
- `ui-ref compare`: a dependency-free side-by-side sheet with squint, values, safe-area and thirds guides, overlay, and flicker, plus a nine-lens critique template. Accepts any screenshot, including engine captures.
- `ui-ref audit`: deterministic floor checks on an HTML build for `tv`, `desktop`, `handheld`, and `mobile` presets — text size, contrast, safe area, clipped text, touch targets, page overflow, initial focus — with an explicit list of what was not assessed.
- Skill references: `anchor-workflow.md`, `finding-anchors.md`, `game-ui-tells.md`, `platform-numbers.md`, `feel-and-states.md`.

### Changed

- `SKILL.md` is now a short router whose default path is the anchor loop. The previous contract workflow moved unchanged to `references/spec-pipeline.md` (since 0.6, the `game-ui-spec` skill) and is opt-in.
- Removed the `gameuidatabase` site preset, and `collect` now refuses gameuidatabase.com URLs: the site's robots.txt (checked November 2026) disallows AI agents and AI training crawlers and marks content `ai-train=no, use=reference`. Galleries are for a person to discover which game to study; captures are first-party.
- `screen-exemplars.md` is labelled as roguelite-leaning and no longer lists gallery deep links.
- READMEs lead with the anchor loop in all four languages.

### Renamed

- The project is now **game-ux-ui-skill** (formerly Game-UI-Reference-Cli; distribution formerly `ui-ref-cli`). The `ui-ref` command is unchanged and `game-ux-ui` is installed as an alias. Python module names and the contract schema `$id` are unchanged.

### Compatibility

- Every v0.4 command (`spec`, `wireframe`, `prototype`, `analyze`, `export`, `init`, `scan-local`, `collect`) is unchanged.
- The new commands add no core dependency. `shot`, `audit`, and palette extraction use the existing optional `browser` extra; set `UI_REF_BROWSER_PATH` to use a specific Chromium binary.

## [0.4.0] - 2026-08-25

### Added

- A canonical `ui_design/` contract workspace for projects, tokens, flows, references, decisions, approvals, screens, components, and deterministic `.uiwire` sources.
- Validation gates for immutable IDs, viewport geometry, hierarchy, evidence, state completeness, accessibility, input-device parity, Given/When/Then acceptance criteria, data-binding provenance, and flow targets.
- Hash-bound `draft` → `reviewed` → `approved` lifecycle transitions; final approval requires an explicitly named human and becomes stale when contract dependencies change.
- Engine-neutral Design IR plus reproducible Markdown, HTML, annotated SVG, and build manifests.
- A static clickable prototype with keyboard and gamepad navigation, scenarios, safe-area visualization, transition wiring, and a release approval gate.
- Explicit handoff exporters for Unity UI Toolkit, Unity uGUI, Godot, and Cocos, each with capability and hash manifests.
- Screenshot/video analysis packets, frame extraction and deduplication, evidence contact sheets, and draft-only multimodal-result import with exact packet and source-evidence hash checks.
- Automated tests and a Windows/Linux, Python 3.10/3.13 CI matrix.

### Changed

- The CLI is now described as an evidence-backed game UX/UI research and specification compiler.
- `init` is idempotent and preserves unknown configuration metadata while adding the structured-design workspace setting.
- Local manifests include SHA-256 provenance, timestamps, image dimensions, and a versioned format.
- Reference synchronization preserves stable IDs and human notes, and marks missing evidence instead of deleting records.
- Duplicate-content references retain separate URI identities, current evidence hashes are rechecked at validation time, and malformed catalogs are preserved instead of overwritten.
- Authored flows now drive prototype entry/navigation and conflicting action targets fail validation.
- Prototype routes honor source scenario/mode gates, hidden source controls, role provenance, exact replay history restoration, and role-preserving room returns.
- Modal previews now enforce inert backgrounds, deterministic initial focus, keyboard/gamepad cancel behavior, focus trapping, opener restoration, and a focusable authoritative waiting state.
- Navigation metadata validates source guards, mode-specific destinations, target scenarios, z-order, nested control contracts, and explicit history restoration.
- Conditional element applicability now controls default wireframes and live prototype scenarios, including hidden modal descendants.
- Screens can declare a `default_scenario`, and elements can declare validated `rect_overrides` so scenario-specific reflow is preserved in wireframes, prototypes, Design IR, and Unity uGUI handoff JSON.
- The bundled `game-ux-ui-design` companion skill now uses the canonical contracts and distinguishes AI review from human approval.

### Security and reliability

- Collection rejects private, loopback, link-local, credential-bearing, and unsafe redirect URLs; browser requests are guarded with the same public-network policy.
- Project-owned paths cannot escape the configured project/workspace roots, and local scanning ignores symlinks that resolve outside the reference root.
- Network and media limits are validated before work begins; response bodies, browser HTML, robots files, and error records are bounded.
- Generated pages use restrictive content-security policies and escape authored labels and metadata.
- Writes use atomic replacement to avoid partially written configuration, manifests, and generated artifacts.
- Lifecycle contract/approval/decision updates commit together; reviewed history cannot be erased by force creation or AI import.
- AI imports validate every proposed contract and wireframe before a single write, bind evidence IDs to the exact packet and content hash, and commit references/screens/wireframes as one rollback-safe transaction.
- Unsupported reference types, malformed quality gates/contracts, disconnected ordered flows, blank approval identities, and empty release sets fail closed with actionable diagnostics.
- Prototype and engine exports are staged and swapped as exact generated sets, preventing removed screens from lingering in manifests.
- Generated-directory commands refuse regular files and symbolic links at output paths, preserving user-owned data.

### Compatibility

- Existing `init`, `scan-local`, and `collect` workflows remain available.
- The structured-design workflow is additive. Existing projects can run `ui-ref init` and then `ui-ref spec init` to adopt it.

[0.5.0]: https://github.com/SillyToolValley/game-ux-ui-skill/releases/tag/v0.5.0
[0.4.0]: https://github.com/SillyToolValley/game-ux-ui-skill/releases/tag/v0.4.0
