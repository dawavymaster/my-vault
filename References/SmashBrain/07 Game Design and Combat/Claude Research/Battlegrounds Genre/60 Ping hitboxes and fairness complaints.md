---
title: "Ping, hitboxes and fairness complaints"
tags: [research, battlegrounds, genre, netcode, ping, hitboxes, fairness]
date: 2026-10-25
---
# Ping, hitboxes and fairness complaints

**Purpose.** Collect what the genre's own documentation admits about latency and hit fairness, as input for Track K's engineering notes. Read this before any change to hit detection or when players say "that didn't hit me".

## What the sources say, in my words
- **Ping decides M1 trades** (JJS wiki): ping, reaction speed and good tracking matter more than small speed differences between characters.
- **Simultaneous attack cancels favour low ping** (Blox Fruits wiki): if you're damaged as you start an attack, your skill doesn't happen; ping makes this misfire, so low-ping players win.
- **Hitbox delay** (Blox Fruits wiki): during teleport or dash animations, your hitbox can lag behind your visible body, so a fast stun can drag you back.
- **Advanced combos need low ping** (Blox Fruits combos page recommends 50 ms or less).
- **Developers ship ping-specific fixes:** JJS "fixed Swift Kick not being able to throw enemies above you on high ping"; Switcher's swap "now buffers inputs for 0.25 seconds"; HBG fixed "screen shake going off of FPS" (v3.7) and a "desynched hitbox" (TSB KJ notes). JJS's dummy is described as having "0 ping", acknowledging ping changes how things feel.
- **Server region tools:** JJS shows a server region indicator option and region-only matchmaking in duels.
- **Generous hitboxes:** JJS's M1 box is 8x8x8 studs; HBG grew hitboxes at launch, then reduced them.
- **Community argument:** a TSB subreddit thread (search snippet only) had players arguing whether missed lock-ons were skill or hitbox problems; the defenders said hitboxes are "near perfect" unless you're slow.

## Application to Smash Universe
- SMASH is server-authoritative for combat. That stops cheating but makes high-ping players feel late. Decisions for Track K: input buffering (the genre uses about 0.25 s), lag tolerance on hit checks, and how the attacker's local swing feedback stays honest.
- **Proposals:** (1) a 0.2-0.25 s input buffer for M1 and abilities; (2) a region indicator option; (3) generous but short-lived M1 boxes (big box, short active time) as JJS does; (4) log rejected hits with both clients' latency to find unfair cases.
- Don't introduce a "both attacks cancel" rule without lag compensation.

## Failure checklist
- [ ] Hits are rejected without logging why.
- [ ] Screen effects depend on frame rate (HBG had this bug).
- [ ] Inputs pressed slightly early are dropped.
- [ ] The visible body and the server hitbox disagree after dashes or teleports.

## Sources
- JJS Tips & Techs (ping decides trades): https://jujutsu-shenanigans.fandom.com/wiki/Tips_%26_Techs ; JJS update log V1.81.2: https://jujutsu-shenanigans.fandom.com/wiki/Update_Log/V1.90_to_V1.81 ; JJS Settings (server region): https://jujutsu-shenanigans.fandom.com/wiki/Settings ; JJS Dummy (0 ping): https://jujutsu-shenanigans.fandom.com/wiki/Dummy
- Blox Fruits PvP and Combos: https://blox-fruits.fandom.com/wiki/PvP , https://blox-fruits.fandom.com/wiki/Combos
- HBG update log v3.7: https://heroes-battlegrounds.fandom.com/wiki/Update_Log ; TSB KJ notes: https://www.sportskeeda.com/roblox-news/the-strongest-battlegrounds-kj-update-patch-notes
- TSB subreddit argument: seen only as a search-result summary of a reddit thread from April 2025 (lead, unread)
- SMASH: [Movement and speed tiers](../../SMASH%20Systems/Movement%20and%20speed%20tiers.md) (remote smoothing note, two-client latency unverified), [Remotes and events](../../../09%20Physics%20and%20Networking/SMASH%20Production/Remotes%20and%20events.md)

## Evidence limits
Wiki and patch-note statements; no latency measurement in this track.

## Next exercise
Hand Track K a two-client test plan: M1 trades at 0/100/200 ms simulated latency, logging which client's hit the server accepted and the visual each player saw.

Related: [Track G index](INDEX.md) · [14 Neutral](14%20M1%20trading%20and%20the%20neutral%20game.md) · [57 Blox Fruits](57%20Blox%20Fruits%20PvP%20-%20instinct%20attack-cancel%20bounty.md) · [K Combat systems engineering](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md)
