# Platform numbers

Contents: [Text size](#text-size) · [Contrast](#contrast) · [Lines and subtitles](#lines-and-subtitles) ·
[Safe area](#safe-area) · [Targets](#targets) · [Controller and handheld programmes](#controller-and-handheld-programmes) ·
[Text expansion](#text-expansion) · [Sweep sizes](#sweep-sizes) · [Audit presets](#audit-presets) · [Sources](#sources)

Floors, not goals: shipped games usually sit above them. Checked against the linked pages on
2027-01-01. **Primary** means the platform holder's or standard's own page was read.
**Convention** means common practice with no single authority. PlayStation and Nintendo publish
requirements to licensed developers only, so nothing here speaks for them. Re-check before a
certification submission.

## Text size

| Context | Floor | Source |
| --- | --- | --- |
| Console, 1080p / 4K | 26 / 52 px | XAG 101, primary |
| PC and VR, 1080p / 4K | 18 / 36 px | XAG 101, primary |
| Mobile and streaming, 100 / 200 / 400 DPI | 18 / 36 / 72 px | XAG 101, primary |
| Text inside a glyph or icon | Same floors as above | XAG 101, primary |
| Steam Deck, 1280x800 | 9 px, aim for 12 px, readable at 30 cm | Valve, primary |
| Handheld at 1280x720 (Xbox programme) | 9 px, 12 px recommended | Microsoft, primary |
| Handheld at 1920x1080 (Xbox programme) | 14 px, 18 px recommended | Microsoft, primary |
| Text scaling | Up to 200% of the minimum size, with no content, function, or meaning lost | XAG 101, primary |

These are heights of **rendered characters in a capture**, not font sizes. A 9 px CSS font draws
characters well under 9 px. Measure the smallest text in a real capture with `ui-ref measure`. XAG
counts from the top of a tall letter to the bottom of a hanging one, so all-caps text measures
short. For the XAG rows, measure a word like "Agy" in the same font and size. An
outline counts towards the height only if it has more than 2:1 contrast with the background.
Handheld minimums are far below what is comfortable; treat the recommended value as the floor for
anything a player must read.

## Contrast

| Element | Ratio | Source |
| --- | --- | --- |
| Standard text and visual elements | 4.5:1 | XAG 102, primary |
| Large text and elements: 52 px console, 36 px PC at 1080p | 3:1 | XAG 102, primary |
| Text on disabled elements | 3:1 | XAG 102, primary |
| High-contrast mode, all UI | 7:1 | XAG 102, primary |
| Text over gameplay | Hold the ratio at the worst spot of the brightest and darkest level | Convention |

WCAG exempts disabled controls. XAG does not, and players do need to read why something is locked.

## Lines and subtitles

The paragraph rows are for blocks of more than two lines, where the player cannot change the spacing.
XAG counts line width without spaces at 100% text scale, and spacing from the top of one line's tall
letters to the top of the next.

| Rule | Value | Source |
| --- | --- | --- |
| Paragraph line width | At most 80 characters, 40 for CJK | XAG 101, primary |
| Paragraph line spacing | At least 1.5 | XAG 101, primary |
| Subtitles | At most 40 characters a line, two lines at a time, three in exceptional cases | XAG 104, primary |

## Safe area

| Context | Value | Source |
| --- | --- | --- |
| TV | Keep essentials out of the outer 5% of each edge | Microsoft TV design guidance, primary |
| Phones | Use the system safe-area insets; do not hard-code | Convention |
| Ultrawide | Keep the HUD inside a 16:9 region or offer a HUD-width setting | Convention |

## Targets

| Rule | Value | Source |
| --- | --- | --- |
| WCAG 2.2 AA minimum | 24x24 CSS px, with exceptions for spacing, inline links, and others | WCAG 2.5.8 |
| Apple, iOS | 44x44 pt default, 28x28 pt minimum | Apple HIG, primary |
| Apple, tvOS | 66x66 pt default, 56x56 pt minimum | Apple HIG, primary |
| Android | 48x48 dp with 8 dp between | Google |
| Reach | Main actions in the lower corners in landscape | Convention |

## Controller and handheld programmes

- **Steam Deck Verified:** all content usable with the default controller layout; glyphs match the
  device in use; no mouse or keyboard glyphs unless they are the active input; text entry opens an
  on-screen keyboard or works with a controller alone.
- **Steam Machine:** controller and glyph rules apply; Valve does no display test because screen and
  distance vary. Use the TV column anyway: it is a living-room device.
- **Xbox handheld programme:** the same ideas, plus playable without changing any setting first.

## Text expansion

| English length | Up to 10 | 11–20 | 21–30 | 31–50 | 51–70 | Over 70 |
| --- | --- | --- | --- | --- | --- | --- |
| Average translated length | 200–300% | 180–200% | 160–180% | 140–160% | 131–140% | 130% |

From a W3C article citing IBM, for English into European languages. These are averages: single words
go further, and under about 50 characters even the average passes a flat 40% budget.

## Sweep sizes

1920x1080; 1280x800 or 1280x720; one ultrawide (2560x1080); one 4:3 or 16:10 if the platform
allows it; for mobile, one tall phone (1080x2340). Add 150% and 200% text if the game scales it.

## Audit presets

| `--platform` | Viewport | Font-size floor | Safe inset | Target | Initial focus |
| --- | --- | --- | --- | --- | --- |
| `tv` | 1920x1080 | 26 px, scales with height | 5% | — | required |
| `desktop` | 1920x1080 | 18 px, scales with height | — | — | — |
| `handheld` | 1280x800 | 12 px, warns under 16 px, at 720 and 800 lines; 19 and 24 px at 1080. Other heights scale from the nearest | — | — | required |
| `mobile` | 390x844 | 11 px, warns under 17 px | 4% | 44 px | — |

`audit` sees CSS font size, so the handheld numbers are raised by about a third to stand in for the
9 and 12 px character heights (14 and 18 at 1080). Fonts differ, so near a floor measure the
rendered text. For the
same reason its large-text sizes are an approximation. These are this tool's defaults, not platform rules. Override with
`--min-text`, `--safe-area`, `--min-target`, and `--viewport`.

## Sources

- XAG 101 text display: https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-101-text-display
- XAG 102 contrast: https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-102-contrast
- XAG 104 subtitles: https://docs.xbox.com/build/game-principles/accessibility/xag-deep-dives/xag-104-subtitles-captions
- Xbox handheld guidelines: https://docs.xbox.com/build/gdk-and-engines/handheld/handheld-guidelines-and-testcases
- Steam Deck and Steam Machine: https://partner.steamgames.com/doc/steamdeck/compat
- Microsoft, designing for TV: https://learn.microsoft.com/en-us/windows/apps/design/devices/designing-for-tv
- Apple, designing for games: https://developer.apple.com/design/human-interface-guidelines/designing-for-games
- Android touch targets: https://support.google.com/accessibility/android/answer/7101858
- WCAG 2.2: https://www.w3.org/TR/WCAG22/
- Text expansion: https://www.w3.org/International/articles/article-text-size
