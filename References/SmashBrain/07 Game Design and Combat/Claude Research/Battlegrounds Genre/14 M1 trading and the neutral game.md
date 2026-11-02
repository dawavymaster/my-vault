---
title: "M1 trading and the neutral game"
tags: [research, battlegrounds, genre, neutral, m1, footsies, deep-dive]
date: 2026-10-25
---
# M1 trading and the neutral game

**Purpose.** Explain what happens between combos in the genre, since that is most of the match. Read this when balancing range, startup or dash tools, or when matches feel random.

## Mechanism, in my words
"Neutral" is the state where nobody has an advantage and both players look for the first hit. The fighting-game glossary defines it the same way: nobody blocking or being hit, with room to move. The JJS wiki says neutral happens at least twice per fight because the escape (ragdoll cancel) resets combos back to it.

In battlegrounds games the default neutral tool is **M1 trading**: both players swing, and whoever's first hit lands wins the exchange. The JJS wiki says ping, reaction speed and tracking decide trades, while small speed differences between characters' M1s rarely matter. Other neutral tools:
- **Front dash** to close distance; strong but easy to read.
- **Moves that beat both attacking and blocking** (JJS Black Death's chokehold), which force the opponent to approach carefully.
- **Mobility moves** to catch someone, which usually lack armor and can be interrupted.
- **Side-dash M1** to get around a block; answered by keeping a comfortable distance.

The neutral game is where the genre's skill shows. HBG's "Playstyles" page describes aggressive, passive (counter-waiting), neutral (switching) and hit-and-run players, and says passive play is "loathed" but beatable by circling behind with side dashes.

## Application to Smash Universe
- With 0.3 s hitstun and only push-back finishers, SMASH spends even more time in neutral than JJS. Neutral quality matters more for SMASH than for the genre leaders.
- Ping decides M1 trades. SMASH's server-authoritative hits make the lower-ping player win most trades; see [60](60%20Ping%20hitboxes%20and%20fairness%20complaints.md) and Track K for netcode.
- **Proposal:** give every hero at least one neutral tool beyond M1 (a fast poke ability, an approach with brief armor, or a zone-control move), and list it on the hero's note as "neutral tool".
- Bots should practise neutral behaviour (spacing, baiting) as well as combos; the [Arena AI](../../SMASH%20Systems/Arena%20AI.md) personalities already vary preferred range.

## Failure checklist
- [ ] A hero has no way to start an exchange except walking up and pressing M1.
- [ ] One hero's M1 range or speed wins every trade.
- [ ] Passive blocking beats all approaches.
- [ ] Mobility moves are uninterruptible and also start combos.

## Sources
- JJS Tips & Techs, Neutral and M1 Catching tabs: https://jujutsu-shenanigans.fandom.com/wiki/Tips_%26_Techs
- HBG Playstyles: https://heroes-battlegrounds.fandom.com/wiki/Playstyles
- Glossary: Neutral, Footsie, Whiff Punish, Zoning, Rushdown: https://glossary.infil.net/

## Evidence limits
Community strategy writing; no matches were watched.

## Next exercise
For each of the 60 released heroes, write one line naming its neutral tool. Any hero with "M1 only" goes on the balance list.

Related: [Track G index](INDEX.md) · [12 M1 anatomy](12%20M1%20four-hit%20chain%20anatomy.md) · [51 Kit patterns](51%20Character%20kit%20design%20patterns.md) · [Studio Mastery: counterplay visible](../../Studio%20Mastery/Player%20Experience%20and%20Production/02%20Make%20counterplay%20visible%20at%20the%20moment%20it%20matters.md)
