---
title: Joker combat identity packet
tags: [research, hero-identity, combat, joker, dc, injustice]
date: 2026-10-25
status: researched-proposal
implementation: false
---

# Joker combat identity packet

**Purpose:** the Joker shouldn't fight fair *in feel*, while staying fair in rules: every move looks like a gag until it hurts. Archetype: Trapper / Counter (decoy).

## Identity anchor
DC's page: a homicidal artist and agent of chaos, everything Batman fights and fears ([dc.com](https://www.dc.com/characters/the-joker)). Injustice specials: **Crowbar!** (three strikes, the third knocks away), **Laughing Gas** (a gas can thrown or kicked), **BANG!** (revolver), **Chattering Teeth** (wind-up teeth that explode), **Surprise Chompers** (random toys: teeth, caltrops, a walking penguin bomb, a rolling bomb), **Acid Blossom** (acid from the lapel flower). His trait **Joker's Wild** is a high/low parry; each success adds a "ha" that boosts his movement. His supers end with a rocket launcher or an electric chair gag. Source: [Injustice wiki, The Joker](https://injustice.fandom.com/wiki/The_Joker).

## Stance and body language
Loose, slouched, theatrical; arms out like a showman, then a sudden snap into violence. Leans into the opponent's space. Laughs physically (shoulders shaking). The crowbar is held casually over the shoulder.

## Current SMASH kit (pre-scale)
X Royal Flush (three giant cards fan, then hunt the target, 11 s) · C Laughing Gas (hold to aim, lob, 14-stud cloud for 5 s, 17 s) · V Crowbar Ambush (rush 17 studs, three crowbar swings, 28, short final knockdown, 14 s) · G Last Laugh (five chattering jaws sprint at the target, 30 s) · RMB Curtain Call (sidestep behind coloured smoke, leave a decoy jack-in-the-box, 11 s).

**Rule audit:** V's final knockdown conflicts; becomes a knockback.

## Key-by-key feel (proposal)
| Key | How it should feel |
|---|---|
| M1 | Crowbar weapon clips (already wired per [Animations 323](../../../02%20R6%20Animation/SMASH%20Production/Animations%20323.md)); add a showman flourish between hit 3 and 4 (a 2-frame twirl inside the existing timing). |
| X | Fans three oversized cards like a magician (0.3 s), then flicks them; they turn and hunt with a weak turn rate. |
| C | Lobbed canister; the gas is green with purple confetti specks and the victim's screen tints slightly. |
| V | **Signature:** a sprint with the crowbar raised, three swings, the last a golf swing. |
| G | Five chattering-teeth toys sprint and chomp; G may stun, so the last chomp can hold the target. |
| RMB | Puff of coloured smoke, he's elsewhere; a jack-in-the-box decoy sits where he was (it can pop for a tiny push as a gag). |

**Counter idea:** the Injustice "Joker's Wild" parry is the natural future special. Not part of the current kit.

## Pose ledger ideas (R6)
1. **Showman idle:** Root 0 / Torso slouch fwd 10°, tilt 8° / R arm 140° crowbar over shoulder / L arm 60° side, open palm / Support L.
2. **Card fan:** R arm 80° fwd / L arm 80° fwd, hands together then apart / Torso lean back 5° / Hold 0.3 s.
3. **Crowbar golf swing:** Torso yaw AT 70° to TT 60° / both arms 30° down-back to 150° up-fwd / Support L / Hold 2f.
4. **Laugh:** Torso lean back 20° / Head back 30° / arms 40° out / shoulder bob ±3° for 6 frames.
5. **Curtain bow (RMB):** Torso lean fwd 40° / R arm 60° across chest / L arm 90° side / Hold 4f before the smoke.

## VFX palette
Green #7ADA4A gas, purple #A96AEA confetti, white card faces with simple red/black suit shapes (no letters, no numbers), smoke puffs. Never beams.

## Counterplay
- X: T fan 0.3 s · A sharp turns beat the weak homing.
- C: T canister arc · A leave 14 studs.
- V: T crowbar raised, sprint · A block the first swing.
- RMB: T coloured smoke · A ignore the decoy, look for him.

## Cutscene beats (G)
1. Trigger: the first chattering jaw bites. 2. Commit: Joker leans into the camera, grinning. 3. Displacement: a dark theatre stage with a spotlight. 4. Escalation: pie gag, crowbar, gas. 5. Signature image: Joker bowing in the spotlight while teeth swarm the victim. 6. Resolution: a giant joke-bomb that bursts into confetti. 7. Handback: knockdown, a single card flutters down.

## Failure checklist
- [ ] Cards show letters, numbers or words.
- [ ] Gas has no clear edge (players can't see the safe zone).
- [ ] V knocks down.
- [ ] The decoy is identical to him (it should be a toy).

## Sources and what was read
- [Injustice wiki, The Joker](https://injustice.fandom.com/wiki/The_Joker): Special Moves, Character Trait, Other Moves, Super Move (community wiki).
- [dc.com The Joker](https://www.dc.com/characters/the-joker): meta description (official).
- Vault: [hero note](../../SMASH%20Roster/Joker.md), [earlier dossier](../../Quality%20Expansion/Characters/Joker.md).

## Evidence limits and next exercise
No footage watched. **Exercise:** test the gas cloud edge readability with three other effects on screen.

Related: [Track index](INDEX.md) · [Hero note](../../SMASH%20Roster/Joker.md) · [Earlier dossier](../../Quality%20Expansion/Characters/Joker.md) · [25 Harley Quinn](25%20Harley%20Quinn.md) · [87 Tricksters family](87%20Family%20-%20tricksters%20and%20gunslingers.md)
