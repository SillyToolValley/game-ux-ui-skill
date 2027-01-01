# {Game}: design tokens (template)

> SPEC/EXPORT checklist for turning wireframes and components into visual tokens an engineer can use.
> Normally `ui_design/tokens.json` is the source. Map color hex, type, spacing, radius, and motion to
> engine variables (UI Toolkit USS `--var`, Unreal Slate styles, CSS custom properties).
> Rule: color never carries meaning alone; pair it with an icon, shape, position, or text. An
> alternate color-vision palette is required.

## 0. Naming
`--<ns>-<category>-<meaning>[-<state>]`. Categories: `color · type · space · radius · elev · motion · z · comp`.

## 1. Color: surfaces and text
| Token | hex | Use | Contrast |
| --- | --- | --- | --- |
| `color.bg.base` | `{#}` | lowest background | n/a |
| `color.bg.surface` | `{#}` | panels, modals | n/a |
| `color.bg.raised` | `{#}` | cards, items | n/a |
| `color.text.hi` | `{#}` | titles, emphasis | {WCAG level for this scope + source} |
| `color.text.mid` | `{#}` | secondary | {WCAG level for this scope + source} |
| `color.text.lo` | `{#}` | disabled (not for body text) | {UI/text level + source} |

## 2. Color: functions and resources (fixed distinct hues, always with position + icon)
| Token | hex | Meaning | Paired shape |
| --- | --- | --- | --- |
| `color.accent` | `{#}` | brand / main accent | {icon} |
| `color.hp` / `color.resourceN` | `{#}` | each resource | {icon} |
| `color.danger` | `{#}` | danger / lethal | warning shape |
| `color.success` | `{#}` | success / unlock | check |
> Give each game resource (health, resource, progress, enemy threat) a **different color**. Separate two
> close hues by position, size, or icon.

## 3. Color: rarity and state
| Rarity / state | Token | hex | Shape backup |
| --- | --- | --- | --- |
| {common…} | `color.rarity.*` | `{#}` | border / corner shape |
| focus | `color.state.focus` | `{#}` | ring + shape change; record the contrast source |
| disabled | `color.state.disabled` | `{#}` | lock + reason |
| error | `color.state.error` | `{#}` | problem + fix text |

## 4. Typography
| Token | Family | Notes |
| --- | --- | --- |
| `type.display` | `{to be decided}` | headings (check the license) |
| `type.ui` | Latin: {…} · CJK: {Pretendard / Noto Sans CJK…} | body, labels |
| `type.num` | **tabular figures** ({mono}) | keeps timer, HP, and damage digits from shifting |

Take the size scale (px), line height, and user text scaling from `{DEC ID or platform standard}`.
Define the CJK line-break policy and the overflow/reflow behavior at maximum scale together.

## 5. Spacing, radius, elevation, motion
- Propose `space.*`, `radius.*`, and `elev.*` in the token contract and fix them by `{DEC ID}`.
- **Motion tokens cite GDD timings** (e.g. 0.45 s time stop, 8 s shield). Register assumed motion values
  in the tracker (`decisions-tracker.md`). Reduced motion and the shake/flash toggles set them to 0 or
  shorten them.

## 6. Accessibility palettes
Alternate hues per color-vision mode, with shape as the first distinction. Record the scope and the
standard for each text, UI, and focus contrast level, and require a non-color mark.

## 7. Component tokens
Map each component in the inventory (section 4 of the design document: C-BAR, C-CARD, …) to real
values: height, color, radius, motion.

## 8. Engine mapping example (UI Toolkit USS)
```css
.{ns}-root { --{ns}-color-accent: {#}; --{ns}-space-3: 12px; --{ns}-radius-lg: 12px; }
.{ns}-bar-hp { background-color: var(--{ns}-color-hp); }
```
> Keep the tokens in one `.uss` or style asset and reference them with `var()`. Themes and color-vision
> palettes then become a root class swap.

## 9. Open (needs an art decision)
{display font / final color-vision values / character theme colors …}
