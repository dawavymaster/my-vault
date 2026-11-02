> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Prompt Distance

> [!success] Checked 2026-10-22
> [ProximityPrompt.MaxActivationDistance](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt#MaxActivationDistance) and the [proximity prompts guide](https://create.roblox.com/docs/ui/proximity-prompts#maxactivationdistance). Neither page names a unit, a default, or a maximum, and neither says a value of `0` disables the prompt.

`MaxActivationDistance` is the maximum distance a player's character can be from the `ProximityPrompt` for the prompt to appear. The guide calls that distance the range around the prompt. Once the character enters it, the prompt becomes visible. It is a float. It is `ReadWrite`, security `None`, and it loads and saves.

The property text does not name a unit. It does not publish a default. It does not publish a maximum. It does not say a value of `0` disables the prompt. The guide does not say those things either.

The guide also names line of sight and exclusivity as other visibility rules. Those stay on [[ProximityPrompt Line of Sight]] and [[Prompt Exclusivity]]. The key defaults stay on [[Prompt Key]]. The far hint stays on [[ProximityPrompts]].

No two sentences disagree about a unit, a default, or whether `0` disables the prompt.

## Links

[[Prompt Key]] · [[Prompt Exclusivity]] · [[ProximityPrompt Hold]] · [[ProximityPrompt Line of Sight]] · [[ProximityPrompts]] · [[Building and Physics]]
