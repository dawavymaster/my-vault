> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# AdService

> [!success] Checked 2026-10-22
> [AdService](https://create.roblox.com/docs/reference/engine/classes/AdService).

Rewarded video is split across the client and the server.

- `GetAdAvailabilityNowAsync` is a client call. Call it when the player opens the shop, not at the start of the session. Holding an ad in memory hurts fill rate.
- `ShowRewardedVideoAdAsync(player, reward, placementId)` is a server call. Check availability first. If the client has no ad, the result is `ShowAdResult.AdNotReady`.
- `CreateAdRewardFromDevProductId` wraps a developer product. A completed view grants it through ProcessReceipt with `ProductPurchaseChannel.AdReward`.
- The prompt must be opt-in. The class page says rewarded video has to be disclosed.
- `ShowVideoAd` and `VideoAdClosed` are decommissioned. They do nothing.
- `RegisterAdOpportunityAsync` is a client call. The instance must be a `GuiButton` under a `ScreenGui` in `PlayerGui`.

World billboards and portals are [[Immersive and Portal Ads]], not this reward API.

## Links
[[Rewarded Video Ads]] · ProcessReceipt · PolicyService · [[Immersive and Portal Ads]] · [[Engine Services]]
