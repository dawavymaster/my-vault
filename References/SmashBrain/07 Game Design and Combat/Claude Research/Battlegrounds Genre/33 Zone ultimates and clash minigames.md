---
title: "Zone ultimates and clash minigames (domains, beam clashes)"
tags: [research, battlegrounds, genre, domain, clash, ultimate, deep-dive]
date: 2026-10-25
---
# Zone ultimates and clash minigames

**Purpose.** Describe JJS's domains and beam clashes, the genre's most distinctive ultimate systems, and decide what fits SMASH's clash ideas. Read this before designing any area ultimate or "two ultimates collide" moment.

## Domains, in my words
A domain is a large destructible dome (about a 37.5-stud radius) cast after a 1.25 s hand-sign windup (1.5 s for two of them). Everyone inside gets a pop-up and is subject to a "sure-hit" rule for the domain's duration. Rules that keep it fair:
- It can't be cast airborne, inside or near another domain, and it's cancelled if the caster is hit during the cast (a few domains are immune during their windup).
- Casting at the same time as another domain starts a **domain clash** that decides which one wins.
- Domains can be destroyed from outside, and some kits have anti-domain tools.
- Each domain has a different rule set: one freezes everyone inside for 14 s but doesn't interrupt actions already in progress; one hits everyone with constant small slashes that can be blocked for reduced damage and can't kill a blocker; one turns the domain into a gambling minigame; one holds a trial where defendants choose answers within 3 s.

## Beam clashes, in my words
When two ultimate beams collide, both players enter a quick-time event: press one of three prompted buttons (W, A or D on PC; on-screen buttons on mobile) to push your side of a shared meter. After 10 s, whoever has more progress wins and their beam fires for 3 s. The patch that set these numbers also gave all beams the same starting weight (V1.82), so the outcome is pure input skill.

## Application to Smash Universe
- SMASH Duels already has a **Clash** with wagers of 0-3 bars ([Duels](../../SMASH%20Systems/Duels.md)). The JJS beam clash is the arena equivalent. **Proposal:** when two G beams (Superman heat vision, Cyclops, Goku Kamehameha) are fired at each other within a short window, trigger a 3-5 s button-mash clash with a cinematic two-shot camera. Short, because SMASH rounds are 5 minutes.
- Domains map loosely onto heroes with "world" ultimates (Doctor Strange mirror dimension, Green Lantern constructs, Darkseid). A domain-like G must keep the caster interruptible during its windup and must not freeze bystanders for 14 s (control denial is G-only and must stay short and authored).
- Domain minigames (gambling, trial) show players enjoy rule-changing ultimates; SMASH's cinematic format can deliver that as authored story beats instead.

## Failure checklist
- [ ] A zone ultimate freezes many players for a long time with no escape.
- [ ] A clash QTE takes so long that the rest of the server waits.
- [ ] Mobile players can't press clash prompts as fast as PC players.
- [ ] Domain-like effects use mesh VFX outside the Green Lantern exception.

## Sources
- JJS Domain Expansion (cast time, radius, conditions, domain list): https://jujutsu-shenanigans.fandom.com/wiki/Domain_Expansion
- JJS Mechanics tab, Beam Clashing: https://jujutsu-shenanigans.fandom.com/wiki/Template:MechanicsTabs
- JJS update log V1.82 (clash duration 5 to 10 s, equal starting weight): https://jujutsu-shenanigans.fandom.com/wiki/Update_Log/V1.90_to_V1.81
- SMASH: [Duels](../../SMASH%20Systems/Duels.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (non-mesh VFX, GL exception)

## Evidence limits
Wiki descriptions only; the feel of the clash QTE was not experienced.

## Next exercise
Write a one-page "arena beam clash" spec: trigger window, duration, input per platform, camera, reward, failure case. Mark which parts reuse Duels' DuelSpecials165 Clash logic.

Related: [Track G index](INDEX.md) · [32 Startup and cinematics](32%20Awakening%20startup%20invulnerability%20and%20cinematics.md) · [08 Ultimate matrix](08%20Matrix%20-%20ultimate%20and%20awakening%20systems.md) · [52 Duels](52%20Ranked%20duels%20and%20binding%20vows.md)
