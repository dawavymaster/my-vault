---
title: Fighting-game HUD lessons (Street Fighter 6, Guilty Gear Strive)
tags: [ui, hud, fighting-games, combat]
date: 2026-10-25
---
# Fighting-game HUD lessons

## Purpose
Apply lessons from top fighting-game HUDs to SMASH's combat HUD (slanted health/ultimate meters, ability cards).

## Mechanism
- **Guilty Gear Strive (beta to release)**: the Burst icon moves with the draining health bar so players check fewer places (less eye travel); the R.I.S.C. gauge was made less visible so beginners track fewer gauges; the hit counter was enlarged because characters used to hide it; the team said the beta HUD wasn't "rock" enough and that ~80% of complaints were UI. Lesson: gauges near each other, hierarchy by importance, style must match identity.
- **Street Fighter 6**: added customisable Battle HUD skins (classic series HUDs), with a free default; critics said the default neon teal/purple minimal HUD clashed with the game's hip-hop identity. Lesson: a functional HUD can still feel off-brand; HUD style is part of identity.
- General fighting-game convention: health bars mirrored at the top corners, timer centred, meters at the bottom corners, combo counters near the attacker.

## Application to SMASH
- Keep the slanted health and ultimate meters with red damage trail (Inked Steel keep list).
- Put status that affects decisions next to the health bar (stun/knockdown state, ultimate ready) so one glance covers both.
- Hit/combo counter: large, Bangers, near the attacker side, briefly; never behind models.
- Secondary gauges smaller and lower contrast.
- Remove duplicate right-side key list; ability cards are the key reference.
- Style: ink outlines, gunmetal backing plates, gold trims; avoid neon minimal bars (the SF6 criticism).

## Failure checklist
- [ ] Player must look at more than two screen areas to know HP + ult + status.
- [ ] Combo counter hidden by characters or VFX.
- [ ] All gauges equal visual weight.
- [ ] Debug labels in HUD.
- [ ] AI-look tell: thin neon bars with glowing outlines.

## Sources
- EventHubs, Strive devs address UI, https://eventhubs.com/news/2020/jun/02/our-team-discussing-critical-user-interface-issues-create-finalized-design-guilty-gear-strive-developers-address-concerns-ui (read). Developer quotes via press.
- EventHubs, JAEPO interview (search summary), https://eventhubs.com/news/2020/mar/01/what-does-it-mean-be-guilty-gear-arcsys-jaepo-guilty-gear-strive-interview-now-fully-subtitled-english-our-best-glimpse-its-development. Press.
- Push Square on SF6 Battle HUD (search summary), https://www.pushsquare.com/news/2025/12/street-fighter-6s-new-battle-hud-setting-on-ps5-ps4-is-so-simple-yet-so-fun. Press.
- Dash Fight on SF6 HUD update (search summary), https://dashfight.com/news/street-fighter-6-new-battle-ui-update-leaves-a-lot-to-be-desired-8231. Press opinion.
- Vault Inked Steel combat HUD audit.

## Evidence limits
Strive comments are from the 2020 beta. No footage watched in this pass; the fighting-game layout convention is general knowledge.

## Next exercise
Mark eye-travel paths on a SMASH combat HUD capture (HP, ult, abilities, status) and count fixations needed.

Related: [INDEX](INDEX.md) · [Hero-shooter UI lessons](36%20Hero-shooter%20and%20battle-royale%20UI%20lessons.md) · [Diegetic and spatial UI](37%20Diegetic%20spatial%20and%20meta%20UI%20for%20SMASH.md)
