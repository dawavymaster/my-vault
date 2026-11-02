---
title: "Dark patterns to refuse"
tags: [research, monetization, ethics, policy, children]
date: 2026-10-25
status: research-complete-implementation-false
---
# Dark patterns to refuse

**Purpose.** A single list of monetisation and engagement tricks SMASH will not use, with the rule or precedent behind each, so Claude can refuse them consistently even when they would raise short-term revenue.

## Mechanism
Sources converge on the same patterns:
- **FTC v. Cognosphere (Genshin Impact), 2025**: $20 million settlement. Alleged: confusing multi-tier virtual currency that hid real costs, especially for children and teens; misleading claims about the odds of top prizes; COPPA violations. Order terms reported: odds and exchange-rate disclosure, loot boxes purchasable with real money (not only virtual currency), no loot box sales to under-16s without parental consent. FTC guidance: avoid digital design tricks that push sales; be truthful about odds and cost.
- **Roblox experience notifications policy**: no disguised ads, false time pressure, bait-and-switch "free" items, or tricking users into purchases; never gate gameplay on notifications.
- **Roblox paid random items rules**: numeric odds before purchase; every outcome gives a benefit; policy checks for restricted users.
- **Roblox subscription rules**: no misleading offers; no revoking benefits; no extra hoops after payment.
- **Roblox contextual purchases**: no starter-pack offer on the very first load; don't stack modals.
- **Roblox Community Standards**: misleading metadata, off-platform sales of on-platform items, and Robux-prize contests are prohibited; donations solicited for causes are prohibited (a clear "tip jar" is allowed).
- **PEGI 2026 criteria** (Europe): paid random items default to PEGI 16; time-limited offers PEGI 12 unless parental spending controls; punitive streaks raise ratings. A sign of where norms are heading.

## Application to Smash Universe
SMASH will not:
1. Hide the Robux cost behind Credits math (always show what a Credits pack costs and what an item costs in Credits).
2. Show odds as colours only, or after spending ([51](51%20Character%20Pack%20paid%20random%20item%20audit.md)).
3. Change a player's odds secretly ([52](52%20Pack%20luck%20pity%20and%20per-player%20odds.md)).
4. Use fake timers or "only 2 left" scarcity ([58](58%20Rotating%20shop%20without%20false%20urgency.md)).
5. Interrupt a fight with purchase prompts; prompts only from player action or natural breaks (results screen, lobby).
6. Make losing feel worse for non-payers (no "pay to revive instantly", no paid damage boosts).
7. Punish absence (streak wipes) or require notifications.
8. Advertise "free" things that need payment.
9. Offer Robux or real-value prizes in contests ([69](69%20Tournaments%20contests%20and%20prizes%20within%20Roblox%20rules.md)).
10. Target younger players with high-pressure offers; keep spending flows calm and clear because much of Roblox's audience is under 16.

## Failure checklist
- [ ] A design brief asks for any item on the list above.
- [ ] Monetisation decisions made without checking this list.
- [ ] Revenue goal set without a matching player-value statement.
- [ ] Shop text uses "LAST CHANCE" or similar without a real deadline.
- [ ] Bundle "value" claims that compare against fake original prices.

## Sources
- FTC business guidance blog: https://ftc.gov/business-guidance/blog/2025/01/level-tips-businesses-ftcs-settlement-genshin-impact-developer-hoyoverse (summary).
- Coverage of order terms: https://www.bleepingcomputer.com/news/gaming/ftc-cracks-down-on-genshin-impact-gacha-loot-box-practices and https://esports.gg/news/genshin-impact/cognosphere-hoyoverse-settles-with-the-ftc-for-20-million-over-unfair-loot-box-marketing-targeting-minors (news; leads, final court approval status not confirmed).
- Roblox, Experience notifications: https://create.roblox.com/docs/production/promotion/experience-notifications. Read.
- Roblox, Paid random items: https://create.roblox.com/docs/production/monetization/paid-random-items. Summary read.
- Roblox, Subscriptions: https://create.roblox.com/docs/production/monetization/subscriptions. Guidelines read.
- Roblox, Contextual purchases: https://create.roblox.com/docs/production/game-design/contextual-purchases. Read.
- Roblox Community Standards: https://about.roblox.com/community-standards. Economy and misleading content sections read.
- Osborne Clarke on PEGI: https://www.osborneclarke.com/insights/games-loot-boxes-get-16-plus-age-rating-europe-under-pegi-overhaul.
- Local: [Bundle value and truthful comparisons](../../Development%20Studies/Economy%20and%20progression/Bundle%20value%20and%20truthful%20comparisons.md).

## Evidence limits
The FTC matter concerns a different platform and company; it is cited as a precedent for what regulators consider deceptive, not as law binding on SMASH. Not legal advice.

## Next exercise
Run the current SMASH shop, pack and VIP screens through items 1-10 with screenshots and list any matches for the owner.

Related: [Track L index](INDEX.md) · [51 Pack audit](51%20Character%20Pack%20paid%20random%20item%20audit.md) · [41 Session length](41%20Session%20length%20and%20natural%20stopping%20points.md) · [71 Prompt pack](71%20Claude%20prompt%20pack%20for%20design%20and%20live-ops%20decisions.md)
