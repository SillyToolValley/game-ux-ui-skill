# Text and localisation

Contents: [Room for text](#room-for-text) · [Fixing overflow](#fixing-overflow) ·
[What to test](#what-to-test) · [CJK and fonts](#cjk-and-fonts) · [Words on the screen](#words-on-the-screen)

## Room for text

Average length of European translations compared with the English source (W3C article citing IBM;
full source in `platform-numbers.md`):

| English length | Up to 10 | 11–20 | 21–30 | 31–50 | 51–70 | Over 70 |
| --- | --- | --- | --- | --- | --- | --- |
| Translated | 200–300% | 180–200% | 160–180% | 140–160% | 131–140% | 130% |

Most game labels are in the first two columns, so a flat 30–40% allowance is too small exactly
where games need it. The table does not cover other source languages. Going from Korean to
English in one game, titles reached 555 px in a box drawn for 250 px.

Layouts that survive: icon above a full-width label instead of beside it; a value under its label
instead of at the end of the same line; one flexible column per row; tabs that share the full
width.

`ui-ref audit build.html --stress-text` lengthens each visible piece of text
of two letters or more to the **low** end of this table and
reports text that leaves a box it was inside before. A label that runs into its neighbour inside one
wide row is not reported, so look at the lengthened screen too. It skips numbers and anything marked
`translate="no"`, which suits names, logos, and codes. A pass is a first check, not a translation.

## Fixing overflow

In this order:

1. Give the box more room. It is often the drawing, not the text.
2. Allow bounded auto-fit, with a minimum size at or above the platform floor.
3. Ask for a shorter translation.

On one room screen, steps 1 and 2 cut breaks from 17 to 2 in Spanish, 14 to 1 in French, 14 to 1 in
Portuguese, 9 to 2 in German, and 6 to 0 in Russian. Shorter wording cleared the rest. Starting at
step 3 buys terse, odd translations and leaves the box broken.

## What to test

- All shipped languages on every finished screen, before showing it to anyone.
- Quick set while iterating, from the languages the game has: German, Russian, French or Spanish,
  Japanese, and the source.
- Overflow flags miss things. Also look for ellipses, breaks inside a word, a line pushed below the
  box, and text shrunk under the floor.
- Combine the longest language with the **largest dynamic value**: the highest reachable score, a
  ten-hour timer, a full-length player name.
- Repeat at the smallest supported resolution and aspect ratio.

## CJK and fonts

- Korean should break at spaces, not between syllables. In TextMesh Pro this is a setting (modern
  Hangul line breaking), not something to fix with manual breaks. Keep a button glyph and its word
  together with a no-break span.
- Scan every string against every font for missing glyphs, including dashes, ellipses, œ, and
  typographic quotes. In a ten-language scan the only failures were em dashes.
- Outlines and synthetic bold close up in dense CJK glyphs. Judge at native size.
- Leave more line height than Latin needs.

## Words on the screen

- Use one name for each thing everywhere. Keep the names in one glossary file.
- Do not repeat in a heading what the highlighted item or the character already shows.
- An unavailable control says why ("Clear P9 to unlock"), in the control's own place. "Empty" and
  "Closed" need a word or a lock, not a question mark.
- Buttons name the result: "Buy", "Leave room". Keep the game's voice for flavour and plain words
  for anything that costs something.
