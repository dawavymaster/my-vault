> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Get Policy Info for Player

> [!warning] Checked 2026-10-22
> [GetPolicyInfoForPlayerAsync](https://create.roblox.com/docs/reference/engine/classes/PolicyService). The call yields. A failed call is not a policy dictionary.

`PolicyService:GetPolicyInfoForPlayerAsync(player)` yields. It returns a dictionary for that player's age group, location, and platform. Wrap it in `pcall`. On a client it errors for any player who is not the local player. The error "GetPolicyInfoForPlayerAsync is called too many times" means more than 100 calls are still waiting for an HTTP response. The page calls 100 the current setting.

A failure is the error message, not the dictionary. Do not treat it as permission. It is not `ArePaidRandomItemsRestricted` false, and it is not eligibility for trading, commerce, or subscriptions. The samples only warn. The page does not say to mark the player restricted. PolicyService still says to treat a failure as restricted.

Booleans the page returns:

- `ArePaidRandomItemsRestricted` true means they cannot use a paid random generator, including one paid with in-experience currency bought with Robux.
- `IsPaidItemTradingAllowed` true means they can trade items bought with Robux or in-experience currency.
- `IsEligibleToPurchaseCommerceProduct` true means they can buy commerce products.
- `IsEligibleToPurchaseSubscription` true means they can buy subscriptions.
- `AreAdsAllowed` true means they might see immersive ads.
- `IsContentSharingAllowed` true means they can share text, images, video, or audio that other players can see.
- `IsPhotoToAvatarAllowed` true is required before the photo-to-avatar prompt. The page's age example is under 13, checked on the server. A true result does not mean the device has a camera.
- `IsEndlessContentLoadAllowed` and `IsEndlessContentAutoplayAllowed` gate an endless feed and media that plays without a click.
- `IsSubjectToChinaPolicies` true means apply the compliance changes. The page does not list those changes.

The legacy external-link field stays on [[Off-Platform Links Policy]]. The page points at `LocalizationService:GetCountryRegionForPlayerAsync` for a country code and lists no countries.

## Links
[[Policy and Safety]] · PolicyService · [[Paid Random Items Policy]] · [[Paid Item Trading Policy]] · [[Off-Platform Links Policy]] · LocalizationService
