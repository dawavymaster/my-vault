> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ProximityPrompt Hold

> [!warning] Checked 2026-10-22
> [ProximityPrompt.HoldDuration](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt#HoldDuration) and the [proximity prompts guide](https://create.roblox.com/docs/ui/proximity-prompts#holdduration). The property text publishes no default and no maximum. The guide says a value of `0` triggers immediately.

`HoldDuration` is how long, in seconds, the player must hold the key or button before the prompt triggers. It is a float. It loads and it saves.

The property text does not publish a default. It also does not publish a maximum. The proximity prompts guide says a value of `0` triggers the action immediately.

Hold began and hold ended apply when the duration is not zero. Those events stay on [[ProximityPromptService]].

## Links

[[ProximityPromptService]] · [[ProximityPrompt Line of Sight]] · [[ProximityPrompts]] · [[Building and Physics]]
