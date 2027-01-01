# Checking UI in the running game

Contents: [Capture](#capture) · [Judging a capture](#judging-a-capture) ·
[State over time](#state-over-time) · [Input](#input) · [Never strand the player](#never-strand-the-player) ·
[Evidence sheet](#evidence-sheet)

`ui-ref audit` reads HTML only. An engine build has to be checked from captures and from probes
inside the game.

## Capture

Capture the running game after the screen has really opened. An edit-mode prefab or scene has not
run its layout, data, or portraits; one set of prefab captures was rejected as "layout and sizes
all broken" when the screens themselves were fine, and re-shooting in play found two real defects.

| Engine | Includes the UI | Trap |
| --- | --- | --- |
| Unity | `ScreenCapture.CaptureScreenshot` or `CaptureScreenshotAsTexture` at end of frame | Rendering a camera to a texture leaves out Screen Space - Overlay canvases |
| Godot | `get_viewport().get_texture().get_image()` after `await RenderingServer.frame_post_draw` | Reading before the frame is drawn returns an old or empty image |
| Unreal | `Shot showui`, or `FScreenshotRequest::RequestScreenshot` with `bShowUI` set | A plain high-resolution shot can leave UMG out |
| Any, via an MCP bridge | Whatever captures the game view, not a scene camera | Check that UI is in the image before judging it |

- Wait for the opening animation, async portraits, and font loading. Discard the first frame.
- Shoot at shipping resolutions and at the quality level the build boots with.
- Build the state the way the game does. A screen opened by a test script with missing inputs shows
  faults the game does not have.
- If a test changed the language, resolution, time scale, or save data, put it back.

## Judging a capture

- Judge contrast and small text on **native-size crops or pixel values**. Text called unreadable on
  a shrunken contact sheet twice measured 15:1 and 8:1.
- `ui-ref measure capture.png --box x,y,w,h --platform handheld` (or `desktop`, `tv`) reports text height in pixels, contrast against the
  main background colour, and an estimate for the worst spot from the pixels around the letters. A
  flat picture does not hold what is behind a letter, and stray pixels are skipped, so a pass over
  a busy scene is not proof: on made-up backgrounds it missed about one low-contrast case in eight, all
  small highlights behind the letters. Act on a fail; look at a pass. Text under 16 px can read lower than it is. Give it the whole
  screen, not a crop: the height floor depends on the screen height (`--capture-height` for a crop). Box one
  line in one colour and size; lettering filled with a gradient cannot be measured. Keep a few pixels around it: in "LEVEL 12" with a grey number, the
  number needs its own box. It cannot see a mix: a tiny "1" after a big "100" passes at the size of
  the big one. Without `--platform` the height is reported and not judged. If one line
  is refused because its letters have separate parts, such as an accent or 목, add `--single-line`. Look at the two colours it prints: an outline, a
  glow, or a busy scene can make it pick the wrong one. For outlined text give the fill with `--text`; the
  outline is then counted. An outline thinner than about 2 px blends into the scene where it falls between
  pixels, so the number reads lower than the eye does: zoom in before acting on that fail. `--versus x,y,w,h` compares two areas in greyscale.
- Check "which one is me?" in greyscale against the real floor. A yellow self-marker measured 185
  out of 255 on a wooden floor at 184: gone. A dark edge and a different ring shape per team fixed
  it.
- Check HUD text over the brightest and the darkest level. A plate that works on one can vanish on
  the other.
- Zoom in on one card or button before reporting: corners that do not match the plate beneath,
  uneven gaps, an edge that shows through.

For one label or timer that is hard to read, this is the whole job: capture it as it is, measure it
over the brightest and the darkest place it appears, change it, and measure the same places again
at zero and at its longest value.

## State over time

A still cannot show flicker. One screen looked right in every capture while its buttons were
switched off and on every frame: 90 lost hovers in 90 frames.

- Hold the pointer on a control, and separately hold focus, for about 90 frames. Log
  interactable, tint, and focus each frame. Expect no change.
- Refresh the data while hovering and while focused. Neither should be lost.
- Open and close the screen five times. Nothing doubles, drifts, or stays dimmed.

## Input

- Click by screen coordinate through the engine's real event path. Calling the click handler
  directly passes on a button that is disabled, covered, or not a raycast target.
- Test what a full-screen dim does. It usually blocks the pointer only; pad and keyboard still
  reach what is behind it unless navigation is trapped.
- After every rebuild of a list or grid, walk focus from the first item and assert that every
  control is reachable. Automatic navigation quietly overwrites hand-set links.
- A focused text field often swallows navigation, submit, and cancel. Check that a pad can leave it.
- One press does one thing. If confirm skips an animation, that same press must not also accept
  what appears underneath.
- Switch devices mid-screen. Prompts follow the last device used and focus reappears for the pad.
- For something that opens with a pad, check that something has focus on the first frame.

## Never strand the player

- Closing a screen always brings back the one beneath. Let each screen enforce its own visibility
  (nothing covers me, so I show) instead of trusting a callback from whoever covered it.
- An exception while opening a screen must not leave a half-built screen or a hidden hub. Catch it
  where screens open, return to the previous one, and show a message that can be closed.
- Clear busy flags on failure too, or one dropped request kills the button for the session.
- A failed save keeps the player's draft and the screen open.

## Evidence sheet

One image per screen: concept or anchor, before, after, as far as they exist. Then the stressed states, up to three
of the longest languages the game ships, and two contrasting levels if the screen sits over the game. Under it, two lists: what was checked and how, and
what was not checked. Do not let "compiles" or "the probe passed" stand in for either.
