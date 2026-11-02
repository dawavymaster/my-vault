---
title: "Directional influence (steering while launched)"
tags: [research, battlegrounds, genre, knockback, directional-influence, deep-dive]
date: 2026-10-25
---
# Directional influence

**Purpose.** Describe the small "steer while flying" mechanic that gives a launched player some agency, and decide whether SMASH's knockbacks need it. Read this when tuning any knockback or launch.

## Mechanism, in my words
In JJS, holding a direction while you are flying from a hit slowly adds speed in that direction relative to your camera and removes speed in the opposite one. The wiki's example is an uppercut M1: holding nothing doesn't move you; holding forward sends you about 5 studs toward the attacker; holding back sends you about 5 studs away. Rotation is affected as well. It is small, but it can help you escape a follow-up when your evasive isn't ready.

Platform fighters (Smash Bros) made the same idea famous: knockback is a negotiation, not a sentence. The defender's input changes where they land, so the attacker must read it.

## Application to Smash Universe
SMASH has push-back finishers on the 4th M1, X/C/V knockbacks (never knockdowns) and the Spider-Man X launch (knockback, not knockdown, per the owner's 2026-10-24 exception).
- **Proposal:** add mild directional influence to all non-G knockbacks: while being pushed, the victim's move input adds up to about 15 % of the push speed sideways or backward. It gives agency without changing knockback distance much.
- It also reduces "fly into the void" deaths near map edges, a standard frustration.
- G knockdowns should keep their authored cinematic paths; no influence there.

## Failure checklist
- [ ] Influence is strong enough to cancel knockback entirely.
- [ ] Client and server disagree on the final position (rubber-banding).
- [ ] Influence applies during G cinematics and breaks the camera choreography.
- [ ] Knockback ignores map edges and drops players into the barrier.

## Sources
- JJS Mechanics tab, Ragdoll section (Directional Influence): https://jujutsu-shenanigans.fandom.com/wiki/Template:MechanicsTabs
- Glossary: Tech, Juggle, Knockdown: https://glossary.infil.net/
- SMASH: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) (Spider-Man X launch is knockback), [Movement and speed tiers](../../SMASH%20Systems/Movement%20and%20speed%20tiers.md)

## Evidence limits
One wiki section; the 5-stud figure is one example.

## Next exercise
Physics check in a test place: apply SMASH's current 4th-M1 push with and without a 15 % steer and compare landing spread over 30 trials. Hand the physics design to Track K for authority (who owns the victim's velocity).

Related: [Track G index](INDEX.md) · [20 Ragdoll states](20%20Ragdoll%20and%20knockdown%20state%20machine.md) · [07 Escape matrix](07%20Matrix%20-%20escape%20mechanics.md) · [34 Wall combos](34%20Environmental%20interactables%20and%20wall%20combos.md)
