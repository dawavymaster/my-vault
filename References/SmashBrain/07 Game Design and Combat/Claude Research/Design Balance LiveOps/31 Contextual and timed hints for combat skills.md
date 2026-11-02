---
title: "Contextual and timed hints for combat skills"
tags: [research, design, onboarding, tutorial, hints]
date: 2026-10-25
status: research-complete-implementation-false
---
# Contextual and timed hints for combat skills

**Purpose.** Teach SMASH's deeper skills (block, parry, Q dash, ultimate timing) at the moment they matter, instead of front-loading them in a tutorial nobody reads.

## Mechanism
Roblox's Onboarding techniques page describes three tools:
- **Visual elements**: arrows, highlights, in-world signs, trails. Prominent visuals beat text; highlight the exact button instead of describing it; visuals cross languages and help young or reading-averse players.
- **Contextual ("just in time") tutorials**: triggered by play, such as picking up a new item. They improve retention because the player practises immediately, shorten onboarding, and reduce cognitive load by delaying non-essential lessons.
- **Timed hints**: shown only to players who are stuck after a delay chosen from playtests, shown once, and only to those who need them. Example: if most players find a button within 10 s, highlight it at 11 s.
The page also stresses feedback: hit flashes, damage numbers, low-health screen pulse, health bars and reward pop-ups teach combat without a separate tutorial.

## Application to Smash Universe
Triggers worth wiring (proposals):

| Trigger | Hint |
| --- | --- |
| Player takes a full 4-hit M1 string 3 times without blocking | brief "Hold block" highlight on the block key or button |
| Player blocks 10 hits but never parries | "Tap block just before a hit to parry" with a timing ring |
| G meter full for 20 s and unused | pulse the G card once |
| Player stands still in a long enemy wind-up twice | "Q to dash out" highlight |
| First pack affordable | shop button badge (not a pop-up) |
| First time a hero with a green hold ability is picked | "hold, then release" icon on that card |

Rules: each hint shows once per account (store a flag), never during the first 10 s of a round, never over the ability cards' original text size rule, and it is visual first. Timing values come from observing new players, then A/B testing ([44](44%20Experiments%20and%20configs%20for%20safe%20tuning.md)).

## Failure checklist
- [ ] Hints repeat every round and annoy veterans.
- [ ] Hints cover the fight or the HUD.
- [ ] A hint teaches something the hero cannot do.
- [ ] Hint flags not saved, so rejoining resets them.
- [ ] Text-only hints for mobile players.

## Sources
- Roblox, Onboarding techniques (visual elements, contextual tutorials, timed hints, feedback): https://create.roblox.com/docs/production/game-design/onboarding-techniques. Read in full.
- Roblox, Introduction to quest design (quests as tutorials): https://create.roblox.com/docs/production/game-design/introduction-to-quest-design. Read in full.
- Local: [Tutorial](../../SMASH%20Systems/Tutorial.md), [Menus and UI](../../../11%20UI%20and%20UX/SMASH%20Production/Menus%20and%20UI.md).

## Evidence limits
Trigger thresholds (3 strings, 10 blocks, 20 s) are proposals and need playtest calibration.

## Next exercise
Write the hint table as a spec with flag names and the funnel step each hint should improve ([42](42%20Funnels%20for%20onboarding%20shop%20and%20packs.md)).

Related: [Track L index](INDEX.md) · [30 First five minutes](30%20First%20five%20minutes%20onboarding%20for%20a%20fighter.md) · [Offer hints without taking ownership](../../Studio%20Mastery/Player%20Experience%20and%20Production/65%20Offer%20hints%20without%20taking%20ownership%20of%20the%20players%20next%20discovery.md) · [Onboarding funnels with observable steps](../../Development%20Studies/Analytics%20and%20live%20operations/Onboarding%20funnels%20with%20observable%20steps.md)
