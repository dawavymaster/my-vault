---
title: "Track L: game design, balance, progression and live ops"
tags: [index, research, design, balance, liveops, monetization, campaign]
date: 2026-10-25
status: research-complete-implementation-false
---
# Track L: game design, balance, progression and live ops

Wave 2 of the [Claude research campaign](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md). 71 notes on how to balance a 60-140 hero Roblox fighter, onboard and keep players, grow on Roblox's discovery system, monetise ethically within Roblox policy, and run updates, events and a community. It builds on, and links to rather than repeats, the [14 Studio Production/Knowledge/Development](../../../14%20Studio%20Production/Knowledge/Development/INDEX.md) economy, game design and analytics notes, the [Player Experience and Production lane](../../Studio%20Mastery/Player%20Experience%20and%20Production/INDEX.md) and Track A's frame data.

**Evidence states.** Roblox Creator docs were read in full from the official docs tree (fetched 2026-10-25, docs dated 2026-10-23). Sirlin's four balance articles, Schreiber's Game Balance Concepts (Level 8 in depth), SmashWiki mechanics pages, Infil's glossary, Glicko-2 and two Game AI Pro chapters were read directly. Riot, Blizzard, FTC, PEGI and Discord pages were read through page summaries. Fan sites and news are labelled leads. Every SMASH recommendation is a proposal; nothing was changed in Studio.

**Start here:** a balance question -> [27 Balance spreadsheet template](27%20Balance%20spreadsheet%20template.md) and [P1 in the prompt pack](71%20Claude%20prompt%20pack%20for%20design%20and%20live-ops%20decisions.md). A shop or pack question -> [51 Character Pack audit](51%20Character%20Pack%20paid%20random%20item%20audit.md) first. Planning updates -> [66 Live-ops calendar template](66%20Live-ops%20calendar%20template.md).

## Highest-priority findings
1. **Character Packs are likely paid random items** once Robux credit packs are live, because packs accept Robux-purchasable Credits. Roblox then requires numeric odds before spending, a `PolicyService.ArePaidRandomItemsRestricted` path, and a matching maturity questionnaire answer: [51](51%20Character%20Pack%20paid%20random%20item%20audit.md).
2. **The admin PACK LUCK slider** changes a player's odds without changing displayed odds; restrict it to staff or admin-granted Credits: [52](52%20Pack%20luck%20pity%20and%20per-player%20odds.md).
3. **Rarity must stay a collection tier, never a power tier**, or pack-locked heroes become pay-to-win: [29](29%20Rarity%20is%20a%20collection%20tier%20not%20a%20power%20tier.md).
4. **FFA needs FFA metrics**: neutral win rate is about 1/6, not 50%, and hundreds of human rounds per hero are needed before acting: [18](18%20Win%20rate%20and%20pick%20rate%20analogues%20for%20FFA.md), [20](20%20Sample%20size%20confidence%20and%20when%20to%20act.md).
5. **Roblox ranks on organic RFY users' first-session bounce, play days and playtime (capped at 60 min/day)**, so the first 61-180 s of SMASH matter most: [36](36%20How%20Roblox%20recommendations%20rank%20a%20game.md), [37](37%20Play-through%20rate%20and%20first-play%20bounce.md).
6. **IP and real-person likeness exposure** in the crossover roster is a live-ops risk worth managing in marketing: [50](50%20IP%20and%20real-person%20likeness%20risk%20in%20a%20crossover%20roster.md).

## A. Fighting-game balance foundations
- [Balance means viable options and fair starting picks](01%20Balance%20means%20viable%20options%20and%20fair%20starting%20picks.md): read first for the definition every other note uses.
- [Frame advantage as a design lever](02%20Frame%20advantage%20as%20a%20design%20lever.md): read when tuning M1 strings, parry and grab outcomes in seconds.
- [Risk and reward ledger for every move](03%20Risk%20and%20reward%20ledger%20for%20every%20move.md): read before changing any move's damage or speed.
- [Yomi layers and counters for every threat](04%20Yomi%20layers%20and%20counters%20for%20every%20threat.md): read when an option feels unanswerable or pointless.
- [Self-balancing failsafes in the combat system](05%20Self-balancing%20failsafes%20in%20the%20combat%20system.md): read before writing a hero-specific fix.
- [Checkmate, lame-duck and the G ultimate](06%20Checkmate%20lame-duck%20and%20the%20G%20ultimate.md): read when tuning ultimate charge, warnings and cinematic length.
- [Local versus global balance in FFA](07%20Local%20versus%20global%20balance%20in%20FFA.md): read for dogpiles, kill stealing, turtling and assists.
- [Character archetypes for a 60-hero roster](08%20Character%20archetypes%20for%20a%2060-hero%20roster.md): read when planning or classifying heroes.
- [Why tier lists form and how to manage them](09%20Why%20tier%20lists%20form%20and%20how%20to%20manage%20them.md): read before running a tier poll or reacting to one.
- [Perceived power versus measured power](10%20Perceived%20power%20versus%20measured%20power.md): read when complaints and data disagree.
- [Nerf psychology and buff-first tuning](11%20Nerf%20psychology%20and%20buff-first%20tuning.md): read to choose the direction and size of a change.
- [Counter-matchups without special-case fixes](12%20Counter-matchups%20without%20special-case%20fixes.md): read when one hero hard-counters another.
- [Comeback mechanics without resentment](13%20Comeback%20mechanics%20without%20resentment.md): read before adding help for losing players.
- [Combo length, hitstun and escape in FFA](14%20Combo%20length%20hitstun%20and%20escape%20in%20FFA.md): read for the control budget and the 2 s target.
- [Execution accessibility and one-button specials](15%20Execution%20accessibility%20and%20one-button%20specials.md): read for aim assist and mobile parity.
- [Exploring design space across many kits](16%20Exploring%20design%20space%20across%20many%20kits.md): read when kits start to look alike.
- [Roster size and matchup math](17%20Roster%20size%20and%20matchup%20math.md): read to plan release slices and testing.

## B. Data-driven balance
- [Win rate and pick rate analogues for FFA](18%20Win%20rate%20and%20pick%20rate%20analogues%20for%20FFA.md): read to pick per-hero metrics and watch lines.
- [Skill bands before win rates](19%20Skill%20bands%20before%20win%20rates.md): read before reading any pooled hero number.
- [Sample size, confidence and when to act](20%20Sample%20size%20confidence%20and%20when%20to%20act.md): read before acting on data.
- [Correlation traps in hero statistics](21%20Correlation%20traps%20in%20hero%20statistics.md): read when a rare or free hero's numbers look odd.
- [Balance telemetry with AnalyticsService](22%20Balance%20telemetry%20with%20AnalyticsService.md): read before planning any analytics event.
- [Hidden skill rating with Elo and Glicko-2](23%20Hidden%20skill%20rating%20with%20Elo%20and%20Glicko-2.md): read before building skill bands or ranked.
- [Matchmaking signals and server scoring](24%20Matchmaking%20signals%20and%20server%20scoring.md): read before changing who meets whom.
- [Patch cadence: hotfix, minor and major](25%20Patch%20cadence%20hotfix%20minor%20and%20major.md): read when scheduling balance changes.
- [Patch notes that explain intent](26%20Patch%20notes%20that%20explain%20intent.md): read when writing any update note.
- [Balance spreadsheet template](27%20Balance%20spreadsheet%20template.md): the workbook for every balance review.

## C. Roster, onboarding and bots
- [Power creep and the new-hero launch window](28%20Power%20creep%20and%20the%20new-hero%20launch%20window.md): read before releasing a hero.
- [Rarity is a collection tier, not a power tier](29%20Rarity%20is%20a%20collection%20tier%20not%20a%20power%20tier.md): read whenever rarity and strength are discussed together.
- [First five minutes onboarding for a fighter](30%20First%20five%20minutes%20onboarding%20for%20a%20fighter.md): read for first-session changes.
- [Contextual and timed hints for combat skills](31%20Contextual%20and%20timed%20hints%20for%20combat%20skills.md): read when teaching block, parry, Q and G.
- [Bot difficulty through tokens and accuracy](32%20Bot%20difficulty%20through%20tokens%20and%20accuracy.md): read when tuning arena bots.
- [Rubber-banding and adaptive difficulty](33%20Rubber-banding%20and%20adaptive%20difficulty.md): read before making bots react to player performance.
- [Protecting new players in FFA lobbies](34%20Protecting%20new%20players%20in%20FFA%20lobbies.md): read when new players get farmed.
- [Hero unlock pacing and the free roster](35%20Hero%20unlock%20pacing%20and%20the%20free%20roster.md): read before changing rewards or pack prices.

## D. Roblox growth, analytics and policy
- [How Roblox recommendations rank a game](36%20How%20Roblox%20recommendations%20rank%20a%20game.md): read before any growth plan.
- [Play-through rate and first-play bounce](37%20Play-through%20rate%20and%20first-play%20bounce.md): read for the 61-180 s window.
- [Thumbnails, icons and video that match the game](38%20Thumbnails%20icons%20and%20video%20that%20match%20the%20game.md): read before changing the game page media.
- [Genre, metadata and discovery penalties](39%20Genre%20metadata%20and%20discovery%20penalties.md): read before editing title, description or genre.
- [Retention D1, D7 and D30 for SMASH](40%20Retention%20D1%20D7%20D30%20for%20SMASH.md): read when interpreting the retention dashboard.
- [Session length and natural stopping points](41%20Session%20length%20and%20natural%20stopping%20points.md): read when changing quest targets or round flow.
- [Funnels for onboarding, shop and packs](42%20Funnels%20for%20onboarding%20shop%20and%20packs.md): read before logging funnel steps.
- [Economy events for Credits sources and sinks](43%20Economy%20events%20for%20Credits%20sources%20and%20sinks.md): read before changing any reward or price.
- [Experiments and configs for safe tuning](44%20Experiments%20and%20configs%20for%20safe%20tuning.md): read before A/B testing or live tuning.
- [Creator Rewards and what actually earns](45%20Creator%20Rewards%20and%20what%20actually%20earns.md): read for Roblox engagement payouts.
- [DevEx, earned Robux and revenue planning](46%20DevEx%20earned%20Robux%20and%20revenue%20planning.md): read for realistic revenue maths.
- [Social features and co-play days](47%20Social%20features%20and%20co-play%20days.md): read for invites, referrals and parties.
- [Experience notifications and update announcements](48%20Experience%20notifications%20and%20update%20announcements.md): read before sending any notification.
- [Content maturity labels and audience reach](49%20Content%20maturity%20labels%20and%20audience%20reach.md): read before adding blood, gore or new descriptors.
- [IP and real-person likeness risk in a crossover roster](50%20IP%20and%20real-person%20likeness%20risk%20in%20a%20crossover%20roster.md): read before marketing or adding licensed characters.

## E. Ethical monetisation
- [Character Pack paid random item audit](51%20Character%20Pack%20paid%20random%20item%20audit.md): read first for any pack question.
- [Pack luck, pity and per-player odds](52%20Pack%20luck%20pity%20and%20per-player%20odds.md): read before any odds modifier.
- [Direct purchase priced by expected value](53%20Direct%20purchase%20priced%20by%20expected%20value.md): read when designing a Hero Store or restricted-player path.
- [Passes and developer products for a fighter](54%20Passes%20and%20developer%20products%20for%20a%20fighter.md): read when creating any Robux product.
- [Private servers priced for friends](55%20Private%20servers%20priced%20for%20friends.md): read before enabling or pricing private servers.
- [Season pass design for SMASH](56%20Season%20pass%20design%20for%20SMASH.md): read before building a season pass.
- [Subscriptions and VIP without pay-to-win](57%20Subscriptions%20and%20VIP%20without%20pay-to-win.md): read before changing VIP.
- [Rotating shop without false urgency](58%20Rotating%20shop%20without%20false%20urgency.md): read before changing the daily shop.
- [Managed and regional pricing and price tests](59%20Managed%20and%20regional%20pricing%20and%20price%20tests.md): read before showing any Robux price.
- [Dark patterns to refuse](60%20Dark%20patterns%20to%20refuse.md): read before approving any monetisation idea.
- [Rewarded video ads: fit and limits](61%20Rewarded%20video%20ads%20fit%20and%20limits.md): read before adding ads.

## F. Live ops and community
- [LiveOps update types and sustainable cadence](62%20LiveOps%20update%20types%20and%20sustainable%20cadence.md): read when planning the update mix.
- [Events with their own currency and shop](63%20Events%20with%20their%20own%20currency%20and%20shop.md): read before designing an event.
- [Roblox event surfaces and featuring](64%20Roblox%20event%20surfaces%20and%20featuring.md): read when publishing an event page.
- [Server restarts and release timing](65%20Server%20restarts%20and%20release%20timing.md): read before any release.
- [Live-ops calendar template](66%20Live-ops%20calendar%20template.md): the 12-week planning template.
- [Discord community management for a Roblox game](67%20Discord%20community%20management%20for%20a%20Roblox%20game.md): read before setting up or changing the Discord.
- [Turning player feedback into decisions](68%20Turning%20player%20feedback%20into%20decisions.md): read for the weekly triage loop.
- [Tournaments, contests and prizes within Roblox rules](69%20Tournaments%20contests%20and%20prizes%20within%20Roblox%20rules.md): read before any competition or prize.
- [Influencer and streamer readiness](70%20Influencer%20and%20streamer%20readiness.md): read when working with creators.

## G. Prompt pack
- [Claude prompt pack for design and live-ops decisions](71%20Claude%20prompt%20pack%20for%20design%20and%20live-ops%20decisions.md): ten task prompts plus a reviewer prompt.

## Gaps
- No SMASH analytics, retention, feedback or revenue data was available; every threshold is a proposal awaiting real numbers.
- Live code for Shop192, the pack UI, VIP and combat timings was not read; findings 1-2 rest on vault notes.
- Riot threshold tables (images), GDC talk videos and Sakurai's videos were not viewed directly; Sakurai points are from news coverage.
- No primary developer article on power creep was found; that note relies on commentary.
- Roblox Configs, matchmaking attributes-and-signals and analytics event-limits pages were not read.
- No Roblox-specific retention benchmarks were found; mobile benchmarks are labelled as such.

Related: [Claude research campaign](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md) · [Research library](../../../90%20Research%20Archive/Campaigns/INDEX.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · [Economy and progression](../../Development%20Studies/Economy%20and%20progression/INDEX.md)
