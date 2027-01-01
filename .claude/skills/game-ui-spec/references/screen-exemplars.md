# Screen exemplars

Known game screens and the pattern each one shows. When a wireframe follows one, name it in the UX
rationale (e.g. "timer top-center, as in Vampire Survivors").

> Scope: these exemplars lean towards roguelite and survivor-like games. For other genres use
> them as an example of the level of specificity wanted, not as patterns to transplant. In the
> anchor loop of the `game-ux-ui-design` skill they are candidate hero anchors, one per screen.

## Contents

- [Reference galleries](#reference-galleries)
- [Exemplars by screen](#exemplars-by-screen): HUD, level-up, character select, results, boss, pause
- [Conventions for all screens](#conventions-for-all-screens)
- [The top-center slot](#the-top-center-slot)
- [Deviating from an exemplar](#deviating-from-an-exemplar)
- [Two lessons](#two-lessons)
- [Sources](#sources)

## Reference galleries

Use galleries to discover which game does a screen best, then capture that screen yourself.
Game UI Database disallows AI agents and AI training in its robots.txt: do not fetch or
harvest it. See `finding-anchors.md` in the `game-ux-ui-design` skill.

---

## Exemplars by screen

### In-run HUD
- **Exemplars:** Vampire Survivors (baseline), Dead Cells (readability under chaos, 4-slot
  loadout), Halls of Torment (ARPG/Diablo variant with stats panel).
- **Pattern:** survival **timer top-center** (the core stake); **XP bar = thin full-width strip across the very top**; health on/near the
  player; ability/weapon icons + cooldowns **clustered in one corner**; minimal chrome so
  the HUD never competes with projectiles/telegraphs.

### Level-up / item-pick modal
- **Exemplars:** Vampire Survivors (**pause** + 3–4 cards), Hades boon UI (choice-clarity
  gold standard).
- **Pattern:** **pause the game on level-up** (removes time pressure + visual strain); 3–4
  choice cards; **distinct icon family per source/type** + color/border for rarity AND for
  permanent-vs-run (Hades gold vs blue laurels); concise stat deltas so a card reads in
  **<1s**; **let the player review their current build and synergies while
  choosing** (the gap 20 Minutes Till Dawn modders fix); reward feedback on confirm (gem animation +
  brief i-frames, as in VS).

### Character select
- **Exemplars:** VS / Brotato roster grids; Halls of Torment (stat-rich).
- **Pattern:** portrait grid; per character show starting weapon/passive + key stat mods +
  unlock state; clear locked/unlocked affordance; scannable so playstyle reads at a glance.

### Results / summary
- **Exemplars:** Brotato win/loss recap, Hades run recap.
- **Pattern:** **partition** into (a) final build (weapons + passives — RoR2 scaling-icon
  idea) and (b) run stats (time, level, kills, damage, currency); surface unlocks/meta
  progression; **don't cramp either** (the Brotato community pain point).

### Boss HUD variant
- **Exemplars:** LoL Swarm behavior; boss bars in action roguelites.
- **Pattern:** long horizontal bar at the **top, taking over the top-center timer slot during
  the fight**; show the boss **name**; **segment** the bar to telegraph phases; optional
  green→yellow→red shift.

### Pause / inventory
- **Exemplars:** **Risk of Rain 2** scaling item bar (best for many stacked upgrades), Dead
  Cells loadout, Halls of Torment stats panel.
- **Pattern:** single item strip where icons **scale down** as the collection grows so the
  full build stays visible; **stack** identical items with a count; color-code rarity
  (white→green→blue→purple→orange); on pause expose a full stats/build panel + per-item
  inspection.

---

## Conventions for all screens

1. **Minimal clutter:** only show what the player checks often; **group by when/why it's
   read** (the Hades grouping principle).
2. **Horizontal bars read faster than vertical bubbles** — prefer horizontal HP/XP.
3. **Readability / telegraph first:** HUD + pickups stay legible amid bullet-heaven chaos;
   use universally-understood codes (timer, damage numbers, glowing XP gems).
4. **Repurpose the top-center slot contextually:** timer normally → boss HP in boss fights
   → countdown on selection screens (the LoL Swarm pattern).

## The top-center slot

The takeover pattern is one screen region shared over time: the boss bar occupies the same region
the timer did. If your timer is in a corner, you are not using this pattern, so either center the
timer or drop the claim. A wireframe with the clock top-left and text promising "boss HP takes over
the top-center timer" contradicts itself. Check the render: the timer (default) and the boss bar
(boss state) share one x-band.

## Deviating from an exemplar

If the GDD or the fiction calls for a different placement (HP in a corner instead of near the
player, a clock in the world instead of a top-center timer), say that it is deliberate, name the
convention you follow instead, and say how you keep what the original pattern protected. Example: if
the timer stays in a corner during a boss fight, keep it visible or inset it into the boss bar.
Unexplained deviations read as mistakes.

## Two lessons

- Results screens separate the build from the stats (Brotato).
- The level-up screen lets players review their current build and synergies while choosing
  (20 Minutes Till Dawn).

## Sources
- gameuidatabase.com · creativebloq "Game UI Database 2.0" · interfaceingame.com
- jboger.substack.com "The secret sauce of Vampire Survivors" · vampire.survivors.wiki "Level up"
- LoL Swarm (leagueoflegends.fandom.com) · Hades HUD redesign (medium @bramhadalvi)
- RoR2 inventory (blog.rwittmann.com) · Halls of Torment review (rogueliker.com)
- Dead Cells (kokutech flow-state) · Brotato & 20MTD (Steam community)
