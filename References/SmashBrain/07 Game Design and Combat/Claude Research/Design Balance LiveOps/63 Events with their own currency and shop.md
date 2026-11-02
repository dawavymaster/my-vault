---
title: "Events with their own currency and shop"
tags: [research, liveops, events, economy]
date: 2026-10-25
status: research-complete-implementation-false
---
# Events with their own currency and shop

**Purpose.** Design SMASH events that spike engagement without flooding the Credits economy or hurting Robux purchases.

## Mechanism
Roblox's Balance virtual economies page:
- Track who buys what, what earns currency, earned vs bought currency, how purchases are funded, when items are used, and how often features are used.
- **Feline Fishing Fun** example: a 24-hour Golden Salmon (0.1% chance, 1,000 Gold) increased fishing so much that Gold piled up, spending surged, players stopped buying Gold, and revenue fell after the event.
- **Expected-value estimates** before events: normal EV per action times expected actions per day, compared with the event version. (The page's arithmetic gives 7 + 4 + 3 = 14 Gold per cast for the normal table.)
- **Sinks**: limited event cosmetics, sequential events that spend the prior event's currency, an event shop.
- **Safest**: a **unique event currency** spent only in an event shop, so the main economy is untouched.
LiveOps planning adds: pick KPIs, design the event start to be memorable, compare the week before and after.

## Application to Smash Universe
Event template ("Kahndaq Night", "Gotham Takeover", "Lantern War"):
- **Event currency** (e.g. Lantern Rings) earned from in-round actions tied to the theme (KOs on the event map, using lantern-skin heroes, parries during the event).
- **Event shop** with 4-6 items: themed skins in the lantern-style skin approach the owner prefers, banners, emotes, a voice line; one top item that takes most of the event to earn.
- **No Robux sale of event currency** (keeps it a pure play reward and avoids paid random item questions if any event reward is random).
- Event currency **expires or converts at a low fixed rate** into Credits at the end (sink and fairness).
- **EV check** before launch: expected event currency per hour for an average player x expected hours = enough to buy the top item by the last weekend, not the first day.
- KPIs: D1/D7 of players who first joined during the event, play days per user during vs the week before, Credits net flow unchanged.
- Use [Experience Events](64%20Roblox%20event%20surfaces%20and%20featuring.md) for the event page and Notify Me.

## Failure checklist
- [ ] Event rewards paid in Credits, inflating the pack economy.
- [ ] Top item earnable on day one (content consumed instantly).
- [ ] Event currency purchasable with Robux.
- [ ] No comparison week, so "success" is just holiday traffic.
- [ ] Event map balance not checked (new map favours ranged heroes).

## Sources
- Roblox, Balance virtual economies: https://create.roblox.com/docs/production/game-design/balance-virtual-economies. Read in full.
- Roblox, LiveOps planning: https://create.roblox.com/docs/production/game-design/liveops-planning. Read in full.
- Local: [Economy shop and skins](../../SMASH%20Systems/Economy%20shop%20and%20skins.md), [Currency sources and sinks as a ledger](../../Development%20Studies/Economy%20and%20progression/Currency%20sources%20and%20sinks%20as%20a%20ledger.md).

## Evidence limits
Event names and currency are examples. No EV numbers are computed yet. The Roblox page's EV list mislabels salmon odds once (30% in the arithmetic versus 10% in the setup); the setup values are used here.

## Next exercise
Write a one-page event spec for a first themed event with the EV calculation and the KPI table filled.

Related: [Track L index](INDEX.md) · [43 Economy events](43%20Economy%20events%20for%20Credits%20sources%20and%20sinks.md) · [64 Event surfaces](64%20Roblox%20event%20surfaces%20and%20featuring.md) · [66 Calendar](66%20Live-ops%20calendar%20template.md)
