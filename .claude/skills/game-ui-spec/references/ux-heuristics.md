# UX heuristics for game screens

A checklist for deciding what the UI should do. It is for your reasoning, not the reader's
vocabulary: the document goes to a mixed team (design, art, engineering, production), and text full
of "Hodent / Nielsen #1 / diegetic / juice budget / GWT" is unusable to the people who build from it.

**Output style.** Write each UX claim as a plain sentence in the document's language: the decision
and why. Good: "Enemy and friendly bullets differ in both color and shape, so color-blind players
can tell them apart." Bad: "P6 no color-only (Nielsen #1; Beyond the HUD: meta)". To record your
grounding, list the frameworks once in a short methodology appendix, not per claim or per cell.

The base is Celia Hodent's *The Gamer's Brain* (game-specific depth) plus Nielsen's 10 heuristics
(general breadth). Cover usability first (can the player operate it), then engage-ability (will they
keep playing). A UX section needs both.

## Contents

- [Part 1: usability](#part-1-usability) (items 1-7)
- [Part 2: engage-ability](#part-2-engage-ability) (items 8-10)
- [Part 3: cross-cutting](#part-3-cross-cutting) (items 11-13)
- [Writing the UX rationale section](#writing-the-ux-rationale-section)
- [Methodology table](#methodology-table)

## Part 1: usability

1. **Signs & Feedback** (Hodent; Nielsen #1 visibility of status).
   For *every* player action and state change, specify the feedback = visual + audio +
   haptic where relevant. State explicitly: **no action occurs without feedback.** Cover
   hit confirmation, damage taken, pickup, level-up, cooldown ready, threshold reached.

2. **Clarity / visual hierarchy** (Hodent; Nielsen #1).
   Define a hierarchy ranking — default for action games: **player avatar > immediate
   threats > pickups > ambient.** Specify contrast, font legibility, minimum sizes, and
   **reserve a dedicated color/brightness band for the player character** so it's never
   lost in the crowd.

3. **Form follows function** (Hodent).
   Interactive objects, enemies, and pickups communicate their role through
   **silhouette / shape / color before any text.** Affordances readable at a glance.

4. **Consistency & standards** (Hodent; Nielsen #4).
   Lock controls, iconography, menu navigation, and world rules to be internally
   consistent and to follow genre/platform convention. **Flag and justify any deliberate
   deviation.**

5. **Minimize workload & errors** (Hodent; Nielsen #3/#5/#6/#9).
   Confirmation on irreversible actions; undo / exit / pause always reachable;
   **recognition over recall** (context-sensitive button prompts, not memorized combos);
   plain-language error messages stating **problem + solution** ("Not enough keys. Defeat the boss
   to open the seal.").

6. **HUD type per element** (Fagerholt & Lorentzon, *Beyond the HUD*).
   For each HUD element, classify it **diegetic / meta / spatial / non-diegetic** and
   justify against the immersion-vs-readability tradeoff. (Diegetic = in world+fiction;
   Meta = fiction status w/o world object e.g. screen-edge damage vignette; Spatial = in
   3D space but not fiction e.g. floating waypoint; Non-diegetic = classic 2D overlay.)

7. **Readability under chaos**, required for bullet-heaven, survivor-like, and heavy-VFX games.
   (Swink *Game Feel*; Jonasson & Purho "Juice it or Lose it".)
   Define rules that guarantee the player can **always** parse: their character, incoming
   threats, **damage direction**, and pickups — even with hundreds of entities on screen.
   Require: telegraphs for dangerous attacks; elite/boss visual distinction; projectile
   contrast; layering/transparency rules; and a **cap on simultaneous screenshake/flash**
   so juice never buries critical signal.

## Part 2: engage-ability

8. **Juice / game feel + a juice budget** (Swink; Jonasson & Purho).
   Specify the feedback stack for core actions (hit-stop, screenshake, particles,
   squash/stretch, flashes, sound) **and a juice budget** so feedback scales with stakes
   without becoming noise. Tie it to the input→perception loop.

9. **Motivation & flow** (Hodent engage-ability).
   Address intrinsic motivation (competence / autonomy / relatedness) + the reward
   structure + a **flow curve** matching challenge to growing skill (no boredom, no
   anxiety). State the core loop and what makes minute-to-minute play satisfying.

10. **Emotion** (Hodent).
    Intended emotional beats; how presence / surprise / meaning are produced and
    reinforced through feedback and pacing.

## Part 3: cross-cutting

11. **Onboarding / FTUE & information layering** (Hodent GDC 2016; working-memory model).
    A sequenced first-session plan: which mechanics are taught, in what priority order, at
    what depth, via **teach-by-doing**, introduced **just-in-time**. Never overload one
    cognitive channel (don't force reading during a hard visuospatial task); don't fire
    many new inputs at once. (Phonological loop vs visuospatial sketchpad are separate,
    limited channels.)

12. **Accessibility** (Xbox XAG / IGDA GASIG Top Ten / Game Accessibility Guidelines).
    Never convey info by **color alone** — pair color with icon/shape/pattern; support
    deuteranopia/protanopia/tritanopia. Adjustable text size with adequate contrast;
    subtitles with speaker labels (~≤38 chars/line) + separate captions for non-speech
    audio. **Input & difficulty:** full remapping, sensitivity/invert/hold-vs-toggle,
    separate volume sliders (music/SFX/dialogue), broad difficulty **and** speed range,
    reduce-flashing / reduce-screenshake / photosensitivity toggles.

13. **Peer-reviewed game heuristics** (Pinelle CHI 2008; Desurvire PLAY/HEP).
    Pre-empt concrete failure modes: bad camera/FOV, unresponsive/unremappable controls,
    unskippable repeated content, hidden game status, micromanagement. Use PLAY to push
    beyond "usable" into fun/immersive (Game Play, Tutorial, Strategy/Challenge,
    Immersion, Coolness).

## Writing the UX rationale section

Use the 13 items as a private checklist, then write the section in plain language under these
themes:

- **Readable at a glance**: what the player must see instantly, visual priority, and how key
  information survives many enemies and projectiles.
- **Control and error prevention**: clear prompts, confirm/cancel, plain error messages.
- **Fun and feel**: feedback on key actions, kept from becoming noise.
- **First play vs repeat play**: teach a little at a time; stay fast for veterans.
- **Accessibility**: no color-only meaning, subtitles, screen-shake toggle, remapping.

Each point is a decision and its reason. Close with "What to watch on this screen": the top 3-5
risks and their mitigations, tied to the game's risk register by description. If an item does not
apply, say why instead of padding.

---

## Methodology table

For your reasoning and the optional appendix, not for the document body.

| Framework | Use it for | Cite as |
| --- | --- | --- |
| **Celia Hodent — *The Gamer's Brain*** (CRC Press, 2017) | The base of every UX review: Usability pillars (Signs & Feedback, Clarity, Form-follows-function, Consistency, Minimize Workload, Error Prevention) + Engage-ability (Motivation, Emotion, Game Flow) | "Hodent, *The Gamer's Brain*, <pillar>" |
| **Nielsen's 10 Usability Heuristics for games** (NN/g) | Trusted HCI vocabulary for menu/HUD/settings flows | "Nielsen #\<n\>" |
| **Pinelle game usability heuristics** (CHI 2008) | Concrete failure modes (camera/FOV, unresponsive/unremappable controls, unskippable content, hidden status, micromanagement) | "Pinelle et al. 2008, #\<item\>" |
| **Desurvire PLAY / HEP** (HCII 2009 / CHI 2004) | Beyond usable → fun/immersive (Game Play, Tutorial, Strategy/Challenge, Immersion, Coolness) | "Desurvire PLAY: <category>" |
| **Fagerholt & Lorentzon, *Beyond the HUD*** (Chalmers, 2009) | Classifying each HUD element diegetic / non-diegetic / spatial / meta | "Beyond the HUD: <type>" |
| **Swink *Game Feel* (2008); Jonasson & Purho "Juice it or Lose it" (2012)** | Juice/feel stack + juice budget + readability-under-chaos | "Swink, *Game Feel*"; "Juice it or Lose it" |
| **Xbox XAG; IGDA GASIG Top Ten; Game Accessibility Guidelines** | Accessibility block (color-independence, text/contrast, subtitles, remapping, difficulty/speed, flashing/screenshake) | "Xbox XAG"; "IGDA GASIG"; "gameaccessibilityguidelines.com" |

**Default backbone:** Hodent (depth) + Nielsen (breadth). Reach for Pinelle/PLAY when
academic/portfolio credibility matters; *Beyond the HUD* whenever classifying a HUD element;
Swink/Juice + accessibility guidelines for every action-game screen.
