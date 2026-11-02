> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ProximityPrompts

A ProximityPrompt is an instance that shows an interact button ("E to Open") when a player is close, working on keyboard, gamepad and touch.

- Parent to a part or Attachment. Properties: `ActionText`, `ObjectText`, `HoldDuration`, `KeyboardKeyCode`, `GamepadKeyCode`, `MaxActivationDistance`, `RequiresLineOfSight`, `Style` (Default or Custom).
- `Triggered(player)` fires on the server; also `PromptButtonHoldBegan` / `Ended`, `PromptShown` / `Hidden` (client).
- `MaxIndicatorDistance` defaults to 0, which hides the far hint. Set it above 0 to show a lightweight indicator while the player is still outside `MaxActivationDistance`. `MaxIndicatorsVisible` defaults to 16 and is clamped to 0–64. The class page does not publish a number for `MaxPromptsVisible`. Checked 2026-10-22 on [ProximityPromptService](https://create.roblox.com/docs/reference/engine/classes/ProximityPromptService).
- Validate on the server. Only `Triggered` has an engine distance check. Hold and end events, a disabled prompt, and `HoldDuration` do not. See [[Client Triggered Instances]].
- `Style = Custom` lets you draw your own UI using the `PromptShown` signal.
- Tag prompts with CollectionService to wire many with one script.

```lua
local prompt = Instance.new("ProximityPrompt")
prompt.ActionText, prompt.HoldDuration = "Open", 0.5
prompt.Parent = chest
prompt.Triggered:Connect(function(player) openChest(player, chest) end)
```

## Links
[[Engine Services]] - CollectionService - [[Client Triggered Instances]] - ContextActionService - [[User Input Service]] - [[Server Authority]] - [[Mobile UI Design]] - [[Roblox Wiki]]
