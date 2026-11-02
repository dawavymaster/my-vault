---
title: "Awakening charge rules"
tags: [research, battlegrounds, genre, ultimate, meter, charge, deep-dive]
date: 2026-10-25
---
# Awakening charge rules

**Purpose.** Compare how quickly and from what the genre charges its ultimate, and list the edge cases SMASH must decide. Read this before tuning UltimateCharge172.

## Mechanism, in my words
- **JJS:** damage dealt only. About 286 damage (2000/7) fills the bar, which is roughly three opponents' worth of health. The bar empties if you switch characters. Some kits spend small amounts of awakening on their special (Vessel: 3 % per Combat Instincts).
- **TSB:** landing attacks fills it; The Strongest Hero's passive doubles the rate.
- **HBG:** damage on players, the top-3 statues and dummies; the Weakest Dummy gives only half of the normal gain. Switching characters costs 25 % per switch. Early logs show ultimate gain was raised twice and finishers on interactable objects gave extra gain (v1.3, v2.2).
- **UBG:** M1s and M2s fill it.
- **Duel-style meters:** SMASH Duels uses 0-100 in four bars, and a Super costs four bars.

Edge cases the genre has had to decide (from logs and wikis): dummy farming (HBG halves it), switching characters (wipe or tax), private-server "give ultimate" commands (sold as a pass), whether blocked damage counts, and character passives that change the rate.

## Application to Smash Universe
SMASH grants charge only from confirmed server damage (UltimateCharge172), and the tutorial restores previous charge afterwards. Open questions to settle and record:
1. **Bots:** does damage to arena bots charge at full rate? (HBG: dummies give half.) Bots fill quiet servers, so full-rate charge makes ultimates very frequent when no humans are present.
2. **Hero switching:** keep, tax or wipe the bar?
3. **Blocked damage:** does it count?
4. **Comeback share:** a fraction for damage taken ([21](21%20The%20escape%20resource%20economy.md))?
5. **Target pace:** how many ultimates per player per 5-minute round? **Proposal:** aim for about one per round for an average player and two for a strong one, then tune the fill amount to that.

## Failure checklist
- [ ] Players farm ultimates on bots or each other in a corner.
- [ ] Switching heroes after charging lets anyone use the strongest cinematic.
- [ ] The bar fills so slowly most players never see their cinematic (the game's biggest selling point).
- [ ] The bar fills so fast that cinematics interrupt every fight.

## Sources
- JJS combat tab, Awakenings: https://jujutsu-shenanigans.fandom.com/wiki/Template:CombatTabs ; Vessel (awakening cost): https://jujutsu-shenanigans.fandom.com/wiki/Vessel
- TSB The Strongest Hero (2x passive): https://the-strongest-battlegrounds.fandom.com/wiki/The_Strongest_Hero
- HBG Ultimate Mode, Weakest Dummy, Update Log: https://heroes-battlegrounds.fandom.com/wiki/Ultimate_Mode , https://heroes-battlegrounds.fandom.com/wiki/Weakest_Dummy , https://heroes-battlegrounds.fandom.com/wiki/Update_Log
- UBG M1: https://untitledboxinggame.fandom.com/wiki/M1
- SMASH: [Ultimates and cutscenes system](../../../01%20Cutscenes/SMASH%20Production/Ultimates%20and%20cutscenes%20system.md), [Duels](../../SMASH%20Systems/Duels.md), [Tutorial](../../SMASH%20Systems/Tutorial.md)

## Evidence limits
Rule descriptions; how often players awaken per life isn't published.

## Next exercise
From a server log of one FFA round with bots, count ultimates per player and the share of charge that came from bot damage; record both in the ultimates note.

Related: [Track G index](INDEX.md) · [08 Ultimate matrix](08%20Matrix%20-%20ultimate%20and%20awakening%20systems.md) · [21 Escape economy](21%20The%20escape%20resource%20economy.md) · [46 Training dummies](46%20Training%20dummies%20and%20practice%20tools.md)
