> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Rewarded Video Ads

Rewarded video ads let eligible players watch an ad in exchange for an in-game reward, and the creator earns ad revenue.

- `GetAdAvailabilityNowAsync` is a client call. Make it when the player opens the shop. `ShowRewardedVideoAdAsync` is a server call. If no ad is ready, the result is `ShowAdResult.AdNotReady`. See [[AdService]].
- `CreateAdRewardFromDevProductId` grants through ProcessReceipt with `ProductPurchaseChannel.AdReward`. `ShowVideoAd` is decommissioned.
- Eligibility: only some users see ads (age 13+ and region/platform rules); hide the button when no ad is available. Creator side: owner 13+, ID-verified, 2-Step on, public game, approved Maturity questionnaire, 2,000+ unique visitors a month. The reward must be a non-random developer product (no Robux); about 3-10 Robux of value is the guide. (checked 2026-10, source: https://create.roblox.com/docs/production/promotion/rewarded-video-ads)
- Must be opt-in: a clear "Watch ad for X" button, never forced.
- Good rewards: a small boost, a retry, a free spin. Don't undercut paid products ([[Boosts and Time Savers]]).
- Gotcha: rewards must still be granted server-side and idempotently ([[ProcessReceipt Idempotency]]).

## Links
[[Monetization and Economy]] [[AdService]] [[Immersive and Portal Ads]] [[Developer Products]] ProcessReceipt [[Age Groups and Parental Controls]] [[Sponsored Ads]] [[Roblox Wiki]]
