---
title: Outcome vocabulary - hit, whiff, block, parry
tags: [research, audio, combat, block, parry, feedback]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Outcome vocabulary: hit, whiff, block, parry

**Purpose:** make every combat outcome sound different enough that a player knows what happened without looking at the health bar.

## Mechanism
Fighting games teach players a small, fixed "sound alphabet" for outcomes. Street Fighter 6 added distinct cues for high, mid and low hits and for cross-ups, developed with blind players, which shows the alphabet can carry real decision information. Mortal Kombat 1 uses shared core impacts and blocks for basic attacks and custom ones for weapons and magic. The rule behind both: the *outcome* decides the sound family; the *move* only flavours it.

Typical families:
- **Whiff:** only the swing (whoosh), no impact. Quieter than a hit. It must never contain a transient that could be mistaken for contact.
- **Hit:** whoosh plus impact (transient + body + tail) at the tier of the move.
- **Block:** a duller, shorter, more "absorbed" impact, often with a guard material (forearm, shield, energy barrier) and less low end. One tier lighter than the hit.
- **Parry / perfect block:** a bright, short, *ringing* accent with a clear pitch and a sense of reversal. It is a reward and should be unmistakable and slightly musical.
- **Guard break / counter:** a cracking, splitting sound. It reports that defence failed.
- **Armour / super armour absorb:** a heavy thud without the victim's pain vocal.

## Application to Smash Universe
SMASH has M1 strings, blocks and the owner-approved short M1/parry and X/C/V grab limits. Proposed families:

| Outcome | Attacker hears | Victim hears | Notes |
|---|---|---|---|
| Whiff | own whoosh (2D, quiet) | attacker's whoosh in 3D | no impact layer at all |
| M1 hit | whoosh + T0 impact | same from the attacker's position | confirmed by server |
| Block | dull guard thud, no pain vocal | same | one tier lighter |
| Parry | bright ring + short reversal swoosh | ring + "denied" low drop | the clearest sound in the alphabet |
| Grab connect | cloth grab + grunt | same | see [17 Grab and throw audio](17%20Grab%20and%20throw%20audio.md) |
| G knockdown | T3 impact + body-fall | same + own pain vocal | G only |

Keep the alphabet *global*: every hero's block sounds like the same family, with at most a material swap (Captain America's shield block rings metal, Hulk's forearm block thuds). Players should learn it once.

## Failure checklist
- [ ] Block and hit differ only in volume.
- [ ] Parry has no pitched or ringing element.
- [ ] Whiff includes an impact-like click.
- [ ] Heroes invent their own block families (alphabet fragments).
- [ ] Outcome sound fires from a client prediction that the server later rejects.

## Sources
- [Automaton: Street Fighter 6 accessibility with blind players](https://automaton-media.com/en/news/20230502-18743/): search-result summary only (distinct high/mid/low and cross-up hit cues).
- [A Sound Effect: Mortal Kombat 1 audio](https://www.asoundeffect.com/mortal-kombat-1-game-audio/): read via fetch summary (shared core impacts/blocks, custom weapon/magic).
- Vault: [Block and parry outcome vocabulary](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Combat%20design/Block%20and%20parry%20outcome%20vocabulary.md) and [A21 Block guard impact and parry outcomes](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/21%20Block%20guard%20impact%20and%20parry%20outcomes.md).

## Evidence limits
SF6 detail comes from a news summary, not Capcom documentation. Families are design proposals.

## Next exercise
Blind test: play 20 random outcome sounds to someone who has played SMASH for 10 minutes and ask them to name hit, block, parry or whiff. Below 90% correct means the alphabet is not distinct enough.

Related: [Index](INDEX.md) · [01 Combat audio as information](01%20Combat%20audio%20as%20gameplay%20information.md) · [03 Weight tiers](03%20Weight%20tiers%20matched%20to%20hitstop.md) · [R1 Recipes](R1%20Recipes%20per%20move%20tier.md)
