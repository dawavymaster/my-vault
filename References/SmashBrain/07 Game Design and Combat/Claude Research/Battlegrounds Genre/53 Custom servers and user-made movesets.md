---
title: "Custom servers and user-made movesets"
tags: [research, battlegrounds, genre, ugc, custom-servers, skill-builder, deep-dive]
date: 2026-10-25
---
# Custom servers and user-made movesets

**Purpose.** Describe JJS's player-hosted servers, Build Mode and Skill Builder, the genre's strongest long-term community feature, and judge what SMASH could realistically take. Read this when thinking about community features or private servers.

## Mechanism, in my words
- **Custom Servers (JJS):** private servers that anyone can join from a public list, searchable by title and region code. Hosts get private-server commands. Used for builds, movesets, tournaments.
- **Build Mode:** placeable blocks including Moveset, Awakening, Special and Character blocks, dummies and NPC blocks with configurable behaviour.
- **Skill Builder (added V1.57, overhauled V1.60):** players make custom abilities on a timeline of nodes (Wait, Skill with speed/cancel/variants/hold/start-time settings, visual and animation nodes), with Conditions and Properties tabs. Custom moves reuse the game's existing skills, effects and animations. Export codes let players share characters; a Workshop hosts uploads; **Creator Clash** is a mode where people fight with workshop movesets.
- **Costs and limits:** a "More Build Saves" pass (125); a 150 s node limit; visual limits and out-of-range VFX hiding added for Creator Clash because custom effects caused performance problems (V1.83.2); bug-fix lines show the system needs constant maintenance.
- **Private-server tools elsewhere:** HBG and TSB sell commands passes (499) with gravity, game speed, give-ultimate, no cooldowns, hitbox multipliers and dummy spawning.

## Application to Smash Universe
A full Skill Builder is far beyond SMASH's current scope and would conflict with the owner's per-hero quality bar (every ultimate a full cinematic). What fits:
- **Private-server commands pass** (training-focused): spawn behaviour dummies, toggle cooldowns, give ultimate (for cutscene practice and content creators), choose the map. Low effort, genre-standard.
- **Public custom server list** for tournaments and friend groups, later.
- Skip user-made moves; note it as a long-term idea only.

## Failure checklist
- [ ] Private-server commands leak into public servers.
- [ ] "Give ultimate" or no-cooldown commands affect leaderboards, quests or Credits.
- [ ] User-generated content bypasses moderation (images, names).
- [ ] Custom effects bypass VFX budgets.

## Sources
- JJS Gamemodes (Custom Servers, Creator Clash): https://jujutsu-shenanigans.fandom.com/wiki/Gamemodes
- JJS Build Mode and Skill Builder: https://jujutsu-shenanigans.fandom.com/wiki/Build_Mode , https://jujutsu-shenanigans.fandom.com/wiki/Build_Mode/Skill_Builder
- JJS update log V1.82-V1.83.2 (Build Mode, Creator Clash limits): https://jujutsu-shenanigans.fandom.com/wiki/Update_Log/V1.90_to_V1.81
- HBG update log v1.6 (private server pass features): https://heroes-battlegrounds.fandom.com/wiki/Update_Log
- SMASH: [Admin tools](../../../08%20Scripting%20and%20APIs/SMASH%20Production/Admin%20tools.md), [Rules index](../../../99%20Vault%20Administration/Rules/INDEX.md) (texture text moderation rules)

## Evidence limits
Feature descriptions; the community size around Creator Clash is unknown.

## Next exercise
List SMASH's existing admin and test commands (TestSpawn, staff tools) and mark which could safely become a player private-server pass, with the leaderboard/economy isolation each would need.

Related: [Track G index](INDEX.md) · [46 Training dummies](46%20Training%20dummies%20and%20practice%20tools.md) · [09 Monetisation](09%20Matrix%20-%20monetisation.md) · [52 Ranked and duels](52%20Ranked%20duels%20and%20binding%20vows.md)
