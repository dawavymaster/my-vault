> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Prompt Exclusivity

> [!warning] Checked 2026-10-22
> [ProximityPrompt.Exclusivity](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt#Exclusivity), [ProximityPromptExclusivity](https://create.roblox.com/docs/reference/engine/enums/ProximityPromptExclusivity), and the [proximity prompts guide](https://create.roblox.com/docs/ui/proximity-prompts#exclusivity). The property saves. The enum page defaults it to `OnePerButton`. The enum description, the item text, and the guide do not describe `OneGlobally` or `AlwaysShow` the same way.

`Exclusivity` chooses which prompts can be shown at the same time. The type is `ProximityPromptExclusivity`. It is `ReadWrite`, security `None`, and it loads and saves. The property description does not state a default. The enum page says the property defaults to `OnePerButton`.

- `OnePerButton` (0). The enum item says one prompt is shown per input `KeyCode`. The guide says prompts on different keycodes can all be visible, and prompts that share a keycode show only one, chosen by the camera's view direction.
- `OneGlobally` (1). The enum item says only one prompt is shown with this setting. The guide says that limit is among prompts set to this value, the camera chooses which one, and proximity and keycode do not change that.
- `AlwaysShow` (2). The enum item says the prompt shows when it is in range and visible. The guide says it stays visible when in range unless something else hides it, and every visible prompt on that same keycode triggers together.

The enum description says a prompt is always shown, shares one global slot with all other prompts, or competes only with prompts on the same input key. The `OneGlobally` item and the guide limit that slot to prompts using this setting. The `AlwaysShow` item and the guide add the in-range requirement the description does not.

## Links

[[Prompt Key]] · [[ProximityPrompt Hold]] · [[ProximityPrompt Line of Sight]] · [[ProximityPromptService]] · [[ProximityPrompts]] · [[Building and Physics]]
