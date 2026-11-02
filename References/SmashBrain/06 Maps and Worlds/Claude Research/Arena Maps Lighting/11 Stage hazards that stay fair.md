---
title: Stage hazards that stay fair
tags: [maps, hazards, fairness, telegraph, research, track-n]
date: 2026-10-25
---
# Stage hazards that stay fair

## Purpose
Add environmental danger that makes a map memorable (monorail trains, falling debris, fire, traffic) without deciding fights at random or hiding the heroes' own telegraphs.

## Mechanism (own words)
SmashWiki sorts hazards into types:

| Type | What it is | Smash example |
|---|---|---|
| Static | Spikes, lava, a minecart on a fixed path | — |
| Blast | Appears, then explodes or fires over time; some seek targets | — |
| Launcher | Moves a fighter, sometimes towards a blast line | — |
| Rogue platform | A platform that leaves the stage carrying anyone on it | Arwings |
| Trapdoor | A floor section that drops away | — |

How a hazard is judged:
- **Predictability and influence** decide its fate. Stages with intrusive or overwhelming hazards get banned because they take the outcome away from the players.
- **Hidden information counts too.** One Battlefield-form stage is usually banned because its tall grass hides traps players set.
- **Ultimate added a hazard toggle** for any player count, and pauses hazards during Final Smashes, though their hitboxes stay live during non-cutscene Final Smashes.

The Level Design Book's "friction" discussion (Chill Out) adds that small, unclear obstacles, such as debris you trip on, frustrate inexperienced players. They can still give a map character.

## Application to Smash Universe
**Fair hazard rules (proposal):**
1. **Telegraph first.** At least 1.5 s of warning with a matching sound and light cue. A train has a horn and headlights; debris shows falling dust before the hit. The telegraph must not use the same colour language as hero abilities, so players don't confuse the two (see [VFX readability hierarchy](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/36%20VFX%20readability%20hierarchy.md)).
2. **Fixed schedule or fixed place.** The hazard follows a visible path or timer, like Brawlhalla's moving platform that rests 20 to 22 s per position. Never target players.
3. **Damage, not deletion.** Cap hazard damage at about one M1 combo's worth and give no KO immunity bypass. Hazards shouldn't finish fights alone.
4. **Pause during G ultimates.** Pause or disable hazards while an ultimate cutscene plays, so the victim isn't hit twice and the cinematic isn't interrupted.
5. **Toggle:** ranked or duel modes should be able to switch hazards off (see [22](22%20Competitive%20variants%20and%20hazard%20toggles.md)).
6. **Never hide telegraphs.** No hazard should create visual clutter (steam, sparks) over areas where heroes fight. Smash's grass case shows that concealment, not damage, is often what makes a hazard unfair.

**Candidate hazards for current maps:**

| Map | Hazard | Telegraph | Notes |
|---|---|---|---|
| Metropolis | Monorail passing at street-level stations | horn + headlight sweep | the train runs at Y 48, so a hazard only makes sense at stations |
| Gotham | Falling neon sign or loose gargoyle chunk | flicker + dust | one-off per round |
| Kahndaq | Sand gust that slows and blocks vision | dune swirl 2 s ahead | keep the vision block mild |
| Watchtower | Airlock vent push (launcher) | red strobe + hiss | must never throw fighters off the deck |

## Failure checklist
- [ ] A hazard with under 1 s of warning.
- [ ] A hazard that tracks players.
- [ ] A hazard able to finish a fighter from full health.
- [ ] A hazard active during ultimate cutscenes.
- [ ] Hazard VFX coloured like a hero ability.
- [ ] Clutter or particles that hide traps or wind-ups.

## Sources (what was read)
- SmashWiki, [Stage hazard](https://www.ssbwiki.com/Stage_hazard): read the intro, hazard types, and the toggle and Final Smash notes.
- SmashWiki, [Battlefield form](https://www.ssbwiki.com/Battlefield_form): bans for grass hiding traps, camera angle and lower ceiling.
- The Level Design Book, [Chill Out (Halo 1)](https://book.leveldesignbook.com/studies/mp/chill-out): the friction section.
- Brawlhalla Wiki, [Mammoth Fortress](https://brawlhalla.wiki.gg/wiki/Mammoth_Fortress): the timed moving platform.

## Evidence limits
- The candidate hazards are ideas only. None exist in SMASH and none are authorised.
- The damage caps need tuning against real health values.

## Next exercise
Prototype one hazard (the Metropolis station train) in a scratch place. Measure how many players notice the telegraph in a 5-person playtest.

Related: [12 Interactables and destructible props](12%20Interactables%20and%20destructible%20props.md) · [22 Competitive variants and hazard toggles](22%20Competitive%20variants%20and%20hazard%20toggles.md) · [21 Stage legality as a map rubric](21%20Stage%20legality%20as%20a%20map%20rubric.md) · [INDEX](INDEX.md)
