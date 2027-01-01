# {Game}: usability test plan (template)

> The spec's UX claims (legibility, responsiveness, comprehension) are **heuristic reasoning** and need
> **testing with real players** in the VERIFY stage. Run this on a clickable prototype or a playable
> build. **Re-test what a wireframe cannot show, such as legibility in dense scenes, in an engine build.**

## 1. Goals / hypotheses
{players get through the core loop without getting lost + N legibility hypotheses}

## 2. Method / participants
Moderated think-aloud, {number of participants, with a decision or research basis}: {mix of new, experienced, and players with accessibility needs}. Build: {scope}.

## 3. Task scenarios and success criteria (linked to the spec's acceptance criteria)
| # | Task | Success criterion (measurable) | Screen / code |
| --- | --- | --- | --- |
| T1 | {from launch to the core loop} | {within N minutes, no help} | {screen} |
| T2 | {notice key information} | {correct answer within 1 s} | {code} |

## 4. Measures
Success rate, time, and errors per task · SUS · fun/immersion survey · **legibility in dense scenes** (accuracy at identifying items in a crowded still screenshot) · accessibility (color-vision identification, toggles work).

## 5. Pass bar / iteration
Core task success rate ≥ {pass bar, by DEC ID or research basis}; safety information identified = {pass bar, by DEC ID}.
For anything below the bar, adjust the value in the tracker (`decisions-tracker.md`), re-test, and record the result in the version history.

## 6. Limits
This document covers **test design** only. The prototype, sessions, and analysis need people and a build.
