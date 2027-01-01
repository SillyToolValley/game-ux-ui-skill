# Unity uGUI and TextMesh Pro

Contents: [Who owns the look](#who-owns-the-look) · [Scaling](#scaling) ·
[Colour and alpha](#colour-and-alpha) · [TextMesh Pro](#textmesh-pro) ·
[Shaders and textures](#shaders-and-textures) · [Navigation and lifetime](#navigation-and-lifetime) ·
[Editing prefabs by script](#editing-prefabs-by-script)

Traps met while shipping one Unity 6 game with uGUI. Behaviour can change between versions:
confirm on yours before relying on a row. For choosing between uGUI and UI Toolkit, read Unity's
comparison page for your editor version; support differs a lot between releases.

## Who owns the look

- The prefab owns layout, sprites, fonts, and colours. Code sets text, listeners, and named
  states. When code also restyles at runtime, prefab edits seem to do nothing, or two looks fight.
- State styles are materials or components referenced by name, not colours typed in scripts.
- Wire references with serialized fields and fail loudly in `Awake` if one is missing. Finding
  nodes by name breaks silently when someone renames them.
- Recreating a component gives it a new file ID and quietly clears references to it. After
  bulk edits, look for references that had a value before and are null now.

## Scaling

- `CanvasScaler` with Match at 0.5 crops a layout that fills the whole reference frame at a fixed
  size. On 800x360 with a 1920x1080 reference such a screen came out 12% too tall. Match height on
  screens wider than the reference and width on narrower ones. A layout anchored to the edges
  that can give way in the middle works with 0.5 too.
- Convert text floors into canvas units. A 1920-wide canvas on a 1280-wide handheld scales by 0.667,
  so an 18 pt label had characters 8.1 px tall. With that font, 9 px needed 20 pt and 12 px needed
  27 pt. Measure your own font once with `ui-ref measure` and write the two numbers down.
- Reset leftover group scales to 1 before laying out. A 0.82 parent makes every number wrong.
- Pivots are often at a corner, so scaling animations swing. Compensate to the centre.

## Colour and alpha

UI blended in **linear** colour space makes dark overlays look weaker than their alpha.
Measured over white: black at 0.72 left 144 of 255, and 0.85 left 108.

| To look like this black alpha in an image editor | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 |
| --- | --- | --- | --- | --- | --- |
| Use this alpha in linear space, over white | 0.68 | 0.79 | 0.87 | 0.93 | 0.97 |

Computed from the sRGB curve as `1 - toLinear(1 - a)`; it is exact over white only. Darker
backgrounds need less, so check on the real scene. Light plates need little or no correction.

- `Button` disabled tint multiplies the sprite: a green key with dark ink fell to 1.96:1. Swap to a
  disabled face instead.
- Setting a label to dark on a light plate has to happen in the same place that sets the plate.

## TextMesh Pro

- **Legacy Text to TMP thins bold labels.** Legacy synthetic bold had about 1.43 times the ink of
  regular. Raise the font's bold weight, set bold spacing to 0 to keep widths, and compare ink on
  rendered text.
- **Outlines grow inward too.** Set face dilate to half the outline width or outlined labels look
  thinner than plain ones.
- **Changing `font` resets the material.** A game that swaps fonts per language loses every outline
  on the swapped ones, silently: here only Korean still had them. After the swap, put back a copy of
  the authored material with the new font's atlas, size and gradient scale. Check a capture in a second language.
- **An outline needs its keyword** (`OUTLINE_ON`), not only a width in the material. With it off
  the inspector shows a width and the screen shows nothing.
- **Outline width is a share of the letter size.** The material that suits a 48 timer gives under 1 px
  at 22. Use a second, thicker material for small labels, and look at dense scripts for filled gaps.
- **An outline material saved outside the font asset** can keep a stale atlas after the font is
  re-imported in the editor. The sign is that only some characters vanish. Reassign the atlas.
- **Bold plus ellipsis:** some versions look for the ellipsis only in the bold face and fall back to
  truncation. Check that a long bold label really shows one.
- **Dynamic font assets change while you play** and can be saved by the next asset refresh. Check
  version control after a capture session.
- Setting a TMP property to the value it already has does nothing. Old code that "removed the
  outline" may never have done so, and copying it into a prefab changes the look.

## Shaders and textures

- Canvas batching transforms the tangent and normal by the node's scale. Shape data packed there
  shifted colours under a scaled parent; divide by the canvas-relative scale or use a UV channel.
- Import UI textures near display size with both sides a multiple of 4. One atlas that was not fell
  back to uncompressed at 25.8 MB.
- `Sliced` images whose borders fill the sprite crush their corners. Draw stars, ticks, and round
  slots as Simple with preserved aspect.
- A vertex tint also colours sprites inside text. Recolour the words, not the whole label, when a
  line contains button glyphs.

## Navigation and lifetime

- A focused `InputField` can consume the event so that move, submit, and cancel all stop. Read the
  pad's cancel button directly to leave it, and raise the platform's keyboard where there is one.
- `Destroy` runs at the end of the frame. A screen that restores borrowed state in `OnDestroy` does
  it after its close callback and overwrites what the callback set. Restore first, then notify.
- Hide a canvas by disabling the `Canvas` component when something else must still find the object.
- `GetComponentsInChildren` skips inactive nodes by default. A probe that only checks an active root
  passes on an empty popup; check the content node.

## Editing prefabs by script

- Re-read the saved file. Apply calls have returned success while dropping `RectTransform` changes
  on existing nodes or refusing to save because of a missing script.
- New nodes can arrive with scale 0, and a sprite assigned by texture path can become null. Neither
  raises an error.
- Run every conversion script twice and compare. Sibling order is what usually changes.
- Saving through some editor paths rewrites unrelated values such as the scaler's match. Read the
  diff.
