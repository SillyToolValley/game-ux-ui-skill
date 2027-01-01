# Evidence, tests and limits

Where the advice in this skill comes from, how it was tried, and what is not known.

**One real game, still in development.** Grenade Party's UI changed direction several times between August and
December 2026 before one overhaul held. The failed attempts are listed in
[`overhaul.md`](../.claude/skills/game-ux-ui-design/references/overhaul.md): rejected sprite swaps, a
specification that disagreed with its own concept art, and an asset pack finished before any screen
used it. This is one team's experience, not a study.

**Platform documents.** Text, contrast, and touch numbers were re-read at the source on 2027-01-01
and are linked in
[`platform-numbers.md`](../.claude/skills/game-ux-ui-design/references/platform-numbers.md).

**Research**, with its limits:

- A visual critic helps most in the first round, and keeping the best round beats keeping the last
  ([2604.05839](https://arxiv.org/abs/2604.05839)).
- Models report faults on clean screens ([2611.10234](https://arxiv.org/abs/2611.10234)), so the
  critique has no quota.
- Compact skills helped agents far more than exhaustive ones, on a small sample of the latter
  ([2602.12670](https://arxiv.org/abs/2602.12670)), so the specification pipeline is now a separate
  skill.
- We found no controlled test showing that a reference screenshot improves generated game UI. The
  anchor loop is practice, not proof.

**Other skills**, for ideas: Anthropic's `frontend-design` and `skill-creator`,
[impeccable](https://github.com/pbakaus/impeccable),
[hallmark](https://github.com/Nutlope/hallmark),
[emilkowalski/skills](https://github.com/emilkowalski/skills),
[taste-skill](https://github.com/Leonxlnx/taste-skill),
[Unity's skills](https://github.com/Unity-Technologies/skills), and
[Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios). No text was copied.

## One small blind test

Same task, one build each: rebuild an old lobby in the look of a finished screen. Claude Opus agents
built them; fresh agents judged shuffled screenshots without knowing which was which.

| Round | Result |
| --- | --- |
| First 0.6 draft, 0.5, no skill | 0.5 first with both judges, by a small margin. 0.6 tied with no skill |
| Revised 0.6, 0.5, no skill | One judge put 0.6 first, the other 0.5 |
| The same three, judged by a GPT model | 0.6 first, no skill second, 0.5 last |

The first draft no longer told the agent to compare its work with the finished screen; 0.6 now does.
All builds were close: a good finished screen to copy from did most of the work. This is too small to
prove anything, and it does not test the engine checks or a full overhaul.
The wording was edited further afterwards and not tested again.

The lobby in the README is the revised 0.6 build from this test. Only the sample names in it were changed.

**Wireframe and parts steps** were added to the skill after this test, following the order the game's own
screens were made in. They have not had a blind test of their own.
