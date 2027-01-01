# Wireframe and parts

Contents: [Wireframe](#wireframe) · [Parts](#parts) · [Composing](#composing)

Layout and look are two decisions. Made together, a good-looking panel hides that the screen is in
the wrong order, and moving it later means redoing the art.

## Wireframe

One image per screen, as SVG or HTML, at the resolution the game is designed for.

- **Boxes at real size.** Take proportions from the reference's measurements, not from habit. A
  button drawn at 60 px is a decision about a 60 px button.
- **Real words and worst values.** The longest name, the largest number, a full list and an empty one.
  "Lorem ipsum" hides the problem the wireframe is there to find.
- **Number every element**, and write one line for each beside the picture: what it does, what
  opens it, what it shows when it has nothing to show.
- **Mark the one main action** and where a gamepad's focus starts and goes next.
- **Draw the second shape only if it differs.** For another aspect ratio, show what stretches and
  what stays. A separate layout is the last resort.
- Use the game's flat colours if they are settled, grey if not. No texture, no shading.

Before going on, ask of each box: is it needed here, must it always be visible, does another
element already say it? Remove first.

Example, from a character colour screen. The reference was the colour screen of another party game.
Kept: a large character on a stand at the left, one panel of choices at the right, tabs on top,
different marks for "worn" and "highlighted". Left out: colours sold as fixed pairs, because here each
body part has its own. The wireframe had 14 numbered elements, and the finished screen kept its
layout.

## Parts

List the parts the wireframes use, then make each once. Most games need fewer than 25: main,
secondary, positive, and destructive buttons; tabs, switch, checkbox, slider, input; panel,
header strip, recessed field, list row, card, dialog; badge, lock, gauge; icon buttons.

- **Every state on the same sheet:** normal, hover or focus, pressed, selected, disabled.
- **One set of numbers** for corner radius, edge weight, and press depth, named and shared.
- **Shapes that stretch.** Panels and buttons come from a 9-slice sprite, a shader, or CSS, so one part
  fits every size. Check the smallest and largest size used. A picture of a button with its
  label baked in cannot be translated or resized.
- **Icons are one family:** same view, line weight, corner style, and padding. If the game has
  icons, trace or recolour those before drawing new ones.
- **Use the game's own pictures** for logos, maps, portraits, and items. An image model redraws them wrong.
- **Generated art is a source, not a part.** Cut it, clean the edges, remove baked text and light,
  and check it at shipping size. If that takes longer than drawing the shape, draw the shape.
- **Measure the text on every face** it will sit on, in every state, before any screen uses it.
- Name files by role (`button_main_pressed`), not by colour or screen.

Make only parts that a wireframe uses. One project finished a pack of 101 assets before any screen
used it, and the look changed afterwards.

In an engine, build the sheet as a real scene or prefab. It shows how the parts render with the
game's own fonts and shaders, and becomes the test page for later changes. See "Parts bench" in
`overhaul.md`.

## Composing

1. Put the wireframe under the screen, or beside it, and place parts on its boxes.
2. Give every element the part that has its job. If no part fits, add one to the sheet first, then use it. A
   one-off on a screen becomes a second style.
3. Replace sample content with live data, and go through the states.
4. Lay the capture over the wireframe. Explain each difference, or fix it. Update the wireframe when
   the change was right.
