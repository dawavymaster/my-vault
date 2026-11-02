---
title: "Anti-run pursuit rules"
tags: [research, battlegrounds, genre, anti-run, kiting, pursuit, deep-dive]
date: 2026-10-25
---
# Anti-run pursuit rules

**Purpose.** Describe how the genre stops players from running away forever after taking a bad trade, and what SMASH could use. Read this when matches stall because hurt players flee.

## Mechanism, in my words
Fleeing is a natural response in an open-server game with health regeneration: get hit, run, regen, come back. Several systems push against it:
- **JJS anti-run:** if your target turns away from you and runs, and your front dash goes on cooldown while you chase, the game gives you a special "front" side dash that you can use repeatedly while your cursor stays on the target, until the normal front dash is ready. It stops working if the runner turns back to face you or you turn away.
- **Low-health slowdown:** JJS reduces walk and run speed down to 90 % at critical health; HBG made run speed drop with low health (update 2.4); Deepwoken slows you as health falls.
- **Fewer escapes in the environment:** JJS limits wall jumps to 3/2/1 depending on health band.
- **Regeneration delay:** JJS regenerates 1 HP/s starting 1 s after damage; HBG slowed health regen (2.4). Slow regen makes running less profitable.
- HBG's Playstyles page calls "hit and run" a style "everyone loathes" and notes the low-health speed penalty makes it harder than it looks.

## Application to Smash Universe
SMASH rounds are timed (5:00) FFA with KOs as the score, so a fleeing player costs the chaser time and denies a KO.
- **Proposals to test (owner approval needed because they touch shared movement speeds):**
  1. Low-HP slowdown of about 10 % below 25 % HP, applied to sprint only.
  2. A pursuit assist like JJS's: when the target is facing away and running, the chaser's Q cooldown is shortened by 30 %.
- Check SMASH's health regeneration rule; if it regenerates quickly out of combat, fleeing is too profitable.
- Speedsters (Flash, A-Train) are natural chasers and runners at once; their speed tiers already exceed the default, so test pursuit rules against them specifically.

## Failure checklist
- [ ] A pursuit assist works on someone who is fighting back (it should only trigger on fleeing).
- [ ] Low-HP slowdown makes losing feel hopeless and unescapable.
- [ ] Speedsters become unkillable or unescapable.
- [ ] Fleeing to regenerate is still the best play.

## Sources
- JJS Mechanics tab, Anti-Run and Health: https://jujutsu-shenanigans.fandom.com/wiki/Template:MechanicsTabs
- JJS Movement tab (low-HP speed, wall jumps by HP): https://jujutsu-shenanigans.fandom.com/wiki/Template:MovementTabs
- HBG update log v2.4: https://heroes-battlegrounds.fandom.com/wiki/Update_Log ; Playstyles: https://heroes-battlegrounds.fandom.com/wiki/Playstyles
- Deepwoken Combat page (health affects agility): https://deepwoken.fandom.com/wiki/Posture
- SMASH: [Movement and speed tiers](../../SMASH%20Systems/Movement%20and%20speed%20tiers.md), [Match flow](../../SMASH%20Systems/Match%20flow.md)

## Evidence limits
Wiki descriptions; SMASH's regeneration rule wasn't checked for this note.

## Next exercise
Record SMASH's health regeneration rate and delay from config (read-only) and add it to [Camera and controls](../../SMASH%20Systems/Camera%20and%20controls.md); then estimate how long a fleeing player needs to recover 50 % HP.

Related: [Track G index](INDEX.md) · [36 Regen and kill rewards](36%20Health%20regen%20low-HP%20speed%20and%20kill%20rewards.md) · [06 Dash matrix](06%20Matrix%20-%20dash%20and%20mobility.md) · [54 Complaints](54%20What%20players%20complain%20about.md)
