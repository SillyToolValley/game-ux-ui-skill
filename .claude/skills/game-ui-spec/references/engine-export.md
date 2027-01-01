# Engine export and runtime binding

How to bring the exported contract into an engine so the UI updates on events and allocates
nothing per frame. The final implementation is settled by the technical design and by profiling.
Read the shared rules plus the section for your engine.

## Export commands

```bash
ui-ref export unity-uitoolkit [--screen <id>] [--release]
ui-ref export unity-ugui      [--screen <id>] [--release]
ui-ref export godot           [--screen <id>] [--release]
ui-ref export cocos           [--screen <id>] [--release]
```

All exporters read the same validated Design IR. UI Toolkit gets UXML, USS, and binding JSON; Godot
gets Control-based `.tscn` files and binding JSON; uGUI and Cocos get structured JSON handoffs. None
of these is a finished runtime. Review the `manual_or_lossy` items in `capability-report.json` and
the input/output hashes in `export-manifest.json`. `--release` accepts only screens whose human
approval is current.

## Shared rules (every engine)

- **Single source**: the simulation owns runtime state (timers, HP, resources, bosses). The UI only
  reads it.
- **Update on change only**: no per-frame text or layout rebuilds. Use dirty flags or change
  detection.
- **No allocation in the update loop**: no LINQ, boxing, or temporary objects, especially in dense
  combat.
- **Separate high-frequency displays**: update a timer once per displayed unit (1 s). Draw large
  amounts of world text, such as damage numbers, through a dedicated batched render path, not the
  UI framework.
- **World vs screen**: fixed HUD is a screen overlay. Elements that follow a player or enemy are
  world-anchored; keep only a few of them in the UI framework.
- **Modals and simulation**: opening and closing a modal stays in sync with pausing the simulation.
- **Input and language**: every screen works by focus navigation on a gamepad, and handles localized
  text length and number formats.

## Unity: choosing UI Toolkit or uGUI

Unity's comparison page for 6.7, read on 2027-01-01, lists for runtime UI:

| Feature | UI Toolkit | uGUI |
| --- | --- | --- |
| In-scene authoring | Yes | Yes |
| Animation Clip and Timeline integration | Yes | Yes |
| Built-in UI test framework | Yes | No |
| Runtime data binding, global style sheets | Yes | No |
| Custom navigation order | **No** | Yes |
| Serialized events (assign a handler in the Inspector) | **No** | Yes |
| Lit UI in world space | **No** | Yes |
| 3D GameObjects inside the UI hierarchy | **No** | Yes |

The navigation gap matters for gamepad menus: on a screen with irregular layout you may need to move
focus from code. Test the hardest such screen before committing. Choose per project, and keep what
the project already uses unless there is a reason to move. Check the page for your version, since
this changes between releases:
https://docs.unity.com/en-us/engine/6000.7/manual/uitoolkits/ui-system-compare.md

### UI Toolkit

- Cache `VisualElement` references; do not call `Q<>()` every frame.
- Use runtime data binding (`SetBinding`) or push values on a dirty flag; pick by profiling.
- Set the `PanelSettings` scale mode for multiple resolutions and handle the safe area. Use the
  Input System for focus, and Unity Localization string tables for text.
- With DOTS/ECS: hold state in singleton `IComponentData`, and let a main-thread bridge `SystemBase`
  detect changes by change version and push only those to the UI. This is where the contract's
  proposed UI events get implemented.

### uGUI

- Build prefabs from the handoff JSON; the exporter does not serialize them.
- Split canvases by update frequency so one changing value does not rebuild the whole HUD.
- Set explicit `Selectable` navigation where automatic navigation picks the wrong neighbor.

## Unreal: UMG

- Push changes through a view model (MVVM plugin) or event dispatchers; avoid tick bindings.
- Draw mass displays outside UMG (Niagara or instancing), including with Mass/ECS.

The CLI does not generate Unreal `.uasset` files. For Unreal, design a UMG/MVVM adapter from these
rules and the engine-neutral IR.

## Checklist

- [ ] HUD updates allocate 0 bytes per frame and cause minimal reflow in the densest scene.
- [ ] Values update only when they change (confirmed in the profiler).
- [ ] Mass world text is outside the UI framework.
- [ ] The simulation pauses in sync with modals and rewards.
- [ ] Gamepad focus navigation works on every screen.
- [ ] Every `manual_or_lossy` item has an owner and an issue.
- [ ] The contract hash in the export manifest matches the reviewed revision.
- [ ] Localization, safe area, accessibility modes, and dense-scene legibility are re-checked in an
      engine build.
