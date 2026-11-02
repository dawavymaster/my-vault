> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Immersive and Portal Ads

> [!success] Checked 2026-10-22
> [Immersive ads](https://create.roblox.com/docs/production/monetization/immersive-ads).

An `AdGui` on a block in `Workspace` serves image or video ads. The face must be at least 8 by 4.5 studs and no larger than 32 by 18. Another `AdGui` or `SurfaceGui` on that same face makes the unit invalid. `EnableVideoAds` off means image ads only. Video content is up to 30 seconds.

Earnings, from the publisher page:

- Click-to-play video pays when the player watches at least 15 seconds.
- An autoplay video impression is a look of at least 0.5 seconds, 1.5% of the viewport, an angle up to 55 degrees, and at least 50% of the pixels visible.
- An image impression uses the same size and angle, with a look of at least 1 second.
- A portal pays on a successful teleport. The advertiser's place must offer a way back.

A portal package stays valid only if you change scale, position, or rotation. Other edits invalidate it. The Decorative folder can be restyled. An ineligible player sees the fallback image, which defaults to the Roblox logo. Hide or replace units with `PolicyService` `AreAdsAllowed`. See PolicyService.

The experience must be public. The owner must be 13 or older, ID-verified, and have 2FA on. The maturity questionnaire must be approved. The experience needs 2,000 unique visitors a month. Resubmitting the questionnaire removes eligibility while it is reviewed. Payout is the 25th of the following month.

Rewarded video that grants a developer product is [[AdService]], not a billboard.

## Links
[[AdService]] · [[Rewarded Video Ads]] · PolicyService · [[Sponsored Ads]] · [[Monetization and Economy]]
