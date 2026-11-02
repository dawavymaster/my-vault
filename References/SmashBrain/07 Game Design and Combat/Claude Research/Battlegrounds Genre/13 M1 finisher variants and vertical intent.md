---
title: "M1 finisher variants and vertical intent (neutral, uppercut, downslam)"
tags: [research, battlegrounds, genre, m1, finisher, uppercut, downslam, deep-dive]
date: 2026-10-25
---
# M1 finisher variants and vertical intent

**Purpose.** Explain how the genre turns one button into three finishers using the jump key, and how SMASH could borrow the idea without knockdowns. Read this before designing the fourth M1 or any aerial basic attack.

## Mechanism, in my words
The fourth M1 reads the attacker's vertical state:
- **Grounded (neutral):** knocks the target back. In JJS it has the shortest ragdoll.
- **Rising (holding jump):** uppercut. Launches the target up; the longest ragdoll because airtime adds to it. Sets up air follow-ups.
- **Falling (M1 after a jump):** downslam. Grounds the target. In JJS it is unblockable and ignores ragdoll; in TSB it "bypasses defense and pins into ragdoll" but can't slam the same opponent twice in one ragdoll window; in HBG it is jump + left click and unblockable.

The beauty is that the input is free (jump is already held during movement), the outcome is predictable, and the variants answer different situations: neutral to reset, uppercut to extend, downslam to beat a blocker. Advanced players push it further. JJS "uppercut surfing" delays the fourth hit and jumps on the target's head for extra height; HBG's "side dash downslam" is three M1s, then side dash, then an aerial downslam.

Each variant also has a cost: downslamming a ragdolled target in JJS fills their escape bar faster, so the strongest option feeds the defender's comeback.

## Application to Smash Universe
SMASH can't ragdoll on M1s (only G knocks down). The idea that survives is **vertical intent selects the finisher's direction and property**, with no knockdown:
- Neutral 4th hit: push back (current).
- Rising 4th hit: pop the target a short distance up (a small vertical impulse, they stay in control and can act on landing), giving the attacker a moment to follow with an anti-air ability.
- Falling 4th hit: a "guard-crushing" overhead that ignores block for that one hit but does not knock down.
All three must stay inside the 0.3 s hitstun and the 0.35 s control cap. **Owner approval needed**, because a popped-up player has restricted movement for a moment.

## Failure checklist
- [ ] Any variant knocks down or ragdolls (violates G-only).
- [ ] The rising variant creates an air lock longer than 0.35 s.
- [ ] The overhead is unblockable AND fast, leaving no counterplay.
- [ ] The variant chosen doesn't match what the player's body is doing (falling but neutral finisher plays).
- [ ] Animations for the three variants are indistinguishable at combat camera distance.

## Sources
- JJS combat tab (M1 variants table): https://jujutsu-shenanigans.fandom.com/wiki/Template:CombatTabs
- JJS Tips & Techs (uppercut surfing, true downslam): https://jujutsu-shenanigans.fandom.com/wiki/Tips_%26_Techs
- TSB guide (uppercut, downslam rule): https://games.gg/roblox/guides/the-strongest-battlegrounds-combat-guide/
- HBG main page and Dash page (jump + left click downslam, side dash downslam): https://heroes-battlegrounds.fandom.com/wiki/Heroes_Battlegrounds , https://heroes-battlegrounds.fandom.com/wiki/Dash
- DevForum lead (4th M1 becomes downslam or uppercut): https://devforum.roblox.com/t/4672287
- SMASH rule: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) 2026-10-12 and 2026-10-17

## Evidence limits
Behaviour is from wikis; the exact launch heights and slam rules weren't measured.

## Next exercise
Prototype only the falling overhead in a private test place (no live change): measure how often a blocking dummy is hit by it over 50 attempts and whether players notice the tell. Keep the other two variants on paper until the owner rules.

Related: [Track G index](INDEX.md) · [12 M1 anatomy](12%20M1%20four-hit%20chain%20anatomy.md) · [63 G-only reconciliation](63%20Reconciling%20genre%20knockdown%20with%20the%20G-only%20rule.md) · [A R6 combat animation](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/INDEX.md)
