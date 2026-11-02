---
title: "Health regeneration, low-HP speed and kill rewards"
tags: [research, battlegrounds, genre, health, regen, kill-rewards, pacing, deep-dive]
date: 2026-10-25
---
# Health regeneration, low-HP speed and kill rewards

**Purpose.** Show how the genre's health economy paces an open server: who recovers, how fast, and what a kill pays. Read this before changing health, regen, respawn or KO rewards.

## Mechanism, in my words
- **Regen:** JJS regenerates 1 HP per second, starting 1 s after damage, until full or dead. HBG slowed regen in v2.4 and made kills heal more. Deepwoken slows natural regen in combat.
- **Low HP slows you:** JJS walk/run scales down to 90 % at critical HP and fewer wall jumps; HBG run speed drops with low health.
- **Kills heal:** HBG gives health on kill; Blox Fruits heals 20-30 % of health and energy on a level-appropriate kill; TSB's Hero Hunter heals 20-50 % on finisher kills (character passive).
- **Kills reset cooldowns:** HBG v2.3: "all cooldowns will now reset upon an enemy kill".
- **Kills fill the escape bar:** JJS refills evasive on a kill.
- **Kill rewards go to effort:** JJS pays cash only to the highest damage dealer before death.
- **Health is small:** JJS Vessel has 85 HP; base characters about 100; HBG players 110; Deepwoken starts at 220.

Effect: a player who just won a fight is topped up and ready, so open servers keep flowing and a winner can chain kills (killstreak crowns in HBG at 10+). The drawback is snowballing; the escape economy and anti-team burst push back against it.

## Application to Smash Universe
SMASH KOs give 25 Credits (once per 20 s per killer/victim pair), and rounds are timed with KOs as score.
- **Proposals to test:** (1) heal 20 % on a KO, so FFA flows instead of every winner limping off; (2) reduce (not reset) X/C/V cooldowns by 3 s on a KO; (3) pay the KO to the top damage dealer within the last 8 s, not the last hit ([22](22%20Anti-team%20burst%20and%20third-party%20rules.md)).
- Record SMASH's regen rule; slow in-combat regen plus fast out-of-combat regen is the genre-friendly default.
- Watch for snowballing in bot-filled servers: a strong human can farm six bots. Bots' KO rewards are already handled specially ([Arena AI](../../SMASH%20Systems/Arena%20AI.md)).

## Failure checklist
- [ ] Kill healing makes the top player unbeatable (snowball).
- [ ] Last-hit stealing pays more than fighting.
- [ ] Regen lets a fleeing player fully recover in seconds.
- [ ] Rewards can be farmed on bots or by friends trading kills (the 20 s pair limit helps).

## Sources
- JJS Mechanics tab (Health regen) and Movement tab (speed at low HP): https://jujutsu-shenanigans.fandom.com/wiki/Template:MechanicsTabs , https://jujutsu-shenanigans.fandom.com/wiki/Template:MovementTabs
- JJS Shop (cash to highest damage dealer): https://jujutsu-shenanigans.fandom.com/wiki/Shop ; Vessel (85 HP): https://jujutsu-shenanigans.fandom.com/wiki/Vessel
- HBG update log v2.3 (cooldown reset on kill), v2.4 (regen, kill heal, low-HP speed), v2.6 (killstreak crown): https://heroes-battlegrounds.fandom.com/wiki/Update_Log ; Weakest Dummy (110 HP): https://heroes-battlegrounds.fandom.com/wiki/Weakest_Dummy
- Blox Fruits PvP (kill heal): https://blox-fruits.fandom.com/wiki/PvP
- TSB Hero Hunter (Siphon passive): https://the-strongest-battlegrounds.fandom.com/wiki/Hero_Hunter
- Deepwoken Combat page (health, regen in combat): https://deepwoken.fandom.com/wiki/Posture
- SMASH: [Match flow](../../SMASH%20Systems/Match%20flow.md)

## Evidence limits
Values from wikis and logs; snowball effects weren't observed.

## Next exercise
Simulate a 5-minute FFA with the proposed 20 % KO heal using the existing round log format, and compare the KO spread (top player's share of KOs) with and without it.

Related: [Track G index](INDEX.md) · [24 Anti-run](24%20Anti-run%20pursuit%20rules.md) · [22 Anti-team burst](22%20Anti-team%20burst%20and%20third-party%20rules.md) · [48 Retention](48%20Retention%20systems%20-%20quests%20titles%20leaderboards%20events.md)
