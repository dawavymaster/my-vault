---
title: Effort vocal sets for R6 fighters
tags: [research, audio, voice, efforts, vocalizations]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Effort vocal sets for R6 fighters

**Purpose:** define a small set of non-verbal vocals (grunts, exhales, pain, KO) per hero so fights feel physical, without the cost of a full fighting-game recording.

## Mechanism
Mortal Kombat 1 records a core of over 50 effort and reaction categories per actor, yielding roughly 300-400 files, about half used in the core gameplay loop; grouping them into a few dozen categories lets the team "choreograph" fights for any character pairing. Special moments (Fatal Blows) get custom efforts. God of War Ragnarok tightened creature vocal envelopes (ADSR) for a staccato feel in combat. Efforts make blows feel like they cost energy; pain reactions confirm hits on the victim.

The economics: efforts are the most repeated vocal content, so they need several variants each and must be short.

## Application to Smash Universe
A minimum viable set per hero (about 20-24 files):

| Category | Variants | Length | Used on |
|---|---|---|---|
| Light effort (exhale/huh) | 4 | 0.15-0.35 s | M1 swings (not every one: ~1 in 3) |
| Heavy effort (yell) | 3 | 0.4-0.8 s | finisher, X/C/V |
| Light pain | 4 | 0.2-0.4 s | taking a T1+ hit (rate-limited) |
| Heavy pain | 2 | 0.5-0.9 s | T2 hits |
| Knockdown / KO | 2 | 0.8-1.5 s | G knockdown, round KO |
| Grab strain | 2 | 0.5-1 s | grab hold |
| Jump/land | 2 | 0.2-0.4 s | optional |
| Taunt laugh/breath | 1-2 | <1 s | optional |

Rules:
- Rate-limit: one effort per speaker per ~0.6 s; pain vocals one per victim per ~0.8 s.
- Never during the hero's own voice line.
- Non-human heroes (Doomsday, Venom, Hulk) can share creature-type bases with per-hero processing ([51](51%20Voice%20processing%20for%20character%20types.md)).
- Generated or recorded efforts follow the same licensing and consent checks as lines ([62](62%20AI%20voice%20cloning%20risk%20review.md)); an effort set from a generic, properly licensed voice is lower risk than a cloned likeness.

## Failure checklist
- [ ] An effort on every M1 (fatigue).
- [ ] Pain vocals stacking in a combo.
- [ ] Efforts louder than impacts.
- [ ] Efforts that are actually words (they become lines and need subtitles).
- [ ] One effort file per category (machine-gun effect).

## Sources
- [A Sound Effect: Mortal Kombat 1](https://www.asoundeffect.com/mortal-kombat-1-game-audio/): read via fetch summary (50+ categories, 300-400 files, choreography).
- [A Sound Effect: God of War Ragnarok](https://www.asoundeffect.com/god-of-war-ragnarok-game-audio/): read via fetch summary (tight ADSR on vocals).

## Evidence limits
Set size is a proposal scaled down for a Roblox team; no SMASH effort sets exist in the vault as far as this session found.

## Next exercise
Pick one hero and list effort files needed; check whether any current Sound135 cues already serve as efforts (e.g. `inhale`).

Related: [Index](INDEX.md) · [17 Grab and throw audio](17%20Grab%20and%20throw%20audio.md) · [07 M1 string escalation](07%20M1%20string%20escalation%20without%20fatigue.md) · [R2 Hero sound identity template](R2%20Hero%20sound%20identity%20template.md)
