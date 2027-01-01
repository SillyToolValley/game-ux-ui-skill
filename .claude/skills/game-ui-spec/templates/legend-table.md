<!-- Legend + state matrix header rows. Copy under each screen's wireframe. -->

<!-- Legend (resolves every SVG number). UX rationale and acceptance criteria required on every row. -->
| # | Code | Element | Position | Shown when | Behavior / states | Data binding | Acceptance criteria | UX rationale | Accessibility |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

<!-- State matrix (per interactive element). No meaning by color alone. Write "N/A: reason", never a blank. -->
| Element (code) | default | hover/focus | pressed/active | selected | disabled/locked | loading | empty | error |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

<!-- Input parity -->
| Action | Mouse | Keyboard | Gamepad | Touch | Screen reader |
| --- | --- | --- | --- | --- | --- |

<!-- Data binding (event-driven, no polling). Names must be copy-verifiable to the GDD.
     Split field vs event; invented UI events go in the UI-proposed column, never asserted as canonical. -->
| Code | Data field (GDD §) | Update event (GDD §) | UI-proposed event (not in GDD) | Format | Fallback |
| --- | --- | --- | --- | --- | --- |

<!-- Conditioned GWT example (state-branching element):
     Given owned < 6, Then 1 new + 1 upgrade guaranteed; Given owned = 6, Then upgrades only. -->
<!-- UI events requiring GDD additions (technical design handoff) -->
| Proposed event | Fires when (field / threshold) | Fallback (existing GDD event) |
| --- | --- | --- |
