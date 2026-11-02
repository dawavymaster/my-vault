> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# InputContext

> [!success] Released
> The Input Action System released 2026-06-11. Checked 2026-10-22. [InputContext](https://create.roblox.com/docs/reference/engine/classes/InputContext).

An `InputContext` holds related actions and decides how they interact with other contexts. The class page does not name a required parent. A nested `InputContext` has no effect. Order is managed through `Enabled`, `Priority`, and `Sink`. The page publishes no context cap. The label-beta split stays on [[Input Binding]].

- `Enabled` false means descendant actions receive no signals. Turning it from true to false still fires a final end signal if a key is pressed, or if a two-directional input is not zero. The page does not state a default. It saves.
- `Priority` is an integer. A higher value runs before a lower one. The page does not state a default and does not publish a range. It saves.
- `Sink` true means connected `InputAction` bindings in contexts of lower `Priority` do not process that input. Contexts with the same `Priority` still receive it. The page's example is several contexts bound to `KeyCode.E`: the higher-priority context with `Sink` true keeps the lower ones from receiving `E`, and those lower contexts fire no events for it. The page does not state a default. It saves.
- The page does not state a focus rule.

All three properties are ReadWrite. They can load and they can save.

## Links
[[Input Binding]] · [[InputAction Types]] · [[Input Action System]] · [[Current Engine]]
