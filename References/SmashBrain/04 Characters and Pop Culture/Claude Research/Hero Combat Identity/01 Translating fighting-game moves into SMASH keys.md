---
title: Translating fighting-game moves into SMASH keys
tags: [research, combat, kit-design, frame-data, hero-identity]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Translating fighting-game moves into SMASH keys

**Purpose:** many roster heroes already have official fighting-game move lists (Mortal Kombat, Injustice, Marvel vs. Capcom, Smash Bros., Dragon Ball FighterZ). This note is the method for turning those moves into a SMASH kit without copying a 2D game's control logic into a 3D cooldown brawler.

## How the source games are built (in my own words)

- **2D fighters (MK, Injustice, MvC, DBFZ)** spend a shared meter. A special is cheap and repeatable; an enhanced/"meter burn"/amplified version adds one property (armour, an extra hit, a bounce). A super is a long paired cinematic. A **character trait** (Injustice) or **variation** (MK) is the hero's unique mechanic.
- **Platform fighters (Smash)** have no meter: four specials, a final smash, and weight/launch physics.
- **Frame data** counts 60 fps frames: startup (before the hit can land), active, recovery, and advantage on block. A move that is very negative on block is a gamble.

SMASH is different from all of them: abilities sit on **cooldowns**, the camera is 3D third-person, aim is a crosshair, and network latency adds roughly 0.1–0.2 s to everything the victim sees.

## The mapping

| Source element | SMASH slot | Translation rule |
|---|---|---|
| Normals / basic string | M1 (4 hits) | Copy the *style* (jab-cross, sword arcs, kicks), not the stun values. The 4th hit is the finisher. |
| Fast projectile or poke special | X | Short tell, modest cooldown, readable lane. |
| Movement/assault special (teleport, dash-strike, tackle) | C | Commits the hero's body; punishable on whiff. |
| Utility special (counter, buff, trap, grab) | V | The hero's tactical identity move. |
| Super / X-ray / Fatal Blow / Final Smash | G | Only slot allowed to stun or knock down; may become a cinematic. |
| Character trait / variation mechanic | Special key (RMB) | Usually mobility or a stance; must not stun. |
| Meter burn / amplify | (no meter) | Either drop it, or bake one property into the base move and raise the cooldown. Never stack both versions. |

## Startup bands for SMASH (proposal)

Source examples, all 60 fps:
- Mario jab 1 starts in 2 frames, his up-special in 3 with invulnerable frames 3–6 ([UFD Mario](https://ultimateframedata.com/mario)).
- Bowser's forward smash takes 22 frames with brief armour, his Fire Breath 23–44 depending on charge ([UFD Bowser](https://ultimateframedata.com/bowser)).
- MK11 Scorpion's spear starts in about 17 frames and is roughly −65 on block; Hell Port takes 23 frames ([Dashfight MK11 Scorpion](https://dashfight.com/mk11/characters/scorpion-462/guides)).
- DBFZ Vegeta's Galick Gun super is 9+4 frames, his teleporting Super Dash Kick (heavy) 29–36 frames ([Dustloop Vegeta](https://www.dustloop.com/w/DBFZ/Vegeta)).

Because the victim sees everything late, sub-0.15 s startups on damaging abilities feel unreactable in Roblox. Proposed bands:

| Band | Seconds | 60 fps frames | Use |
|---|---|---|---|
| Instant | ≤0.15 | ≤9 | Special-key mobility, counters' activation, M1 first hit |
| Quick | 0.2–0.35 | 12–21 | X pokes and projectiles |
| Committed | 0.35–0.6 | 21–36 | C/V assaults, grabs, traps |
| Warned | 0.8–1.4 | 48–84 | G, always with a ground or sky warning |

Keep the fighting-game *ratio* even when absolute numbers change: if a hero's source super is famously slow (Saitama's Serious Punch, Vegeta's Final Flash, Cyborg's charged cannon), keep its G at the slow end; if the source teleport is fast (Raiden, Scorpion), keep C at the quick end of Committed.

## Block and punish translation

A source move that is very unsafe on block (Scorpion's spear) should become, in SMASH, a move with a long recovery on whiff or block that leaves the user exposed. That is how the risk of the source survives without meter.

## Failure checklist
- [ ] Both the base and the "meter burn" version were turned into separate keys.
- [ ] A projectile was given a 2D-game startup of under 0.15 s.
- [ ] The source move's stun or knockdown was copied to X/C/V (see [00 rules](00%20Current%20combat%20rules%20as%20kit%20constraints.md)).
- [ ] A slow source super became a fast G, losing the hero's "make it count" identity.
- [ ] Frame data from one game (MK11) was cited as if it described another (MK1).

## Sources and what was read
- [Ultimate Frame Data: Mario](https://ultimateframedata.com/mario), [Bowser](https://ultimateframedata.com/bowser), [Sonic](https://ultimateframedata.com/sonic), [Link](https://ultimateframedata.com/link): jab, smash and special startup/total frames and invulnerability notes.
- [Dustloop DBFZ Vegeta](https://www.dustloop.com/w/DBFZ/Vegeta): specials, supers, startup and block values.
- [Dashfight MK11 Scorpion guide](https://dashfight.com/mk11/characters/scorpion-462/guides): special-move frame table (a community guide; values not cross-checked in game).
- Injustice wiki move descriptions via the Fandom API (for example [Black Adam](https://injustice.fandom.com/wiki/Black_Adam)): meter-burn and character-trait structure.
- SuperCombo/srk wiki pages were blocked by a bot check; no data used from them.

## Evidence limits and next exercise
Frame numbers are from community sites and specific game versions. The SMASH bands are proposals and haven't been playtested. **Exercise:** time three live abilities (one X, one C, one G) from input to hit with a 60 fps capture, and place each in a band.

Related: [Track index](INDEX.md) · [00 Rules as constraints](00%20Current%20combat%20rules%20as%20kit%20constraints.md) · [Frame budgets (track A)](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/02%20Frame%20budgets%20and%20fighting-game%20frame%20data.md) · [Startup, active, recovery (track A)](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/03%20Startup%20active%20recovery%20as%20a%20body%20contract.md)
