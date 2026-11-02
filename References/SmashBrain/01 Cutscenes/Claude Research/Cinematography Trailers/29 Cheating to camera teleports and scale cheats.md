---
title: "Cheating to camera teleports and scale cheats"
tags: [research, cinematography, staging, cheats, claude-campaign, track-j]
date: 2026-10-25
---

# Cheating to camera teleports and scale cheats

**Purpose:** give SMASH explicit permission and rules to "cheat" positions, scale and props per shot, the way AAA cinematics do, while keeping a ledger so cheats never leak into gameplay or appear on screen.

## Mechanism (own words)

A camera sees only one view, so anything outside that view, or between cuts, can be wrong without consequence. Film crews move furniture between setups. Animators pose characters only for the lens. Fighting games teleport characters between cuts. The MK11 fixed-camera footage shows characters visibly teleporting or shifting mid-animation, and those jumps are always hidden by the real edit (EventHubs). Kinds of cheats:

| Cheat | Example | Hidden by |
|---|---|---|
| **Position teleport** | the victim jumps 3 studs between shots so the next composition works | the cut itself; a gate flash |
| **Distance cheat** | the fist goes "through" the victim's space in a fist-to-lens shot | the victim off-frame in that shot |
| **Scale cheat** | the hero or a prop is scaled up 1.2 to 2× in a hero shot | no reference object in frame |
| **Prop cheat** | a weapon or construct exists only in one shot | the cut |
| **Time cheat** | the same impact shown twice from two angles | a deliberate stylistic repeat |
| **Set cheat** | the background is a different remote set that matches in tone | lighting continuity |
| **Lighting cheat** | a hero key light that appears only in close-ups | nobody notices if the colour matches |

Rule of thumb: a cheat is safe if the viewer can't compare the before and after inside one continuous shot.

## SMASH-specific constraints
- SMASH builds stripped, anchored **cosmetic doubles** of real characters (PrimeActor184) and remote **CineSets** ([Ultimates and cutscenes system](../../SMASH%20Production/Ultimates%20and%20cutscenes%20system.md)). Cheats should act only on doubles and sets, *never* on real gameplay characters. The server still owns real positions and damage.
- **Scale cheats on R6:** scaling a double with `Model:ScaleTo()` keeps proportions. Keep each double's scale constant within a shot.
- **The return must be honest.** The handback shot must show positions consistent with the real post-cutscene gameplay state (note 30). The cheat budget ends at the return gate.

## Cheat ledger (add to every shot list)

```
shot 14 | victim double moved +3.0 studs X at cut 13>14 | hidden by cut | real victim unaffected
shot 21 | Hulk double ScaleTo(1.4) | low angle, no reference props | reset at cut 22
```

## Failure checklist
- [ ] Cheat visible inside a shot (a pop).
- [ ] Real character (not the double) moved by the cinematic.
- [ ] Scale cheat persists into the next shot that has a reference object.
- [ ] Return composition doesn't match the real gameplay positions.
- [ ] A cheat undocumented, so a later editor "fixes" it and breaks the shot.

## Sources (what was read)
- EventHubs on the MK11 Fatal Blow fixed-camera mod (teleports hidden by editing): https://www.eventhubs.com/news/2019/may/13/fatal-blows-fixed-camera-angle-mortal-kombat-11-look-considerably-different-still-pretty-awesome (press).
- 80.lv on lighting changes at cuts: https://80.lv/articles/exploring-mk11s-fatal-blows-from-side-angle (press).
- Vault: [Ultimates and cutscenes system](../../SMASH%20Production/Ultimates%20and%20cutscenes%20system.md) (PrimeActor184 doubles, CineSet132).

## Evidence limits
The general cheat taxonomy comes from production knowledge. Only the MK teleport observation has a source here.

## Next exercise
Add a cheat ledger column to the next SMASH shot list and run the fixed-camera QA render (note 26) to confirm that every cheat stays hidden.

Related: [MK11 Fatal Blow](26%20MK11%20Fatal%20Blow%20gating%20length%20and%20camera%20edits.md) · [Coverage](04%20Coverage%20for%20a%20runtime%20cutscene.md) · [Landing the super back](30%20Landing%20the%20super%20back%20on%20the%20fight%20line.md) · [INDEX](INDEX.md)
