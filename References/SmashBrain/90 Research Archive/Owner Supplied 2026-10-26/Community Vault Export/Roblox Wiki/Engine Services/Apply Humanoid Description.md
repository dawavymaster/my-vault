> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Apply Humanoid Description

> [!success] Checked 2026-10-22
> [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid) and [Players](https://create.roblox.com/docs/reference/engine/classes/Players).

`Humanoid:ApplyDescriptionAsync(description, assetTypeVerification?)` makes the character match the description and caches a copy on the humanoid. It assumes you only change the look through this call. If something else edits the character between calls, the next `ApplyDescriptionAsync` can miss those edits.

`ApplyDescriptionResetAsync` has the same arguments and always rebuilds the look, including after edits that did not go through the description. Use that when tools, scripts, or accessories also change the character.

`ApplyDescription` still exists and is deprecated. It yields too. New work uses the async call.

`Players:CreateHumanoidModelFromDescriptionAsync(description, rigType, assetTypeVerification?)` returns a new model instead of changing one that is already in the game. `rigType` chooses R6 or R15. The sync create call is deprecated. `CreateHumanoidModelFromUserIdAsync(userId)` copies that account's current rig type as well as the outfit.

`HumanoidDescription.UseAvatarSettings` true makes both the apply call and the create call also apply the universe avatar settings.

## Links
[[HumanoidDescription]] · [[Humanoid Basics]] · [[Players Service]] · [[R6 and R15 Rigs]] · [[Engine Services]]
