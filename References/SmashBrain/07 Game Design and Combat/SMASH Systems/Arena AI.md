---
title: Arena AI
tags: [ai, bots, combat, matchmaking]
date: 2026-10-11
---
# Arena AI

## Owner request
2026-10-11: Fill quiet servers with smart, independent fighters, including bot-versus-bot fights. A person joining replaces an AI as if it left, with no character or stat inheritance. At least five opponents for a solo player. Legendary, Mythical and Darkseid appearances should be very rare.

## Installed behavior
- Six total roster slots: zero connected humans gives six bots, one gives five, two gives four, six or more gives none. All connected people count, including those in the lobby. Departures refill empty slots. Initial costumes are staggered, one per 0.8-second population pass.
- Bots roam and fight in the active loaded FFA arena while waiting and during FFA rounds. They do not follow a designated owner. Other team/survival rounds clear them; results and global cinematics pause decisions. The existing lobby and map-vote flow remains.
- New FFA queue entries can enter an already running FFA after the map-load handshake. The human keeps their selected hero and starts with zero round KOs. No bot profile, inventory, health, score or hero is copied.
- Each bot has a visible generated name ending in `[AI]`, its own personality, target memory, hero, round KOs and respawn lifecycle. A dead bot holds its slot and returns after 3.5–5.5 seconds. Replaced bots depart without a KO reward. Cinematic victims retain their rig until an earned finisher ends, while their roster slot retires immediately.

## Decisions and combat
- Five personalities vary aggression, caution, preferred range, reaction delays, aim error, target commitment and pursuit time.
- Visible-only target sensing at 0.22–0.36-second intervals, a broad vision cone, close peripheral awareness and finite last-known-position searches. Targets behind walls are not tracked through them.
- Independent patrol, looking around, target choice, spacing, flanking guards, cover retreat, disengagement, occasional dodges, combos and anti-dogpile scoring. Uses normal combat cooldowns and imperfect reactions/aim.
- Real `SpiderCombat.Action` M1, four hero abilities, held-cast release, guard, jump and validated non-grapple Q dash. Hero-specific aim steering is retained. No fabricated Player objects.
- Bots currently do not initiate player-only cinematic ultimates or sustained flight; human ultimates can target them. Spider-Man/Batman Q grapples are skipped without a validated ledge.
- Async pathfinding shares a two-job concurrent / three-per-second budget. Ground checks, stuck recovery, map bounds and fallen/out-of-bounds respawns protect navigation. Server ownership is reasserted every two seconds after movement abilities.

## Population and rarity
`ArenaBotPolicy` validates the released roster against definitions and BotProfiles155. There are 60 released supported heroes plus the explicit bot-only Darkseid exception. Darkseid remains subject to the existing public player release gate.

| Tier | Per-slot roll |
| --- | ---: |
| Common | 55% |
| Uncommon | 32% |
| Rare | 11.5% |
| Legendary | 1% |
| Mythical | 0.4% |
| Darkseid | 0.1% |

Duplicate avoidance applies within the rolled tier, preserving the odds. Bot deaths keep the same hero; newly filled slots roll again.

## Integration
- `ServerScriptService.ArenaBotPolicy`: population, validated weighted roster and personalities.
- `ServerScriptService.ArenaBotBrain`: perception, navigation and native combat inputs.
- `ServerScriptService.ArenaBotService`: roster, costumes, server network ownership, spawning, replacement, death credit and scores. Rigs live under `workspace.ArenaFillerBots` and use `CityTrainingAI` solely to join existing animation/VFX watchers.
- `UniverseRounds`: initializes the service with its costume/economy callbacks; accounts for bots in spawn separation, kill feeds and FFA scores/winners; permits mid-round FFA joins. `RoundJoinedAt` ensures each human earns 45 seconds of personal participation before completion/winner rewards.
- `SpiderCombat.Hit`: stamps either `LastAttacker` or `LastAttackerBot` before `TakeDamage`, clears the opposite identity, and updates `LastDamageAt`. Other NPC hits clear stale player/bot credit.
- Human KOs against these bots use the existing 25-Credit/20-second pair limit in real FFA. Test-playing/lobby kills do not receive this match reward. Bots have no Economy profile. Quest progress uses the existing authoritative combat hooks; these actors do not carry `NoKOReward089`.
- Deaths are marked processed and detached before callbacks that may yield, preventing duplicate KOs or an old callback overwriting a respawn.
- Current bounds follow the verified installed arenas: Metropolis square ±182; Kahndaq ±184 at offset −6000 X; Gotham ±264; Safehouse ±150; Watchtower radius210 around its already-world-space ArenaCenter. Navigation leaves a three-stud inner margin. Revisit bounds when rebuilding arenas.

## Verification and remaining scope
- Policy tests passed: 35 population cases, eligible roster/exclusions/fallbacks, 1,000 personality samples and 20,000 deterministic rarity draws (10,995 Common / 6,393 Uncommon / 2,317 Rare / 200 Legendary / 76 Mythical / 19 Darkseid).
- Brain fresh-module syntax and 11 synthetic behavior checks passed, including wall visibility, memory expiry, cooldowns, M1, ability motion ownership, ground/void checks and spawn protection. Final modules also passed fresh requires.
- Two real Studio Play sessions observed five bots, native ability/M1 combat, independent bot targets, KOs and respawns. Solo FFA started through its actual queue remote. Metropolis-to-Kahndaq test travel rebuilt the roster at the correct offset; the final Kahndaq snapshot had five live bots, 16 patrol points, a scored bot KO and a respawn.
- Controlled runtime target-cap test: 5 → 4 → 5 bots; human selected hero and RoundKOs unchanged. This exercises the replacement/refill path; a real multi-client join/leave test remains outstanding.
- Existing server monitor settled near 60 FPS after loading in these Studio sessions. This is not a low-end device or production load guarantee. The pre-existing OliverAiku preview warning remains unrelated.
- Full per-hero combat balance, all unreleased staff-only arenas, actual multi-client arrivals and the full results UI need broader playtesting. Cinematic ultimate use by bots is not implemented.
- Backups: `ServerStorage.UltimateBackups.UniverseRounds_preArenaBots_20261011`, `SpiderCombat_preArenaBots_20261011`, plus bot-module audit snapshots. Local source/verification copies: `ChatGPT/Roblox Studio/outputs/arena-bots/`.
- Installed in Studio Edit. Play stopped after tests. No save or publish performed.

## Active hunting and timed parries — 2026-10-11 follow-up
- Owner feedback: bots should move quickly, actively look for fights and sometimes parry. Installed Brain version 2 and new `ServerScriptService.ArenaBotParry`.
- Patrol now uses each hero's ordinary sprint speed (typically 26 studs/sec), immediately chooses another destination on arrival and favors fresh central patrol points. Nearby combat animation cues can attract a bot to an approximate, expiring sound location; this does not reveal or continuously track a target through walls.
- Pursuit closes gaps sooner; flanking/retreats sprint; ordinary M1 permits continued positioning. Failed ability/dash inputs restore the prior movement destination. A missing path uses safe short detours; blocked/unsafe routes time out and reconsider goals. Ground checks and authored motion/stun locks remain in force.
- Critical engine fix: turning via RootPart.CFrame ends Humanoid.MoveTo. Navigation now renews MoveTo after every facing update, even for an unchanged destination. See [Roblox Humanoid reference](https://create.roblox.com/docs/reference/engine/classes/Humanoid#MoveTo). The old destination-change/0.65-second throttle caused stationary bots despite sprint speed.
- Service decision scheduling now targets 65ms per bot with measured per-bot elapsed time, sampled from a 40ms heartbeat gate. Previously the 120ms gate plus 120–160ms deadline often skipped alternating ticks and supplied too-small dt.
- `ArenaBotParry` recognizes visible close-range melee windups from target m1 pose/contact data and native fallback poses. It uses an 80–150ms reaction, 30–48% attempt chance by personality, 1.3–2.6-second rest, and real Combat.Action Block inputs. The engine still enforces its normal 0.18-second parry window, facing and recovery. Cover, target loss, protected/lobby targets, stun and authored motion cancel attempts. Scaled reach matches actual melee targeting.
- Pending parry/guard takes priority over offensive casts, while ordinary positioning continues. Successful native parries increment ArenaBotParries; successful timed guard attempts increment ArenaBotParryAttempts. Bots can fail; no immunity or direct Blocking override was added.
- Verification: eight movement regressions and ten parry test groups passed. Native Combat.Hit test: 3 genuine Parried outcomes / 12 telegraphed attacks, with 9 ordinary hits; actual parry and attempt counters both 3. Isolated rigs removed, no human rewards/progression used.
- Live 20-second movement samples before/after the MoveTo repair: mobile eligible samples 49/245 → 184/225; mobile hunting observations 3/24 → 44/48. Sprint reached 26 studs/sec. These are short diagnostic samples, not a guaranteed rate in every fight. Normal casts, hits and stuns still interrupt movement. Console showed about 60 FPS after loading; no new bot errors observed.
- Backups: UltimateBackups.ArenaBotBrain_preActiveHuntParry_20261011, ArenaBotService_preActiveHuntParry_20261011 and SpiderCombat_preBotParryCounters_20261011. Final sources/tests/reports under outputs/arena-bots. Studio returned to Edit; no save/publish.

Related: [Match flow](Match%20flow.md), [Training AI](Training%20AI.md), [Public release](Public%20release.md), [Daily and weekly quests](Daily%20and%20weekly%20quests.md), [Game overview](INDEX.md)

## Scoreboard integration — 2026-10-11
- Replaced sequential superhero-style names with randomized Roblox-style usernames, such as NotAnAlt, iatemytoaster9 and SirRespawnsALot. Avoids existing bots and currently connected human usernames/display names, case-insensitive. Overhead/kill-feed [AI] retained; scoreboard has separate AI badge.
- Scores() additionally exposes stable id, raw username and character, preserving existing name/kos/bot/hero fields. Scoreboard uses roster membership, so cinematic remnants do not retain departed rows. Dead actors keep identity and portrait.
- [Menus and UI](../../11%20UI%20and%20UX/SMASH%20Production/Menus%20and%20UI.md) records assist/head implementation and verification. Population, rarity and brain logic unchanged.

## Kahndaq Terrain spawn repair — 2026-10-11
- ArenaBotService.validFloor now includes workspace.Terrain alongside the current map in its downward raycast. All four Kahndaq spawn probes hit Sand at Y=2.90625. Existing ArenaBotBrain already included Terrain; preserved its current source. Clearance, slope, height, population and spawn protection checks retained.
- Real queued FFA selected EgyptianVillage: five bots alive, all five moved over two studs during a five-second sample, 15 patrol points, no training dummy. Metropolis also had five bots and no dummy before queue. Backup ArenaBotService_preTerrainDummyFix_20261011; verification under outputs/kahndaq-bot-fix. Edit installed; no save/publish.


## Smooth physical steering — 2026-10-11 (197)
- Supersedes the root-CFrame facing implementation described above. Brain._face sets a physics AlignOrientation target; no root teleport is used for ordinary turns. Humanoid.AutoRotate is disabled while steering. Existing server ownership, pathing, speed, collision checks and MoveTo renewal remain.
- Constraint yields to stun, cinematic and authored ability motion; removed on brain destruction. Native fights, damage, moving poses and steering observed in two Studio runs. Four-second moving sample: 402 observations, 261 turns, zero large position steps. Real multi-client verification remains pending.
- Backup ArenaBotBrain_preSmoothBalance197_20261011. See [Movement and speed tiers](Movement%20and%20speed%20tiers.md).
