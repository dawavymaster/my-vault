> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ProximityPrompt Line of Sight

> [!warning] Checked 2026-10-22
> [ProximityPrompt](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt), [proximity prompts guide](https://create.roblox.com/docs/ui/proximity-prompts), and [ProximityPromptStyle](https://create.roblox.com/docs/reference/engine/enums/ProximityPromptStyle). The class page does not publish a `ClickablePrompt` default. The line-of-sight sentence and the guide do not name the same target.

`RequiresLineOfSight`, `ClickablePrompt`, `Style`, and `GamepadKeyCode` all load and save.

- The guide says `RequiresLineOfSight` defaults to true. The class property text does not repeat that default. While true, the prompt is shown only when the path from the player's camera is clear. The parent `Part` or `Model` of the prompt is excluded from that check.
- `ClickablePrompt` true lets a click or a tap on the prompt UI activate it, as well as the key. False blocks that click and tap except on mobile. The guide says a phone or tablet can still tap the prompt when this is false. Neither page says whether the property starts true or false.
- `Style` defaults to `Default` on the enum page, which draws the built-in prompt. `Custom` draws no built-in UI. The class page tells you to listen to `PromptShown` and `PromptHidden` on the prompt, in a `LocalScript`. The enum page names those events on `ProximityPromptService`.
- `GamepadKeyCode` defaults to `ButtonX`. The intro table and the property text agree.

The class line-of-sight sentence says the path is between the camera and the "object parented to the ProximityPrompt." The guide says the path is from the camera to the prompt's object.

## Links

[[ProximityPrompts]] · [[Building and Physics]]
