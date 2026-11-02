> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Business and DevEx

How Robux turns into real money in 2026 (DevEx, Roblox Wallet), who gets what share, and how to run a game like a small business. Checked 2026-10-02.

Not tax or legal advice. When real money gets big, ask an accountant. Earning side: [[Monetization Systems]]. Rules that can freeze payouts: [[Policies, Safety and Age Ratings]].

## Who keeps what
| Sale | Creator gets | Notes |
|---|---|---|
| Pass / developer product | ~70% | Roblox keeps ~30%. Roblox Plus discounts are paid by Roblox, you still get full share. |
| Robux subscription | ~70% | ~5 day hold, no refunds |
| Local-currency subscription | Docs: 70% month 1, then 100% (as shown on docs page; re-check) | 30 day hold, refundable 30 days |
| Avatar item sold in your game | 40% game owner, 30% item creator | You get both if you made the item |
| Creator Rewards | 5 Robux per Active Spender playing 10+ min/day | 60 day hold |
| Plus sign-up via your game | 250 Robux/month x 3 months | Since 2026-04-30 |
| Robux transfer (Transfers API) | 10% to the game | Recipient gets 90% |
- So 100 Robux of sales is about 70 earned Robux.
- Managed pricing means players in cheaper regions pay less; `CurrencySpent` in the receipt shows the real amount.

## DevEx (Developer Exchange)
**Rates**
- Standard: **$0.0038 per earned Robux** ($38 per 10,000) for Robux earned since 2025-09-05. Robux earned before that cash out at $0.0035.
- **US 18+ rate: $0.0054 per Robux** (+42%, from 2026-06-08). Only on the share of spend from **age-checked 18+ players in the US** (by economic location, not VPN).
  - Counts: passes, developer products, in-game Robux subscriptions, private servers. Not avatar/Marketplace items.
  - Game must use **R15 only** avatars, a 15+ joint custom rig, a non-human rig, or no visible avatars. **R6 games don't qualify.**
  - Shown separately in Creator Analytics. Small for kid games (few US adult buyers).
- Example: 100,000 earned Robux at standard = $380.

**Eligibility** (help center; some lines could not be fetched directly - re-check on the DevEx page before cashing out)
- At least **30,000 earned Robux** (bought Robux and gifts don't count).
- Age **13+**; under 18 needs parent/guardian consent.
- Verified email, government ID check, account in good standing, accept DevEx Terms.
- Payout account through the payment processor (Tipalti) with tax info.
- ~~Premium membership used to be required. Premium closed to new sign-ups on 2026-04-30 - whether Plus now counts is **unverified**. Check the DevEx portal.~~ The current DevEx page lists no Premium or Plus requirement: 13+, verified email, 30,000 earned Robux, W-9/W-8, DevEx Portal account, one request per calendar month. (checked 2026-10, source: https://create.roblox.com/docs/production/monetization/developer-exchange)
- Cash out from Creator Hub > DevEx. Payout takes weeks, not days.

**Pending Robux (hold)**
- Sales sit as **pending** first. Usually 3-7 days, can be **up to 30 days** for some transactions. Creator Rewards hold 60 days.
- Don't budget with pending Robux.

## Roblox Wallet (new, late 2026)
- Announced at RDC 2026. **Starts December 2026** for **US-based independent creators 18+** (sole proprietors), opt-in with identity check.
- Once opened, you **earn USD instead of Robux**, paid **every business day** as holds clear (hold up to 30 days per transaction). Same rate as DevEx ($0.0038 per Robux).
- Can buy Robux back from the wallet at the DevEx rate (for ads, uploads, testing).
- Robux you already earned stays and can still be DevEx'd.
- DevEx in the US winds down **mid-2027** (DevForum quote via press; Wallets open to eligible US creators from December 2026). (checked 2026-10, source: https://gamesbeat.com/roblox-unveils-creator-wallets-and-physical-cards-rdc-2026/) 2027: groups, 13+ creators (with parent consent), companies, other countries, plus the Roblox Card.
- Provider: Airwallex US. Wallet income counts as earned income; tax pages in Creator Hub.

## Personal vs group ownership
- **Personal game**: Robux goes straight to the owner's account. Simple, but hard to split with a team.
- **Group game**: Robux goes to the group's funds. Group owner pays members out.
  - **Recurring payouts**: a % of incoming revenue per member (group-wide or per game), total max 100%. Only applies to revenue after you set it.
  - **One-time payouts**: fixed Robux from the current balance (bonuses, commissions).
  - New groups and new earnings can have payout restrictions for a while (fraud checks). Check Creator Hub > Group > Revenue.
  - Payouts to members count as **their** earned Robux for DevEx.
- Wallet is personal-only until groups are added in 2027.
- Move a game into a group **early**; transferring later is messy and analytics history may split.

## Our setup (+1 Anime Awakening)
- Owner account **ezeefu4**, community group **Swoozy Games (33045014)** used for the join reward (15K power). See +1 Anime Awakening.
- Vault says "Owner: ezeefu4 (group Swoozy Games)" - **confirm in Creator Hub** whether the experience sits under the user or the group. It decides where Robux lands and whether Wallet (personal-only at launch) can be used.
- Avatars are **R6**, so the US 18+ DevEx bonus does not apply (and the audience is kids anyway).
- First sale: 5 Robux on 2026-10-01 (Monetization).

## Ads budget vs revenue
- Ad credit / Robux spent on Ads Manager should earn back within ~2-4 weeks of player value. Track it.
- Simple maths: **cost per play** (spend / plays from ads) vs **revenue per play** (Robux earned / plays). Only scale when revenue per play > cost per play.
- New games: spend small (a few hundred Robux a day) to test thumbnails and the first-session funnel, not to "buy" success.
- Fix churn first (stages, rebirths). Paying for players who quit in 3 minutes burns money (Getting Players, Analytics Guide).
- Sponsored ads are cheaper than buying players with Robux off-platform. Never buy fake visits/bots - bans and wrecked algorithms.

## Working with contributors
- **Fixed price** (one-time payout): best for one-off work - a map, icons, a model. Pay half up front, half on delivery.
- **Percentage** (recurring payout): best for long-term partners (co-dev, scripter maintaining the game). Put the % in writing, with what happens if they leave (usually: % stops after X months, or falls to a smaller "legacy" share).
- Write down: what they deliver, deadline, payment, who owns the work (the game owner/group should), whether they can reuse it, and confidentiality.
- Pay through Roblox group payouts so it's on record. Never pay "in limiteds" or off-platform Robux.
- Don't give contributors owner-level group roles. Use the least permissions needed ([[Security and Anti-Exploit]]).
- Team Create with others requires age checks (2026).

## Taxes (generic)
- DevEx and Wallet payouts are **income**. Keep records.
- US: the payment processor asks for a W-9 (or W-8BEN if not US). You may get a 1099 form. Under 18s: a parent/guardian handles it.
- Track business costs (ad spend in USD-equivalent, tools, contractor payments) - they may be deductible.
- Exact rules depend on country and income - ask an accountant once payouts are regular.

## What to track (monthly)
| Track | Where |
|---|---|
| Gross Robux spent, earned Robux, pending | Creator Hub > Monetization / Analytics |
| Earnings by item (passes, products, subscriptions) | Monetization > Analytics |
| Creator Rewards, Plus bonuses | Creator Hub > Earnings |
| Payer %, ARPPU, ARPDAU | Analytics Guide |
| Ad spend vs revenue per play | Ads Manager |
| Payouts to contributors | Group revenue page |
| DevEx/Wallet cash-outs and dates | Keep a simple sheet |
- Note big changes (price changes, new passes) in Monetization and the game's changelog so revenue jumps can be explained.

## Checklist
- [ ] Know who owns the game (user or group) and where Robux lands.
- [ ] Pending vs available Robux understood; never spend pending.
- [ ] DevEx eligibility checked (30,000 earned, ID, email, standing, membership rule).
- [ ] Wallet: decide in December 2026 (US, 18+, personal only).
- [ ] Contributor deals in writing, paid through group payouts.
- [ ] Ad spend compared to revenue per play every week.
- [ ] Monthly earnings snapshot saved.
- [ ] Account in good standing (strikes can freeze DevEx and ads).

## Mistakes we've made / common mistakes
- Assuming Premium Payouts still pay (replaced by Creator Rewards in 2025).
- Assuming the +42% DevEx rate applies to every game - it needs R15 and US 18+ buyers.
- Promising a contributor "a cut" without writing down the % and an end date.
- Counting pending Robux as spendable.
- Buying ads before fixing early churn.
- Making the game personal, then trying to split money with a team later.

## Sources
- [Introducing the US 18+ DevEx Rate](https://devforum.roblox.com/t/introducing-the-us-18-devex-rate-earn-42-more-on-spend-from-18-us-players/4607091)
- [Roblox newsroom: qualifying DevEx rate +42%](https://about.roblox.com/newsroom/2026/04/roblox-fuels-high-fidelity-games-over-18-players-increases-qualifying-devex-rate-42)
- [Increasing DevEx - 8.5% more (2025)](https://devforum.roblox.com/t/increasing-devex-%E2%80%94-creators-will-now-earn-85-more/3920159)
- [DevEx overview and requirements](https://en.help.roblox.com/hc/en-us/articles/203314100-Developer-Exchange-DevEx-Overview-How-to-Submit-Requirements)
- [DevEx Terms of Use](https://en.help.roblox.com/hc/en-us/articles/115005718246-Developer-Exchange-Terms-of-Use)
- [Introducing Roblox Wallet and Card](https://devforum.roblox.com/t/introducing-roblox-wallet-and-card-get-paid-faster/4865505)
- [RDC 2026: The World Needs More Play](https://about.roblox.com/newsroom/2026/09/rdc-2026-the-world-needs-more-play)
- [Introducing Creator Rewards](https://devforum.roblox.com/t/introducing-creator-rewards-earn-more-by-growing-the-community/3777628)
- [Introducing Roblox Plus](https://about.roblox.com/newsroom/2026/04/introducing-roblox-plus-subscription)
- [Subscriptions](https://create.roblox.com/docs/production/monetization/subscriptions)
- [Marketplace fees and commissions](https://create.roblox.com/docs/marketplace/marketplace-fees-and-commissions)
- [Groups (teams)](https://create.roblox.com/docs/projects/groups)
- [Transfers API](https://devforum.roblox.com/t/disabling-cross-game-sales-of-passes-and-dev-products-and-introducing-the-transfers-api/4618396)
- [New Advertising Policies & Standards](https://devforum.roblox.com/t/new-advertising-policies-standards/4527365)
