> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: research
status: proposals-only (no code, nothing built or sold; owner approves every item)
updated: 2026-10-22
order: ORDER 2026-10-22c row R1
tags: [ufo-for-eggs, retention, research]
---
# Genre retention research 2026-10-22 (R1)

Read-only. Games covered: Steal an Egg, Steal a Brainrot (SaB), Grow a Garden (GaG), Pet Simulator 99 (PS99).

## Evidence quality (be honest)
Web search found almost no primary material. DevForum threads, BIG Games and Do Big Studios interviews, and Roblox retention benchmarks did not come up. Reliable items are marked (P) = primary or reputable press, (F) = fan wiki or guide site, (G) = generic design theory, (I) = my inference. Treat (F), (G) and (I) as hypotheses to test with our own D1/D7 funnels, not facts. Nothing here is a number we can quote as a benchmark.

## What the sources actually say
| Topic | Finding | Src |
|---|---|---|
| Update cadence | GaG: studio Splitting Point added a live service and weekly updates at about 500 CCU; the developer later said weekly events were too hard to keep fresh and moved to "depth" updates with fewer events | P: [GamesBeat interview](https://gamesbeat.com/janzen-madsen-interview/), [Wikipedia GaG](https://en.wikipedia.org/wiki/Grow_a_Garden) |
| Offline progress | GaG: plants keep growing while players are away. SaB: brainrots keep earning while offline, and that is the "come back" reason | P: GamesBeat; F: [SaB creator guide](https://rowatcher.com/games/9787206684/be-a-lucky-block) (page is not about SaB; low trust) |
| Core loop | SaB: buy from a conveyor, passive income, buy rarer ones, steal from others, rebirth for permanent stats. Press calls the loop simple and "addictive" | P: [Wikipedia SaB](https://en.wikipedia.org/wiki/Steal_a_Brainrot) |
| Steal and defend | SaB base has a shield button (temporary theft protection) plus traps and gear. Polygon called the paid gear pay-to-win | P: Wikipedia SaB |
| Events as spikes | SaB "admin" events with exclusive characters: Extinct Event (Sep 2025) peaked 24M CCU; cross-game "admin war" with GaG and a Jan 2026 concert drew record counts. CCU rises on update days then falls | P: Wikipedia SaB; F: [pocketgamer.biz](https://www.pocketgamer.biz/robloxs-steal-a-brainrot-becomes-first-game-to-surpass-25m-concurrent-players) |
| Variable reward | GaG weather drives mutation rolls on crops (about x2 up to x150); admin-triggered weather is unpredictable and server-wide; event-only mutations make urgency | F: [pockettactics](https://www.pockettactics.com/grow-a-garden-mutations), [deltiasgaming](https://deltiasgaming.com/?p=203882) |
| Limited items | PS99 runs a dense event calendar; limited Huge pets earned through event challenges; over 2,000 pets to collect | F: [rowatcher PS99](https://rowatcher.com/games/3317771874) |
| Daily streak | 7-day login streak with rare pet on day 7 gives a concrete return reason | F: [rolearn case study](https://rolearn.dev/case-studies/simulator-500-to-50k) (not clearly PS99) |
| Collection | Collection layers (pets, badges, a visible long-term goal like a rare pet) support long-term retention; rebirth is "make or break" for depth | G: [creation.dev](https://www.creation.dev/learn/how-to-make-simulator-roblox) |
| Notifications | Roblox: Experience Notifications go to opted-in 13+ users; must be personal, progress-based (example "2 races from finishing the weekly challenge"), not ad-like; updates announce max 1 per 3 days, 60 chars (checked 2026-10: personalized = 13+ opted-in, 1 per user per day, 99-char strings; under-13 get update announcements only; source: https://create.roblox.com/docs/production/promotion/audience-engagement) | P: [Roblox docs](https://create.roblox.com/docs/production/promotion/experience-notifications) |
| Retention metrics | Roblox says focus on D1 and average session time first; D1/D7/D30 definitions | P: [Roblox analytics docs](https://create.roblox.com/docs/en-us/production/analytics/retention.md) |
| Revenue | Already covered in [[Revenue Scan 2026-10-22]] (passes, skips, cash packs, season pass 749-849 in GaG) | P/F |
| Virality | SaB spread through TikTok and YouTube clips of steals and kids' reactions | P: Wikipedia SaB |
| Session length | No source found. Inference: the loop is "income ticking plus a goal always 1-5 min away", so a session ends only when the player runs out of a visible next goal | I |

## Our game today (from DECISIONS.md, STATUS.md tail, code)
Have: passive pen income plus offline income (capped 2 h x 25 %, "Offline x3" product), Helper idle trips, Index with per-species rewards and zone Thrust, rebirth chain (25 in about 15 h), 31-day Daily, playtime gifts every 2 min or less to 2 h, Spin Wheel with free spin, codes, leaderboards with podium, server events (Meteor etc.) with event bed, randomness design (size to x100, Diamond and event mutations, Lucky Zone, Mystery Eggs, Golden Guardian), Friend Boost +10 % per friend, Experience Notifications (hatched, free spin; 1 per day, owner setup pending), weekly limited skin plus first-buy +50 % plus pass bundle (owner approved, Ids pending), Event Egg 49.

Rejected or ruled out, so NOT proposed: Egg Pass / season pass, UFO trails shop, Slow Mode, auto-movement or autopilot escape, dedicated scores or "NEW BEST" banners, post-catch Speed hint or GO button, selling escapes / zone unlocks / shields / guardian slow, Terrain or mountains and baseplate outskirts, coloured tutorial beams, money-boost HUD row, Quests (H4 removing) and Mails (H2 removing), stealing and PvP and trading (out of release 1), real-money paid random without odds plus PolicyService.

## Ranked proposals
Effort: L = under a day of one seat, M = 1-3 days, H = multi-day. Rule check = against DECISIONS.md rejections, kid-safety, Roblox policy.

| # | Idea | Why it works (source) | Do we have it? | Effort | Rule check |
|---|---|---|---|---|---|
| 1 | Zone Index set bonuses shown as a "missing species" board with silhouettes and "4/7, one more!" on the Index tab and a HUD chip | Collection with a visible near goal drives long play (G creation.dev; our own TAE Index copy plan R3 in the Retention Plan) | PARTIAL: per-species reward + Index Thrust exist; set-completion income bonus and near-goal nudge unconfirmed | L-M | PASS: progression only, no random, no sale. Use fixed, shown numbers |
| 2 | "Come back" offline banner on join: "Your helper brought N eggs, plus $X while away" with one CLAIM button (celebratory, never guilt) | Offline growth is the one retention hook all sources name (P GamesBeat GaG; F SaB) | PARTIAL: offline income and Helper trips exist; banner clarity and a clear "you were away N h" reveal unconfirmed | L | PASS: no countdown pressure, no loss language. Keep cap |
| 3 | Event cadence calendar: one named server event every 1-2 days plus one bigger weekend event with an event-only species and a visible "next event in" timer; reuse UfoEventServer | SaB spikes on events with exclusive characters (P Wikipedia); GaG weather = shared variable reward (F). GaG dev warns weekly events are hard to keep fresh (P), so keep events cheap, data-driven | PARTIAL: events live (Meteor etc.), Event Egg coded; no calendar or rotation | M | PASS: events never touch guardians. Paid Event Egg needs odds shown and PolicyService (coded) |
| 4 | Event-only mutation or "weather" on the egg roll (visible banner "Meteor Shower: Meteor mutation x1.5 for 10 min") | Weather mutations are GaG's core variable reward, x2 up to x150 (F) | PARTIAL: Diamond plus event-only mutations in Randomness Design; confirm every event has one tell and a shown multiplier | L-M | PASS: server decided, free, odds shown |
| 5 | Limited-time hub pedestal animal or weekly skin with real "leaves in N days" timer and stock counter | PS99 limited Huge pets (F); SaB event characters (P) | PARTIAL: weekly limited skin approved and built; named limited animal pedestal is an owner call (STATUS 2026-10-21) | M | PASS if cosmetic or fixed-odds free path. Timer must be real, no fake scarcity; paid random = odds + PolicyService |
| 6 | Progress-based notifications: add 1-2 strings tied to a near goal ("Your Thrust goal is almost ready", "New event is live") inside the 1 per day cap | Roblox docs say personal, progress-based beats generic (P) | PARTIAL: hatched and free-spin strings built; owner has to create strings in Creator Hub | L | PASS: 13+ only, opt-in only, no ads text, no spam. Never to under-13s |
| 7 | Friend and server social loop: "Friends online +N%" already; add a gentle "visit a friend's plot" button and a shared server goal bar (all players hatch 100 eggs, everyone gets a reward) | SaB's steal drama made clips and social talk (P); we cannot steal, so use co-op instead | PARTIAL: Friend Boost and plot visibility exist; shared goal does not | M | PASS: no stealing, no PvP, no trading. Chat unaffected. Shared goal reward free and cosmetic or income minutes |
| 8 | Rebirth feel pass: show the "Rebirth ready!" pulse, next multiplier, and what stays kept; cheap "skip" ladder already priced | Rebirth is the depth engine in SaB (P) and GaG-style sims (G) | HAVE core (chain 25 in about 15 h); presentation polish and kept-list clarity unconfirmed | L | PASS: skips already approved and priced. No new product |
| 9 | Daily streak with a visible Day-7 exclusive (Moonbeam Saucer) and a one-time "streak saver" earned by playing, not sold | Day-7 rare prize gives concrete return reason (F rolearn) | PARTIAL: 31-day Daily and Day-7 skin planned; confirm the missed-day rule is gentle (our plan resets to Day 1) | L | CAUTION: a Robux-sold streak saver is a loss-aversion pressure aimed at kids; do not sell it. Free-earned saver only |
| 10 | Session-end hook: when a player opens Shop or leaves, show "next goal: X, ~N min" using the existing next-goal logic, but only in Pets/Index, never as a post-tutorial banner | Always a goal 1-5 min away is the inferred length trick (I) | HAVE nextGoal() but it is unused since the owner removed the banner (STATUS V92 finding) | L | CAUTION: owner removed the post-tutorial objective banner and rejected the post-catch hint. Place only in a menu the player opens |
| 11 | Mystery or Lucky egg moment ("Lucky Zone today", luck rings) polished with a loud, short reveal | Variable rewards plus fast feedback are the genre's reward cycle (G, F) | HAVE (Randomness Design); verify reveals feel big | L | PASS as designed |
| 12 | Pass Bundle, first-buy +50 %, weekly skin, Event Egg 49 | Wait-skips and x2 income lead in all sibling games (Revenue Scan) | APPROVED, Ids pending owner | L | PASS: cosmetics, income, skips only; no escapes or zones; free path remains |

## Kid-safe revenue tactics (carry-over rules)
- Sell time-skips, x2 income, cosmetics, bundles with an honest saving. Never sell escapes, zone unlocks, shields or guardian slow.
- Paid random only with odds shown and PolicyService blocking restricted players. No fake countdowns, no fake strike-through prices, no "last chance" shaming, no loss-aversion saver products.
- Notifications: opt-in, 13+, personal progress text, 1 per day.
- Polygon's criticism of SaB as pay-to-win (P Wikipedia) is the warning: keep skill (timing, Flight Speed) outside the paywall except the owner-approved Thrust/Speed steps.

## Suggested order to try (cheap first)
2, 10, 8, 4 (all L, mostly UI or data), then 3 and 6 (events calendar plus one extra notification string), then 1, 5, 7, 9.
Measure each against D1, D7 and average session time in the existing Analytics Plan funnels. If D1 does not move, drop it.

## Open questions for the owner
1. Named limited animal pedestal (proposal 5): yes or no, and which price if paid.
2. Shared server goal (proposal 7): yes or no.
3. Day-7 missed-day rule: keep reset to Day 1, or free earned saver.
