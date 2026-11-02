> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Roblox Plus Signup Payout

> [!success] Checked 2026-10-22
> [Roblox Plus](https://create.roblox.com/docs/production/monetization/roblox-plus).

You earn **250 Robux a month for the first three paid months**, up to **750**, when someone becomes a Plus subscriber through your experience. A free trial does not count. The hold is 60 days.

You only earn this when they subscribe from `MarketplaceService:PromptRobloxSubscriptionPurchase` inside your game. A prompt on the private-server page or a purchase modal does not pay you.

Grant a perk only after the server sees the subscription:

- If `HasRobloxSubscription` is already true, grant it.
- If not, prompt. `PromptRobloxSubscriptionPurchaseFinished` only means the UI closed.
- Wait for `GetPropertyChangedSignal("HasRobloxSubscription")` on the server, then grant.

`GetRobloxSubscriptionDetailsAsync` returns `IsSubscribed` and `StartTime` if you need how long they have been subscribed.

## Links
[[Roblox Plus]] · [[MarketplaceService Purchase Events]] · [[Premium Benefits Design]] · [[Monetization and Economy]]
