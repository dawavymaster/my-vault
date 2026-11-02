---
title: Venom combat identity packet
tags: [research, hero-identity, combat, venom, marvel, mvc]
date: 2026-10-25
status: researched-proposal
implementation: false
---

# Venom combat identity packet

**Purpose:** Venom is a predator made of living matter: big, heavy, hungry and grabby. He should feel like **Spider-Man's moves twisted into violence**. Archetype: Grappler / Rushdown.

## Identity anchor
Venom's Marvel vs. Capcom 2 move list is **Venom Fang**, **Venom Rush**, **Web Throw**, **Venom Web** and the hyper **Venomous Raging Demon**, plus an air dash ([MvC wiki, MvC2 move list](https://marvelvscapcom.fandom.com/wiki/Marvel_vs._Capcom_2:_New_Age_of_Heroes_move_list)). His MvC1-era profile also lists him ([MvC wiki, Venom](https://marvelvscapcom.fandom.com/wiki/Venom)). The common thread: tendrils that grab, a body that becomes weapons, web-swinging like Spider-Man but heavier, and a giant fanged mouth.

## Stance and body language
Hunched and wide, like an animal ready to pounce: knees bent (via root crouch), arms out, claws open, head low. Tongue and teeth are signature props. He moves in big lunging bounds. Compared to Spider-Man's light acrobatics, Venom lands heavily.

## Current SMASH kit (pre-scale)
X Tendril Harpoon (tendril yanks a target within 27 studs, double claw rake, 11 s) · C Symbiote Spikes (curl up, burst of spikes within 8 studs, 13 s) · V Feast (grab and bite, heal 12, whiff refunds half, 16 s) · G We Are Venom (tendril storm lashes everything within 12 studs four times, slams into the ground, 28 s) · RMB Web Swing (26 studs).

**Rule audit:** V grab hold must be ≤0.35 s.

## Key-by-key feel (proposal)
| Key | How it should feel |
|---|---|
| M1 | Claw family: R rake, L rake, two-claw cross rake, two-hand lunge-slam (hit 4 drops his root 0.4). |
| X | A black tendril whips out from his chest (not his hand: that separates it from Spider-Man's webs), barbs bite, he yanks and rakes. |
| C | Curls into a ball (0.3 s), then spikes explode outward in every direction. |
| V | **Signature:** lunge, grab with both hands, the jaw opens wide (head prop with an animated mouth), bite. Whiff refund is nice; keep it. |
| G | The symbiote erupts into a storm of tendrils. Knockdown allowed. |
| RMB | Web swing with thicker, black, ropy lines. |

## Pose ledger ideas (R6)
1. **Predator idle:** Root −0.4 / Torso lean fwd 25° / Head low, chin up to look at the target / both arms 50° side-fwd, claws open / wide stance / Support both / slow torso breathing.
2. **Tendril yank:** Torso lean back 15° / both arms 60° back (pulling) / Root −0.3 / Support both / Hold 3f.
3. **Curl:** Root −0.7 / Torso lean fwd 60° / arms 20° crossed / legs +40° / Hold 0.3 s.
4. **Spike burst:** Torso lean back 10° / both arms 120° spread / Head back 20° / Hold 2f.
5. **Feast bite:** both arms 90° fwd (holding) / Head fwd, jaw open / Torso lean fwd 20° / Hold ≤0.35 s.

## VFX palette
Black symbiote matter #1A1A24 with a cool sheen #9D97C7; white teeth and eyes #FFFFFF; saliva/slime particles (dark translucent). Spikes and tendrils are particles and beams (non-mesh), not solid meshes, except his costume props.

## Counterplay
- X: T tendril wind-up 0.2 s from the chest · A strafe or block (blocking stops the yank, as with Scorpion's spear).
- C: T curl 0.3 s · A back out of 8 studs.
- V: T lunge · A block or step back · W half cooldown refunded (so he will try again).
- G: T symbiote erupts · A leave 12 studs.

## Cutscene beats (G)
1. Trigger: tendrils catch the victim. 2. Commit: Venom's mouth opens toward the camera, tongue out. 3. Displacement: a city rooftop at night, rain. 4. Escalation: tendril lashes from many directions, web slam, claw rake. 5. Signature image: the giant fanged face filling the frame over the victim. 6. Resolution: lifts and slams the victim through the roof. 7. Handback: knockdown in the arena.

## Failure checklist
- [ ] His tendrils come from his hands like Spider-Man's webs.
- [ ] He moves as lightly as Spider-Man.
- [ ] The bite holds longer than 0.35 s.
- [ ] Symbiote effects are mesh.

## Sources and what was read
- [MvC wiki, Venom](https://marvelvscapcom.fandom.com/wiki/Venom) and [MvC2 move list](https://marvelvscapcom.fandom.com/wiki/Marvel_vs._Capcom_2:_New_Age_of_Heroes_move_list): move names (community wiki; the Venom page's gameplay section was empty).
- Vault: [hero note](../../SMASH%20Roster/Venom.md), [Spider-Man profile](../../Motion%20Atlas/Character%20Combat%20Profiles/Spider-Man%20-%20elastic%20routes%20and%20readable%20acrobatics.md), [earlier dossier](../../Quality%20Expansion/Characters/Venom.md).

## Evidence limits and next exercise
No footage watched; Venom has thin fighting-game data here. **Exercise:** compare Venom's and Spider-Man's landings; Venom's root should drop at least 0.3 studs lower with a longer settle.

Related: [Track index](INDEX.md) · [Hero note](../../SMASH%20Roster/Venom.md) · [Earlier dossier](../../Quality%20Expansion/Characters/Venom.md) · [90 Roster matrix](90%20Roster%20differentiation%20matrix.md) · [04 M1 families](04%20M1%20string%20families.md)
