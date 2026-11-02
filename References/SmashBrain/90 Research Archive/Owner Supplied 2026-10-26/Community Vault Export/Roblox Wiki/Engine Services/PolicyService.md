> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# PolicyService

> [!warning] Checked 2026-10-22
> [PolicyService](https://create.roblox.com/docs/reference/engine/classes/PolicyService). `AllowedExternalLinkReferences` is a legacy field and always returns an empty array. Do not use it to decide which social sites you may name.

`GetPolicyInfoForPlayerAsync(player)` returns policy for that player's age, location, and platform. Wrap it in `pcall`. On the client it only works for the local player. More than 100 calls waiting on a response at once errors with "called too many times". If the call fails, treat the player as restricted.

Fields that are still live:

- `ArePaidRandomItemsRestricted` true means they cannot use a paid random generator, including one paid with in-experience currency that was bought with Robux.
- `IsPaidItemTradingAllowed` true means they can trade items bought with Robux or in-experience currency.
- `AreAdsAllowed` true means they might see immersive ads.
- `IsEligibleToPurchaseSubscription` and `IsEligibleToPurchaseCommerceProduct` gate those purchases.
- `IsContentSharingAllowed` gates player-made text, images, video, or audio that other players can see.
- `IsPhotoToAvatarAllowed` true is required before `AvatarCreationService:PromptSelectAvatarGenerationImageAsync`. A true result still does not mean the device has a camera.
- `IsEndlessContentLoadAllowed` and `IsEndlessContentAutoplayAllowed` gate infinite feeds and media that plays without a click.
- `IsSubjectToChinaPolicies` true means apply the China compliance changes.

`CanViewBrandProjectAsync(player, brandProjectId)` is server-only. The id comes from Roblox. A client call errors.

## Links
[[Engine Services]] · [[Off-Platform Links Policy]] · [[Paid Random Items Policy]] · [[Players Service]] · MarketplaceService
