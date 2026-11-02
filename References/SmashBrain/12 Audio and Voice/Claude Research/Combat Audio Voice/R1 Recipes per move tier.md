---
title: Recipes per move tier
tags: [research, audio, recipes, combat, deliverable]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Recipes per move tier

**Purpose:** ready-to-use sound recipes for every SMASH move type, matched to the move templates used in hero notes ("lane projectile", "sustained lane beam", "advance and strike", "catch and draw closer", "mark a zone after a warning", "call strikes on a beat", "counter window", "focus buff", "bring the attack down"). Each recipe lists layers, timing, tier, level and lifecycle.

Conventions: times relative to the move's input (0) or its active/contact frame (A); levels relative to T0 M1 impact = 0 dB; tiers per [03](03%20Weight%20tiers%20matched%20to%20hitstop.md). "Confirmed" means played only on the server's hit result. "Sweetener" = hero signature layer ([10](10%20Shared%20core%20plus%20hero%20sweeteners.md)).

## M1 light (hits 1-3) - T0
- Whoosh: 120-250 ms, peak 20-40 ms before A; 4-6 variants; speed 0.92-1.08; -3 dB. Predicted.
- Impact (confirmed): transient+body composite, body 40-80 ms, tail under 150 ms; 4-6 variants; speed 0.95-1.05; 0 dB; target material swap ([09](09%20Target%20material%20response%20families.md)).
- Effort: 1 in 3 swings, -6 dB. No pain vocal.
- Escalation: speed offset x0.98/1.00/1.03 by hit index ([07](07%20M1%20string%20escalation%20without%20fatigue.md)).
- Choke: next impact from the same attacker chokes the previous tail (40 ms).

## M1 finisher (hit 4) - T2
- Whoosh: 300-500 ms, darker, peak at A.
- Impact (confirmed): T2 composite (body 100-200 ms) + hero sweetener at -6 to -10 dB; +2 to +3 dB; tail 0.5-0.9 s ends inside the 1.1 s post-combo pause.
- Effort: heavy effort; victim light-pain vocal (rate-limited).
- No knockdown body-fall layer (G only).

## Block / parry
- Block (confirmed): dull guard thud, one tier lighter, no pain vocal; material = guard surface (shield rings metal).
- Parry (confirmed): bright, pitched ring (100-250 ms) + short reversal swoosh; attacker hears a low "denied" drop. Clearest sound in the alphabet ([04](04%20Outcome%20vocabulary%20hit%20whiff%20block%20parry.md)).

## Lane projectile (e.g. Batarangs, Rocket Missile, Rasen Shuriken) - T1/T2
- Launch (predicted, 3D at hand): 100-200 ms hero cue (batarang flick, missile ignition).
- Travel: flights under 0.4 s use one fly-by one-shot; longer flights use a loop on the projectile with a tight curve (silent past ~60 studs).
- Impact (confirmed): T1 per projectile; multi-projectile volleys alternate variants and drop -2 dB after the first.
- Miss: quiet dissipation.

## Sustained lane beam with ticks (e.g. Freeze Breath, Laser Vision) - T1 ticks
- Start: 150-250 ms rising whine/inhale (telegraph family "rising", [21](21%20Threat%20telegraph%20cues.md)).
- Loop: beam hum on source and impact-point emitters ([16](16%20Projectiles%20beams%20and%20travel%20loops.md)); fades 80 ms on end.
- Tick hits (confirmed): short T0-weight sizzle/crack per tick, not a full impact; last tick slightly heavier.
- Recovery: a falling "power-down" tail that tells the opponent the opening exists.

## Advance and strike (e.g. Kryptonian Rush, Rasengan) - T1/T2
- Dash start: sharp air burst + hero layer (Rasengan spin whirr builds during the advance).
- Strikes (confirmed): T1 for intermediate hits, T2 for the last.
- Miss: whoosh only, then a scuff on the recovery (the miss should sound like an opening).

## Catch and draw closer (e.g. Batclaw Strike, Web Slam) - T1 then T2
- Reach (predicted): line shot (grapple fire, web thwip) + tension.
- Catch (confirmed): tight snap + cloth/armour grab; pull: stretched-cable or web strain 200-400 ms; strike: T2. Guarded catch: block thud, no pull.
- Stop rules: pull loop stops on break, death, respawn ([17](17%20Grab%20and%20throw%20audio.md)).

## Mark a zone after a visible warning (e.g. Explosive Gel, Meteor Shower) - telegraph + T1/T2
- Mark placed: distinct placement cue (gel squelch, construct targeting chime) at the zone, 3D, ground telegraph family.
- Warning loop: rising rumble or ticking at the zone for the warning duration; ticks accelerate near detonation.
- Detonation (confirmed hits per target): T2 for single-blast, T1 per hit for multi-hit showers with alternating variants.
- The warning must be audible to anyone inside the zone even if music is loud (Threat bus).

## Call strikes on a fixed beat (e.g. Shadow Clones, Construct Convoy) - T1 per beat
- Summon: one summon cue (clone pop, construct materialise).
- Each strike: a short "incoming" cue 200-300 ms before impact, then T1 impact; keep the beat audible (same interval), which itself is the readability.
- G versions add a final T3 impact on the last beat.

## Counter window (e.g. Substitution) - parry family
- Stance start: short, quiet "ready" shimmer so the opponent can hear the trap.
- Success: parry ring + hero swap cue (log poof for Substitution) + T1 answer hit.
- Window expired: soft falling cue (opening).

## Focus buff (e.g. Arachnid Mode, Bloodlust) - state
- Start: hero roar/inhale (Bloodlust: low growl; Arachnid: high web-tension whine), 0.5-1 s.
- During: modify own sounds (sweetener on M1, +3% speed) rather than a loud loop ([22](22%20Status%20and%20buff%20loops.md)).
- End: exhale or power-down; stops on death and respawn.

## Cone shout (e.g. Lion's Roar)
- Roar with a forward-weighted emitter; shove impacts T1 per target; no knockdown or stun sound unless the move is approved to do so (check against the owner's G-only control rule).

## G ultimate ("bring the attack down", aerial takedown, cinematic) - T3
- Arc: activation sting (Threat bus) -> cutscene entry -> build -> 150-400 ms pre-impact gap -> T3 climax with both characters' vocals -> aftermath -> handback ([19](19%20G%20ultimate%20audio%20arc.md)).
- Knockdown body-fall and dazed ring allowed (G only).
- Hero G voice line once; subtitles plain white while it plays.

## Failure checklist
- [ ] Any recipe step that plays an outcome sound before server confirmation.
- [ ] Loops without stop conditions.
- [ ] Non-G recipe using knockdown or stun layers.
- [ ] Multi-hit moves using full T2 on every hit.

## Sources
Built from notes 02-22 of this track and the move templates in hero notes (e.g. [Batman](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Batman.md), [Superman](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Superman.md), [Green Lantern](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Green%20Lantern.md), [Naruto](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Naruto.md), [Spider-Man](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Spider-Man.md), [Battle Beast](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Battle%20Beast.md)), each read for move names and descriptions.

## Evidence limits
Recipes are proposals; none has been built or listened to.

## Next exercise
Pick one recipe (lane beam), build it for Superman's Laser Vision in an offline place, and review it with the [C1 checklist](C1%20Combat%20mix%20checklist.md).

Related: [Index](INDEX.md) · [R2 Hero sound identity template](R2%20Hero%20sound%20identity%20template.md) · [R3 Worked examples](R3%20Hero%20identity%20worked%20examples.md) · [P1 Prompt pack](P1%20Claude%20audio%20prompt%20pack.md)
