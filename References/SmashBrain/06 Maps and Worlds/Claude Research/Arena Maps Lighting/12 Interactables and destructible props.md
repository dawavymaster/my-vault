---
title: Interactables and destructible props
tags: [maps, interactables, destruction, injustice, research, track-n]
date: 2026-10-25
---
# Interactables and destructible props

## Purpose
Map objects that heroes can use or smash (cars, crates, statues, walls) make arenas feel like superhero battlefields. They need to follow rules players can learn.

## Mechanism (own words)
**Injustice: Gods Among Us** (NetherRealm) built its DC stages around interactive surroundings:
- Each stage section has objects that characters use **differently by class**. Power characters lift and throw. Gadget characters rig or bounce off. In the classic example, Batman plants a bomb on a car while Superman picks the same car up and swings it.
- Heavy attacks near a corner launch the opponent into a **stage transition**, a scripted move into another section.
- Players can turn interactables and transitions off.
- Atomhawk, the outsourced concept studio, says many of its "breakout" renders were the objects that became these interactables.

**Smash Ultimate** keeps destructibles rare and treats them as hazards.

The Level Design Book's cover chapter lists **permanence** as a cover axis. Breakables give temporary cover, and moving cover must be slow or huge to be usable.

## Application to Smash Universe
SMASH already has destruction: Metropolis walls with collision and a destruction system, 252 destructible pieces in Kahndaq, a destructible Safehouse, and dirty-map resets after matches ([Destruction](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Destruction.md), [Map placement and loading](../../SMASH%20Maps/Map%20placement%20and%20loading.md)).

**Interactable rules (proposal):**
1. **Readable class:** anything usable gets one consistent visual tell, such as a hairline crack decal or a material contrast. Players learn "cracked = breakable". Use the existing Inked Steel UI language for any prompt. Never use the "AI look" outlined pill (owner rule).
2. **Archetype use, Injustice-style, but cheap.**
   - Heavies and bricks (Hulk, Superman tier) can throw a car-sized prop.
   - Gadget heroes trigger it in place (an explosion).
   - Speedsters bounce off it (a wall-run kick).
   - Start with one prop type per map, not a full system.
3. **Payoff and cost.** Using an interactable takes about 0.6 to 1 s and is interruptible. It must never beat a G ultimate. Track L would handle balance.
4. **Debris is VFX, not clutter.** Breaking spawns non-mesh dust and spark particles, which follows the 2026-10-17 non-mesh rule. Any lasting fragments should be few, small and cleared by the dirty-map reset. Physical props stay meshes.
5. **Map stays readable.** Keep at least 60 % of cover permanent (note 06). No destruction should open a new long sightline across a whole pocket.
6. **Server authority.** Breakage state lives on the server, and clients only play the effect. That's a track K concern.
7. **Moderation:** cars, signs and newspapers that get thrown still carry textures, so check them against the no-text rules.

## Failure checklist
- [ ] Breakable objects that look exactly like permanent ones.
- [ ] An interactable that beats an ultimate or one-shots a fighter.
- [ ] Debris meshes piling up and snagging movement.
- [ ] Destruction state differing between clients.
- [ ] Prop textures with forbidden text (links, phone numbers).
- [ ] A system too broad for one map, such as 20 prop types before one works.

## Sources (what was read)
- Wikipedia, [Injustice: Gods Among Us](https://en.wikipedia.org/wiki/Injustice:_Gods_Among_Us): gameplay section on interactables, classes and transitions.
- Atomhawk, [Injustice 2 project page](https://atomhawk.com/project/injustice-2/): fightline concepts, breakouts turned into interactables.
- The Level Design Book, [Cover](https://book.leveldesignbook.com/process/combat/cover): the permanence axis.
- Vault: [Destruction](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Destruction.md), [Map placement and loading](../../SMASH%20Maps/Map%20placement%20and%20loading.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).

## Evidence limits
- The Injustice details come from Wikipedia and an outsource studio page, not a NetherRealm design talk.
- The fandom wiki pages listing each stage's interactables were blocked and not read.

## Next exercise
Design one Metropolis interactable (a parked car) as a one-page spec covering archetype behaviours, timings and the reset rule. Review it against this checklist before any build.

Related: [06 Cover in a melee-first brawler](06%20Cover%20in%20a%20melee-first%20brawler.md) · [11 Stage hazards that stay fair](11%20Stage%20hazards%20that%20stay%20fair.md) · [24 Injustice-style 3D arenas](24%20Injustice-style%203D%20arenas%20transitions%20and%20interactables.md) · [INDEX](INDEX.md)
