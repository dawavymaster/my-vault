---
title: "Shot list format for SMASH cutscenes"
tags: [research, shot-list, template, planning, claude-campaign, track-j]
date: 2026-10-25
---

# Shot list format for SMASH cutscenes

**Purpose:** one standard shot-list format that every SMASH cutscene uses, readable by the owner and directly implementable in the director modules. The three example shot lists (notes 61 to 63) use it.

## Mechanism (own words)

A shot list describes each shot in words: size, angle, movement, lens, subject and action. StudioBinder notes that many cinematographers previsualise with shot lists rather than boards, because they're quicker on set. Their shot list example for a fight scene also records whether the wide is static, tracking or crane, because movement details matter.

SMASH adds what a runtime cutscene needs: exact timing on one clock, FOV, which actor is screen-left, VFX and sound events, cheats, and the reason for each cut.

## The format

Header:
```
HERO / MOVE: ...            DURATION: 40.0 s (authored clock; map via UltimateConfig101)
OBJECTIVE (one sentence): what the viewer must feel/understand by the end
AXIS AT START: hero L / victim R, axis runs world +X
SETS: arena (real) | stage-dim | remote CineSet "..."
CONTACT LEDGER: c1 @ t, c2 @ t ...    DAMAGE EVENT: @ t (server DamageAt)
FLASH BUDGET: n/3    SLOW-MO BUDGET: n/2
```

Per shot (one row each):

| Col | Meaning | Example |
|---|---|---|
| # | shot id | 07 |
| In–Out | seconds on the master clock | 12.40–14.10 |
| Dur | seconds | 1.70 |
| Size | XWS/WS/FS/MS/MCU/CU/ECU (note 01) | MS |
| Angle | eye/low/high/overhead/Dutch° | low 15° |
| FOV | value or curve | 35→32 breathe |
| Move | one primary (note 06) | push-in 2 studs, Sine InOut |
| Subject / L-R | who is where | hero L, victim R |
| Action | what happens (verbs) | Panther lands, claws spark |
| Contact | yes/no plus id | c2 at 13.20 |
| VFX (non-mesh) | emitters, beams, trails | violet kinetic trail on claws |
| SFX / music | marker | claw ring, red section start |
| Transition out | cut / cut on action / match / whip / gate | cut on action (overlap 2 f) |
| Cut reason | Murch top criterion (note 13) | story: shows the pounce lands |
| Cheat | ledger (note 29) | victim +2 X at cut |

Footer: **return composition** (note 30), **handback state** (note 55), **known risks**.

## Rules for writing it
- Times add up exactly to the duration. Totals are checked.
- Every contact appears in a shot with both bodies visible.
- Owner rules are restated in the header (G-only knockdown, non-mesh VFX, element colours, no blinding white, letterbox, white subtitles).
- Shots under 0.25 s are allowed only for impact frames or flashes, and are marked as such.

## Failure checklist
- [ ] Durations that don't sum to the total.
- [ ] Missing FOV or size.
- [ ] A contact without a both-bodies shot.
- [ ] VFX listed without a body-safe position.
- [ ] No handback footer.

## Sources (what was read)
- StudioBinder "What is previs" (shot lists as a previs form) and "How to shoot dynamic fight scenes" (fight shot-list example): https://www.studiobinder.com/blog/what-is-previs-previsualization-in-film/, https://www.studiobinder.com/blog/how-to-shoot-dynamic-fight-scenes-that-keeps-audience-attention/ (secondary).
- Vault: [Ultimates and cutscenes system](../../SMASH%20Production/Ultimates%20and%20cutscenes%20system.md) (authored clock, DamageAt), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).

## Evidence limits
The format is original and hasn't yet been used to implement a cutscene.

## Next exercise
Convert one existing SMASH cutscene's director module into this format (reverse-engineer it) to test whether the columns capture everything the code needs.

Related: [A director packet Claude can execute and falsify](../../Studio%20Mastery/Cinematics%20and%20R6%20Combat/14%20A%20director%20packet%20Claude%20can%20execute%20and%20falsify.md) · [Shot contracts and continuity ledgers](../../Directed%20Production/Direction%20and%20Trailers/02%20Shot%20contracts%20and%20continuity%20ledgers.md) · [Black Panther shot list](61%2040-second%20shot%20list%20Black%20Panther%20Panthers%20Hunt.md) · [INDEX](INDEX.md)
