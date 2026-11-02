> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Paid Access in Local Currency

> [!success] Checked 2026-10-22
> [Paid access in local currency](https://create.roblox.com/docs/production/monetization/paid-access-local-currency).

A one-time fee in the buyer's local currency. If that currency is not available, they are charged in USD. A buyer keeps access if you raise the price or turn paid access off.

The page publishes three desktop price points, not a Robux range:

- $9.99 pays a 50% developer share.
- $29.99 pays 60%.
- $49.99 pays 70% of the proceeds, minus taxes and VAT.
- The table's prices are for a desktop purchase in local currency. You can change the tier, switch to [[Paid Access in Robux]], or make the experience free.

Who can sell it: a verified email, age 13 or older with a verified ID, a Tipalti account, and a country Tipalti supports. On a group experience those rules apply to the group owner, and only that owner is paid.

Who can buy it:

- Purchase is desktop and web only. Play is on whatever devices you enable. Desktop is turned on for you.
- Players in Argentina, China, Colombia, India, Indonesia, Russia, Taiwan, Turkey, UAE, Ukraine, or Vietnam cannot buy local-currency paid access.
- The experience must pass a policy review before it is offered.
- It must be public, include the whole experience, and cannot require Robux to unlock more of that experience. Passes and developer products inside it are allowed.
- It cannot have private servers. Copying is turned off when paid access is on.

Refunds: 48 hours. After a refund they lose access. After 48 hours there is no refund. Earnings stay in escrow for at least 60 days and pay out once a month.

Demo mode lets anyone join before they pay. The page tells you to check `MarketplaceService:PlayerOwnsAssetAsync`. Its sample passes the place id. A player who does not own it is in the demo. Turning demo mode on or off starts a cooldown. The page does not say how long that cooldown is.

## Links
[[Paid Access in Robux]] · [[Private Server Revenue]] · [[Monetization and Economy]]
