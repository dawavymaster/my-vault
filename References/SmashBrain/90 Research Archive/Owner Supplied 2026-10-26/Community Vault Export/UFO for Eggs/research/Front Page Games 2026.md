> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: research
updated: 2026-10-17
seat: research
---
# Front Page Games 2026: what works, applied to UFO for Eggs

Tags: **[DOC]** official doc (URL), **[DATA]** public numbers (source), **[COMMUNITY]** creator/third-party opinion, **[SPECULATION]** my inference. Honest gap: Roblox publishes NO numeric retention/ARPPU/PTR benchmarks, and I found no credible public starter-pack conversion data. Third-party "benchmarks" disagree with each other, so none are used as targets.

## 1. Retention and onboarding
- Roblox ranks Recommended-for-You mainly on play-through rate, then first-play bounce (sessions under 60 s and 61-180 s), play days per user (D1, D2-7, D8-28), playtime (capped 60 min/user/day), then co-play, spend days, Robux per user. Signals are per-user averages. **[DOC]** https://create.roblox.com/docs/en-us/production/promotion/discovery
- Fun within 5 minutes; short contextual prompts instead of long tutorials; starter items/currency; short/mid/long-term goals; test on many devices. **[DOC]** https://create.roblox.com/docs/en-us/production/analytics/engagement
- Onboarding: teach essentials, get to fun fast, end with a deliberate joy moment; keep early XP thresholds low; A/B test steps (short dialogue vs guided arrow) and starter currency with Experiments, ship the winner via Configs. **[DOC]** https://create.roblox.com/docs/en-us/production/game-design/onboarding
- D1 levers: core loop, FTUE, performance. D7: progression, goal balance, variety. D30: end-game systems, small updates every 2-4 weeks, big ones every 2-3 months, social mechanics (trading, leaderboards). **[DOC]** https://create.roblox.com/docs/en-us/production/analytics/retention
- Monetization page says weekly updates are ideal, monthly the bare minimum. **[DOC]** https://create.roblox.com/docs/en-us/production/monetization
- Third-party tiers (D1 20-30% average, 35%+ top) conflict across sites; treat as unreliable. **[COMMUNITY]** https://www.creation.dev/blog/roblox-player-retention
- Layer onboarding across sessions; first objective achievable in 10-15 s. **[COMMUNITY]** (same source)

## 2. What the 2026 top sims do
- Steal a Brainrot (released 2025-05-16, DoBig Studios): buy from a conveyor, passive income, steal from others, rebirth, frequent limited events. Peak 25.4M CCU Oct 2025. Criticized as pay-to-win. **[DATA]** https://en.wikipedia.org/wiki/Steal_a_Brainrot
- Grow a Garden peaked 22.3M CCU (Aug 2025), then an exploit cut CCU about 99.8%; Fish It reached 2.7M peak; Bee Swarm (2018) still draws 65-145k daily by avoiding aggressive monetization. Claimed reasons: instant start, deep optimization, idle/offline progress, rarity chase, social play. **[COMMUNITY]** https://rowatcher.com/news/the-simulation-takeover-why-casual-sims-rule-roblox-in-2026 (figures unsourced there; treat as indicative)
- I could not find public numbers for Throw an Egg. Owner screenshots (OVH_01..12) are the only evidence: side Starter Pack at 18 Robux, X2 Speed 3-minute offer, Spin, offline "2x for Robux" window, per-upgrade Robux skip. **[DATA]** owner images, no sales numbers.
- Pattern across them: [SPECULATION] fast first reward, offline earnings, collection index, event cadence, visible friend/boost bonuses.

## 3. Presentation, feel, discovery, performance, mobile, accessibility
- Thumbnails must reflect real gameplay; mismatched content/metadata reduces exposure; up to 5 thumbnails per event. Roblox gives no icon specs. **[DOC]** discovery URL above.
- Heavy textures/meshes hurt; test devices and platforms. **[DOC]** engagement URL above.
- MicroProfiler (Ctrl+F6, also on mobile via IP/port) for frame spikes; `debug.profilebegin` labels. **[DOC]** https://create.roblox.com/docs/en-us/studio/microprofiler
- Game feel (pop tweens, shine on claim, coin pickups), tap targets 44 px+, safe-area, colourblind-safe rarity (shape + colour). **[SPECULATION]**, best practice not verified in a doc.
- Multiplayer: "design for social and group play" **[DOC]** engagement URL; visible boosts from friends fit 5-player servers. **[SPECULATION]**

## 4. Monetization facts
- Passes = one-time; developer products = repeatable; you must record product purchases yourself (DataStore). Discounts must be real; no fake scarcity or auto-resetting countdowns; avoid pushy copy ("View Item" not "GET IT NOW"); use PolicyService. **[DOC]** https://create.roblox.com/docs/en-us/production/monetization
- Paid random items: show every outcome with numeric odds before purchase (also for keys/spin tickets bought with Robux); odds sum to 100%; check `PolicyService:GetPolicyInfoForPlayerAsync()` fields `ArePaidRandomItemsRestricted` and `IsPaidItemTradingAllowed`; restricted users get a free path, predetermined order, or direct purchase priced at expected value. **[DOC]** https://create.roblox.com/docs/en-us/production/monetization/paid-random-items
- Subscriptions: min 49 Robux, 70% payout, price changes limited. **[DOC]** https://create.roblox.com/docs/en-us/production/monetization/subscriptions
- Creator Hub defines payer conversion as the share of DAU who pay, ARPPU as revenue per payer; no benchmarks. **[DOC]** https://create.roblox.com/docs/en-us/production/analytics/monetization
- Creator-side take on passes cited as 30% fee. **[COMMUNITY]** https://rowatcher.com/news/devex-math-in-2026-what-you-actually-take-home-per-1-000-players
- Players left Fisch over aggressive microtransactions. **[COMMUNITY]** rowatcher link in section 2.

## 5. Monetization plan (all price numbers are [SPECULATION]; tune with Experiments)
**Starter Pack** (one-time developer-product-gated, saved flag; a gamepass-style permanent purchase record):
- Contents: 1 guaranteed named common-to-uncommon animal shown in the offer (not a random roll), 25 min x2 Cash boost, 5,000 starting cash, a cosmetic UFO trail, and 1 free Spin. No escapes, flight speed, zone unlocks, or thrust.
- Price: **49 Robux**. Reasoning: owner reference shows an 18 Robux entry; 18-25 is the "first purchase" tier, and a pack that includes a visible animal needs room for value ("3X value" framing only if it is true by listed contents). 49 stays under the 49-Robux subscription floor Roblox itself uses as minimum, and low enough for a child's first buy. Run an Experiment at 25 / 49 / 99.
- Shown: after the player's first successful hatch/escape (ends the "joy moment"), then as a HUD side tile under the right buttons. Hide forever after purchase; never reset a countdown; if a timer shows, make it real and per-account, not repeating.

**Side offers (HUD right column):**
1. x2 Cash, 15 min (repeatable product, ~19 Robux; also earnable free via Gift).
2. x2 Hatch speed, 10 min. Note: the TAE "X2 Speed" is walk speed; our flight speed is forbidden to sell, so do not copy it literally.
3. Offline earnings x2 on the Welcome-back window (OVH_10), ~1 product per claim.
4. Skip-wait on a hatch timer.
5. Lucky egg offers only with listed odds and PolicyService fallback.
Lead decision needed: does "Thrust training boost" count as selling flight power? Recommend NO.

**Gamepasses (permanent):** Auto-collect, x2 Cash (permanent), +1 equip slot, VIP chat tag/cosmetic trail, Extra egg storage.
**Developer products (repeatable):** timed boosts, cash packs scaled to current income, spin tickets (odds shown), rebirth skip (cosmetic-pacing only, not escape power), revive/retry cosmetic.
**Never sold:** escapes, flight speed, zone unlocks, thrust.

## Top 15 actions for UFO for Eggs (ranked)
1. Reach the first fun moment (launch + grab) inside 60-90 seconds; no walls of text. [DOC engagement/onboarding; bounce signals in discovery]
2. Guaranteed free first escape success + first animal hatch in session 1. [DOC onboarding "joy moment"; SPECULATION on tuning]
3. Contextual one-line prompts with a guided arrow, not a modal tutorial; A/B it. [DOC onboarding]
4. Show goals constantly: next zone, next index reward, gift timer. [DOC onboarding/engagement]
5. Reward cadence: a claimable thing every 1-3 minutes (gift, spin, index claim). [SPECULATION]
6. Offline earnings with a clear welcome-back window. [COMMUNITY sims article]
7. Index by mutation with collect-N rewards (owner spec); end-game depth for D7/D30. [DOC retention]
8. Ship content every 2-4 weeks, event weekly. [DOC retention/monetization]
9. 5-player servers: visible friend boost, co-play moments. [DOC engagement; SPECULATION]
10. Starter Pack after first win, 49 Robux, Experiment 25/49/99. [SPECULATION]
11. Side offers: x2 Cash and x2 Hatch (no speed/escape sale). [DOC ethics; owner constraints]
12. Odds screen + PolicyService on every paid random product. [DOC paid-random-items]
13. Honest discounts and timers, neutral CTA copy. [DOC monetization]
14. Thumbnails showing the actual UFO-abducts-egg moment; 5 thumbs; icons readable at small size. [DOC discovery]
15. Profile on a low-end phone with MicroProfiler; cap meshes/textures; watch the 5-minute retention chart after each update. [DOC microprofiler/engagement]

## Real-data rule
Use Creator Dashboard (First Session Retention, D1/D7/D30, payer conversion, ARPPU) after launch; do not quote any figure here as UFO's target.
