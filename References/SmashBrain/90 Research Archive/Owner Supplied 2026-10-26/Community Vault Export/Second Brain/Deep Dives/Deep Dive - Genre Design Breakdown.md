> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [deep-dive, type/genre, game-design, monetization]
created: 2026-10-23
---
# Deep Dive - Genre Design Breakdown

**What this is:** a side-by-side breakdown of four big Roblox genres: **Tycoon, Simulator, Obby and Tower Defense**. For each one: the core loop, what brings players back, how it makes money with game passes and developer products, and the classic mistakes. It ends with the official platform rules that apply to all of them.
**Gap it fills:** the vault has screenshot layout notes (a_classic_genre_layouts) and a monetization skill hub, but no design-level comparison. Design advice here is general game-design reasoning unless it says **(official)**. In that case it comes from Roblox's own docs.

## Quick comparison
| | Tycoon | Simulator | Obby | Tower Defense |
|---|---|---|---|---|
| Core loop | earn → buy → earn faster | collect → sell → upgrade → rebirth | jump → checkpoint → next stage | build → defend wave → earn → upgrade |
| Session goal | finish the plot | next rebirth / next zone | beat the next stage | clear the next wave or map |
| Skill or time? | time | time (+ some luck) | skill | strategy |
| Social hook | show off your plot | leaderboards, trading pets | racing friends, speedruns | co-op on the same map |
| Main risk | runs out of content | numbers feel meaningless | too hard too early = quit | waves feel samey |
| Worked build in vault | [[Deep Dive - Tycoon From Baseplate to Publish]] | [[Deep Dive - Simulator Collect Sell Rebirth Loop]] | Guide - Obby Checkpoint System | [[Deep Dive - Tower Defense Waves and Targeting]] |

## Tycoon
- **Loop:** each purchase raises income or opens the next purchase. The player always sees the next button and its price.
- **Pacing:** the first purchases should take seconds, the middle ones minutes, the last ones a session or two. Expensive late items should change something you can *see* (new floor, vehicle, big machine).
- **Retention:** rebirth/prestige (start over with a multiplier), a second plot theme, and offline earnings if you save a timestamp.
- **Monetization:**
  - *Game passes* (one-time, permanent): 2x cash, auto-collect, VIP area, a special dropper.
  - *Developer products* (buy again and again): cash packs, skip-a-button.
- **Mistakes:** no goal after the last button; buttons hidden behind each other; cash so slow that the 2x pass feels required.

## Simulator
- **Loop:** click → backpack full → walk to sell → buy a bigger backpack/tool → repeat, then rebirth.
- **Pacing:** costs grow geometrically (each upgrade costs a fixed % more). Rebirth must feel worth it: the second run should go clearly faster.
- **Retention:** new zones locked behind rebirths, pets and eggs, limited-time events, trading.
- **Monetization:**
  - *Passes*: 2x coins, +storage, auto-click, sell anywhere, extra pet slots.
  - *Products*: coin/gem packs, boosts (e.g. 2x for 15 min), eggs.
  - **(official)** Eggs bought with Robux, or with currency bought with Robux, are **paid random items**. See the rules section below.
- **Mistakes:** income outgrowing costs (numbers stop meaning anything); a pay-to-win gap so big that free players quit.

## Obby
- **Loop:** stage → checkpoint → stage. Short, clear, instant respawn.
- **Pacing:** a difficulty sawtooth. Hard section, then an easy "rest" stage. Teach a new obstacle safely before using it in a hard way.
- **Retention:** stage counter on the leaderboard, timers for speedrunners, unlockable trails/skins at milestones, new stage packs as updates.
- **Monetization:**
  - *Passes*: speed/jump coil, trails, VIP lounge.
  - *Products*: **skip stage** (the classic), respawn shields.
  - Keep "skip stage" priced so that it's a convenience, not the only way through.
- **Mistakes:** unfair invisible kill parts; losing progress because checkpoints weren't saved; a first stage that's already hard.

## Tower Defense
- **Loop:** place towers → wave → earn in-match cash → upgrade/place more. Between matches: unlock towers with a meta currency.
- **Pacing:** each wave adds one new problem (fast enemies, armored, flying, bosses) that a certain tower answers. Strategy comes from matching towers to problems.
- **Retention:** new maps, harder modes, tower unlocks, co-op, daily challenges.
- **Monetization:**
  - *Passes*: extra tower slot, 2x speed button, a premium tower (careful: keep it a side-grade).
  - *Products*: meta-currency packs, revive/continue after a loss.
  - Paid "summon a random tower" crates count as **paid random items (official)**.
- **Mistakes:** one tower that beats everything; waves that are just "more HP".

## Platform rules that apply to every genre (official)
From Roblox's monetization docs (checked 2026-10-23):
- **Game passes** are one-time purchases with permanent benefits. **Developer products** can be bought many times. **Subscriptions** give recurring benefits for a monthly fee. **Private servers** can be free or charge a monthly Robux fee (Roblox Plus subscribers get paid private servers at no cost, and the creator still earns based on their time there).
- **Grant developer products in `ProcessReceipt`**, not in `PromptProductPurchaseFinished`. Roblox checks the implementation on an ongoing basis. Products with a broken one stop showing outside your game.
- **Purchase data isn't recorded for you.** Save what players bought (DataStoreService or similar).
- **Honest selling:** discounts must be genuine and fair. Don't fake scarcity, and don't use countdown timers that restart. Don't mislead or pressure players.
- **Paid random items** (eggs, crates, spins, luck boosts bought with Robux or Robux-bought currency): you **must show every possible outcome and its odds as percentages that add up to 100%** before purchase. Use `PolicyService:GetPolicyInfoForPlayerAsync()`. If `ArePaidRandomItemsRestricted` is true for a player, give them another path (earnable for free, fixed order, direct purchase, or hidden). If `IsPaidItemTradingAllowed` is false, they can't trade paid items.
- **Players to design for:** "tourists" hop between games and like instant-effect items. "Locals" stay and want long-term value (e.g. a season pass).
- **Live ops:** weekly updates are ideal, monthly at minimum. Give each update a **theme**. Players also respond badly to timers you pay to skip ("appointment mechanics").
- **Payouts:** the old Engagement-Based Payouts program was replaced by **Creator Rewards** on July 24, 2025. Rewards are based on daily engagement and audience expansion.

## How to choose your first genre
- **Want to learn building?** Obby. Little code, lots of level design.
- **Want to learn scripting systems?** Tycoon. Buttons, saving and a clear loop.
- **Want to learn economy math?** Simulator.
- **Want a challenge with AI and balancing?** Tower defense.

## Related
- Skill - Game Design
- Skill - Monetization
- skill_game_design
- skill_progression_economy
- skill_monetization
- h_virtual_economy_balancing
- h_live_ops_events_updates
- h_quest_onboarding_design
- Guide - Game Passes and Developer Products Shop
- [[Deep Dives Index]]

## Sources
- https://create.roblox.com/docs/production/monetization (strategies, tourists/locals, live ops, presenting products)
- https://create.roblox.com/docs/production/monetization/passes
- https://create.roblox.com/docs/production/monetization/developer-products
- https://create.roblox.com/docs/production/monetization/subscriptions
- https://create.roblox.com/docs/production/monetization/private-servers
- https://create.roblox.com/docs/production/monetization/paid-random-items
- https://create.roblox.com/docs/production/monetization/engagement-based-payouts (deprecation notice)
- https://create.roblox.com/docs/creator-rewards
- https://create.roblox.com/docs/reference/engine/classes/MarketplaceService (ProcessReceipt)
- https://create.roblox.com/docs/reference/engine/classes/PolicyService (GetPolicyInfoForPlayerAsync)
