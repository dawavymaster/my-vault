> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ProximityPromptService

> [!warning] Checked 2026-10-22
> [ProximityPromptService](https://create.roblox.com/docs/reference/engine/classes/ProximityPromptService). `Enabled` publishes no default. `MaxPromptsVisible` publishes no number. This page documents `PromptShown` and `PromptHidden` on the service. [[ProximityPrompt Line of Sight]] still says the class page tells you to listen on the prompt.

The service is the global listener for every `ProximityPrompt`. The page says that can be more convenient than connecting each prompt.

`Enabled` false shows no prompts. It saves. The page does not state a default.

`MaxIndicatorsVisible` defaults to 16 and is clamped to 0–64. A prompt shows that far hint only when its `MaxIndicatorDistance` is above 0. `MaxPromptsVisible` is how many prompts can be shown at once. The page publishes no default and no clamp.

These four events say they run client-side in a connected local script:

- `IndicatorShown` passes the prompt. It fires when the player is inside `MaxIndicatorDistance` and still outside `MaxActivationDistance`.
- `IndicatorHidden` passes the prompt. It fires when that indicator goes away, including when the prompt is disabled.
- `PromptShown` passes the prompt and an input type. It fires when a prompt becomes visible.
- `PromptHidden` passes the prompt. It fires when a prompt becomes hidden.

These four do not say they are client-only:

- `PromptButtonHoldBegan` passes the prompt and the player. It fires when a hold starts on a prompt whose `HoldDuration` is not zero.
- `PromptButtonHoldEnded` passes the prompt and the player. It fires when that hold stops.
- `PromptTriggered` passes the prompt and the player. It fires when the interaction completes, on the key press or after the hold.
- `PromptTriggerEnded` passes the prompt and the player. It fires when the player releases the key during that interaction.

[[ProximityPrompt Line of Sight]] says the class page tells you to listen to `PromptShown` and `PromptHidden` on the prompt, in a `LocalScript`, and that the enum page names those events on this service. This page documents both events here and says listening on the service is an alternative to each prompt. That other sentence stays.

## Links

[[ProximityPrompt Line of Sight]] · [[ProximityPrompts]] · [[Building and Physics]]
