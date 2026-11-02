---
title: Shipped game audio case studies
tags: [research, audio, case-study, aaa]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Shipped game audio case studies

**Purpose:** one place summarising what each studied game teaches SMASH, so later work can cite the right precedent quickly.

## Overwatch (Blizzard, GDC 2016: "Play by Sound")
- Pillars: descriptive hero VO, clean mix, pinpoint accuracy, gameplay information, learned response.
- Every hero has a unique footstep; friendly and enemy steps differ.
- Mix importance per player, refined from screen size to "threat points" (aiming at you beats merely near); path-length occlusion muffles enemies in hiding spots and clarifies approaching ones; HDR tried first.
- **SMASH lesson:** threat-weighted mixing and per-hero identification ([33](33%20Threat-weighted%20mixing.md), [18](18%20Traversal%20flight%20and%20glide%20audio.md)).

## God of War (2018) and Ragnarok (Santa Monica Studio)
- Axe throw/recall: layered one-shots in looping random containers with distance-driven rate and pitch; sweeteners seeked to peak on the catch; a few-layer catch pushed up in the mix.
- Creature scale via emitter count and channels; small enemies mono with short radius.
- Start/Loop/Release modules for timing changes; sidechain ducking for big attacks and boss dialogue.
- Ragnarok: threat focus (player first), HDR only for combat with inaudible ducking tuned by pink noise, music and dialogue excluded; momentum buff audible via parameters; silence before a dragon's blast; spear impacts cut finisher tails; a moving notch filter broke up repetition.
- **SMASH lesson:** charge/loop structure, choke rules, silence before impact ([15](15%20Charge-up%20loops%20and%20releases.md), [13](13%20Choke%20and%20cut-off%20rules.md), [12](12%20Silence%20and%20the%20pre-impact%20gap.md)).

## Mortal Kombat 1 (NetherRealm)
- Impact categories (face, body, magic, blade, blunt); impacts scaled to damage and visual reaction; shared core plus character layers; sonic profiles per character.
- 50+ effort categories per actor (300-400 files), used to choreograph any pairing; custom efforts for Fatal Blows.
- Heavier sidechain use; weekly move-by-move balancing for months; more player sliders saved to profile; game too fast for sounds to "speak" long.
- **SMASH lesson:** outcome and material families, shared core, efforts ([04](04%20Outcome%20vocabulary%20hit%20whiff%20block%20parry.md), [10](10%20Shared%20core%20plus%20hero%20sweeteners.md), [46](46%20Effort%20vocal%20sets%20for%20R6%20fighters.md)).

## Marvel's Spider-Man (2018) and Spider-Man 2 (Insomniac)
- Web sound designed first; 6-7 major versions; 200+ web shots to avoid fatigue; functional variants.
- Heavy punches made Spidey feel slow; lightened with wind and cloth; heavy reserved for finishers.
- City intensity by altitude; distant gunfire not muffled around buildings so fights can be found.
- Spider-Man 2: separate sets for Peter and Miles; symbiote lexicon (wet/dry); web wings audio-first with matching haptics.
- **SMASH lesson:** weight is character; information beats realism ([08](08%20Speed%20heroes%20versus%20heavy%20heroes.md), [43](43%20Map%20acoustics%20reverb%20and%20occlusion.md)).

## Doom (2016) (lead-level sources)
- Adaptive music built from small parts picked to match action; music scale grows with arenas; music reportedly fades during glory kills.
- **SMASH lesson:** music yields to finishers ([30](30%20Music%20ducking%20for%20big%20moments.md)).

## Street Fighter 6 (lead-level)
- Distinct audio cues for high, mid and low hits and cross-ups, developed with blind players.
- **SMASH lesson:** outcome sounds can carry decision information ([04](04%20Outcome%20vocabulary%20hit%20whiff%20block%20parry.md)).

## Failure checklist (for using case studies)
- [ ] Copying a AAA technique that needs middleware without a Roblox plan.
- [ ] Treating a lead-level claim as verified.
- [ ] Citing a talk that was not watched as if its details were known.

## Sources
- See each linked note; principal pages: [PCGamesN Overwatch](https://pcgamesn.com/overwatch/overwatch-devs-on-creating-a-game-you-can-play-by-sound-and-announcing-dolby-atmos-support), [A Sound Effect GoW 2018](https://asoundeffect.com/god-of-war-sound/), [GoW Ragnarok](https://www.asoundeffect.com/god-of-war-ragnarok-game-audio/), [MK1](https://www.asoundeffect.com/mortal-kombat-1-game-audio/), [Spider-Man](https://www.asoundeffect.com/marvels-spider-man-sound/), [MobileSyrup Spider-Man 2](https://mobilesyrup.com/2023/10/19/insomniac-games-marvels-spiderman-2-ps5-tech-interview), [everythingisnoise Doom](https://everythingisnoise.net/features/sound-test-doom-2016/). All read via fetch summaries.

## Evidence limits
All via interviews/articles through a summariser; no GDC video watched; no game played or listened to.

## Next exercise
Pick one case study and watch its public GDC talk (if available) with timestamps, then correct any detail here.

Related: [Index](INDEX.md) · [01 Combat audio as information](01%20Combat%20audio%20as%20gameplay%20information.md) · [S1 Source ledger and gaps](S1%20Source%20ledger%20and%20gaps.md) · [A R6 Combat Animation](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/INDEX.md)
