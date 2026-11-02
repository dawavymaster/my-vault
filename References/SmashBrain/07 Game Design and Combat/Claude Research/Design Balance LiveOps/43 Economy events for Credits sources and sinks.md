---
title: "Economy events for Credits sources and sinks"
tags: [research, roblox, analytics, economy]
date: 2026-10-25
status: research-complete-implementation-false
---
# Economy events for Credits sources and sinks

**Purpose.** Track every way Credits enter and leave the SMASH economy using Roblox's Economy dashboard, so inflation, grinding exploits and pricing problems are visible.

## Mechanism
Roblox Economy events:
- `AnalyticsService:LogEconomyEvent(player, flowType, currency, amount, balanceAfter, transactionType, itemSKU?)`.
- Flow type: `Source` (gain) or `Sink` (spend). Amount is always positive.
- Default transaction types: `IAP` (Robux purchase), `TimedReward` (daily bonus), `Onboarding` (welcome bonus), `Shop` (source or sink), `Gameplay` (source or sink), `ContextualPurchase` (sink). Custom names allowed.
- Up to five currencies; up to three custom fields for breakdowns.
- Server-only, published games only.
- Dashboard charts: total sources vs sinks (net should hover near zero; if it grows, add sinks), average wallet balance for all, payers and non-payers (growing balances, especially for payers, mean sinks are missing), top sources and sinks.

Roblox's Balance virtual economies page adds expected-value estimates before events and recommends event-only currencies to protect the main economy ([63](63%20Events%20with%20their%20own%20currency%20and%20shop.md)).

## Application to Smash Universe
Map SMASH's Credits flows ([Match flow](../../SMASH%20Systems/Match%20flow.md), [Daily and weekly quests](../../SMASH%20Systems/Daily%20and%20weekly%20quests.md), [Daily shop and character packs](../../SMASH%20Systems/Daily%20shop%20and%20character%20packs.md), [Economy shop and skins](../../SMASH%20Systems/Economy%20shop%20and%20skins.md)):

| Flow | Type | SKU / field |
| --- | --- | --- |
| Starting 900 | Onboarding source | `Start` |
| Round complete 75, win 125, player KO 25, training AI KO 100, zombie waves | Gameplay source | field `reason` |
| Daily 150/175, weekly 300/350 | TimedReward source | `Daily`, `Weekly` |
| Duplicate refund 150 | Gameplay source | `DupeRefund` |
| Robux credit packs 2,500 / 7,000 / 15,000 / 32,000 | IAP source | product SKU |
| Character Pack 1,750 | Shop sink | `CharacterPack` |
| Daily skins 650-1,500 | Shop sink | skin id as field, not SKU per skin if many |
| Admin grants | custom `Admin` source | exclude from analysis |

Questions this answers: what share of Credits spent on packs came from IAP versus gameplay (key to the paid-random-item question, [51](51%20Character%20Pack%20paid%20random%20item%20audit.md)); whether payers sit on growing balances (need more sinks or better items); whether a single source (training AI KO at 100, the largest per-action reward) is being farmed.

## Failure checklist
- [ ] Balance-after value not the real saved balance (log after the profile write succeeds).
- [ ] Admin or staff grants counted as gameplay.
- [ ] Training AI KO farming not visible because sources are lumped.
- [ ] Events logged on purchase prompt rather than on receipt processing.
- [ ] A new event adds a source with no matching sink.

## Sources
- Roblox, Economy events: https://create.roblox.com/docs/production/analytics/economy-events. Read in full.
- Roblox, Balance virtual economies (data to track; resource planning; sinks): https://create.roblox.com/docs/production/game-design/balance-virtual-economies. Read in full.
- Local: as listed, plus [Currency sources and sinks as a ledger](../../Development%20Studies/Economy%20and%20progression/Currency%20sources%20and%20sinks%20as%20a%20ledger.md), [Quest rewards and unintended farming](../../Development%20Studies/Economy%20and%20progression/Quest%20rewards%20and%20unintended%20farming.md).

## Evidence limits
Whether the training AI KO reward is reachable in the public build was not checked. Nothing is logged yet.

## Next exercise
Write the exact call sites (server function names) for each flow in the table as an implementation brief.

Related: [Track L index](INDEX.md) · [42 Funnels](42%20Funnels%20for%20onboarding%20shop%20and%20packs.md) · [53 Expected value pricing](53%20Direct%20purchase%20priced%20by%20expected%20value.md) · [63 Event currency](63%20Events%20with%20their%20own%20currency%20and%20shop.md)
