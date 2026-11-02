---
title: "Deepwoken's posture, parry and feint model: what transfers"
tags: [research, battlegrounds, genre, deepwoken, posture, parry, feint, contrast]
date: 2026-10-25
---
# Deepwoken's posture, parry and feint model: what transfers

**Purpose.** Use Deepwoken, the Roblox game with the most formal melee defense, as a contrast to the battlegrounds giants, and pick the ideas that fit SMASH's fast hero brawling. Read this when SMASH's defense feels either too safe or too random.

## The model, in my words
- **M1 string:** usually three swings and a "flourish" kick that launches the target away, explicitly to prevent infinite combos. Flourish endlag can be skipped by casting a spell right after.
- **Getting hit applies stun** that slows you, disables rolling, cancels your swing and nullifies the hitbox of any spell you were casting (even though its animation continues).
- **Block = posture:** blocked hits fill a posture bar instead of costing health; when it overflows, the next blocked hit guard-breaks you for 1.05 s. Posture regenerates when not sprinting or blocking, on parries, on taunts.
- **Parry:** tap F; 1.2 s cooldown; a success resets the cooldown and grants 0.3 s of auto-parry; parrying cancels the attacker's action and damage even from behind; a missed parry becomes a block if you keep holding.
- **Shaky block:** trying to parry right after being hit puts you in a short state where you can't block, shown by shaking arms.
- **Feint:** M2 during a swing's windup cancels it (cooldown icon, slight endlag); feints only work without rhythm.
- **Roll:** i-frames; roll-cancel with feint for an extra roll.
- **Vent:** with 40+ tempo, push enemies away; can be parried, and failure stuns you.
- **Running attack** (more range, more windup and endlag) and **uppercut** (fixed windup speed, lifts the target, missing it immobilises you).
- **Combat tag** stops logging out mid-fight (PvP tag punishes leaving).
- HUD shows cooldown icons for roll, parry, block availability, feints and criticals.

## What transfers to SMASH
| Idea | Transfer? | Why |
|---|---|---|
| Posture/guard break | **Partly**: a short guard break after repeated blocks, capped at 0.35 s, owner approval required | Makes turtling costly |
| Parry cooldown reset on success | **Yes, inverted**: add a short lockout after a successful parry instead, because SMASH's miss-still-blocks parry is already generous | Prevents endless parries in FFA |
| Shaky block | **No** | Adds a hidden state that's hard to read at Roblox camera distance |
| Feint | **Yes, limited** | Gives attackers an answer to parry ([28](28%20Feints%20and%20cancels.md)) |
| Hit cancels a spell's hitbox | **Check**: confirm SMASH abilities are cancelled by hits during windup | Fairness |
| Defensive cooldown icons in the HUD | **Yes** | Players see when parry and dash are ready |
| Combat tag | **Yes, for any persistent stakes** | Stops leaving to dodge a loss |

## Failure checklist
- [ ] SMASH copies Deepwoken's slow, punishing pace into a fast hero brawler.
- [ ] Hidden states (shaky block) are added without clear visuals.
- [ ] A guard break exceeds 0.35 s.
- [ ] Ability hitboxes stay active after the caster is hit.

## Sources
- Deepwoken Combat page (served from the Posture title): https://deepwoken.fandom.com/wiki/Posture
- Deepwoken Combat Tag: https://deepwoken.fandom.com/wiki/Combat_Tag
- Deepwoken description (difficult, permanent character loss), platform data: https://www.roblox.com/games/4111023553
- DevForum lead (Deepwoken took its idea from Sekiro): https://devforum.roblox.com/t/1999076

## Evidence limits
Wiki descriptions; Deepwoken is an RPG with gear stats, so its numbers don't transfer directly.

## Next exercise
Read-only check: in SMASH's combat code, does a confirmed hit on a player during an ability's windup cancel that ability's hitbox? Record the answer in [Camera and controls](../../SMASH%20Systems/Camera%20and%20controls.md).

Related: [Track G index](INDEX.md) · [15 Block](15%20Block%20-%20frontal%20guard%20and%20its%20costs.md) · [16 Parry](16%20Perfect%20block%20parry%20and%20counter%20compared.md) · [28 Feints](28%20Feints%20and%20cancels.md)
