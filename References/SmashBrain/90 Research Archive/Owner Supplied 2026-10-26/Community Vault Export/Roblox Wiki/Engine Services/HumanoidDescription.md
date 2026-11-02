> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# HumanoidDescription

> [!success] Released
> Checked 2026-10-22. [HumanoidDescription](https://create.roblox.com/docs/reference/engine/classes/HumanoidDescription).

A `HumanoidDescription` is the outfit record for an R6 or R15 rig: body parts, classic clothing, accessories, colors, scales, animations, and emotes.

Named ways to get one:

- `Players:GetHumanoidDescriptionFromUserIdAsync(userId)` for the outfit that account is wearing.
- `Players:GetHumanoidDescriptionFromOutfitIdAsync(outfitId)` for a saved outfit.
- `Players:CreateHumanoidModelFromDescriptionAsync(description, rigType, assetTypeVerification?)` builds the model. `rigType` is required. The third argument defaults to `AssetTypeVerification.Default`. The sync `CreateHumanoidModelFromDescription` is deprecated. Checked 2026-10-22 on [Players](https://create.roblox.com/docs/reference/engine/classes/Players).
- `UseAvatarSettings` true also applies the universe avatar settings when that create call runs, and when `Humanoid:ApplyDescriptionAsync` runs. See [[Apply Humanoid Description]].

Layered clothing lives in `AccessoryBlob`, a JSON array of asset id, accessory type, order, and optional puffiness. The class page marks that property `can_save` false, so do not hand-author the JSON into a place file. Use `SetAccessories` and `GetAccessories`. With `includeRigidAccessories` true, a table entry that has no `Order` is treated as a rigid accessory and stored on the matching rigid property.

`AddEmote` needs an Emote catalog asset. Several emotes can share one name. `RemoveEmote` removes every emote of that name and does not error if the name is missing. `SetEquippedEmotes` takes the names, or the `{Name, Slot}` tables that `GetEquippedEmotes` returns.

These calls hit the web. `pcall` them, and do not call them for every player on every spawn if a cached description is enough. Applying another user's current outfit copies their look. It does not grant you their items. See [[Avatar and Asset Ownership]].

## Links
[[Apply Humanoid Description]] · [[R6 and R15 Rigs]] · [[Humanoid Basics]] · [[WrapLayer]] · [[AvatarEditorService]] · [[Players Service]] · [[Engine Services]]
