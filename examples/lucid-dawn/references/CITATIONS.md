# Reference citations

The design studied screens from **[interfaceingame.com](https://interfaceingame.com)** per-game pages,
collected with this repo's `ui-ref` CLI. The screenshots belong to the original games and their
publishers, so they are not in this repository; the design names each one and links to its page.

## Sources (interfaceingame.com per-game pages)
- Hades — https://interfaceingame.com/games/hades/
- Risk of Rain 2 — https://interfaceingame.com/games/risk-of-rain-2/
- Honkai: Star Rail — https://interfaceingame.com/games/honkai-star-rail/
- Slay the Spire — https://interfaceingame.com/games/slay-the-spire/
- Returnal — https://interfaceingame.com/games/returnal/
- Hollow Knight — https://interfaceingame.com/games/hollow-knight/
- Moonlighter — https://interfaceingame.com/games/moonlighter/
- Destiny 2 — https://interfaceingame.com/games/destiny-2/

## Collect your own study copies
```bash
# ui_research/urls.txt = the per-game URLs above
ui-ref collect --browser --site interfaceingame --scroll 8 --download-gallery-assets --download-asset-limit 10
ui-ref scan-local
# then sort them by screen type, and keep them out of version control
```

Direct survivor-like titles (Vampire Survivors / Brotato / 20 Minutes Till Dawn / Soulstone
Survivors) are not on interfaceingame; their patterns are described in words in the design (Appendix B-2).
