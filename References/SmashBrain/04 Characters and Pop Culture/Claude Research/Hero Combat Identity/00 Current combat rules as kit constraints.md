---
title: Current combat rules as hero-kit constraints
tags: [research, combat, kit-design, rules, hero-identity]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Current combat rules as hero-kit constraints

**Purpose:** every packet in this track proposes how a hero should feel on M1, X, C, V, G and the special key. This note fixes the rules those proposals must respect, so 42 packets don't each re-derive them (and so none of them quietly reintroduces a stun the owner removed).

## The rules, restated as design limits

Pulled from [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md); newer dated lines win.

| Rule (date) | What it means for a kit |
|---|---|
| Only G may knock down or stun (2026-10-12) | X, C, V and the special key never put a target on the floor and never apply a "stunned" state. They can damage, push, launch (knockback), slow, pull and briefly hold. |
| X/C/V pull and grab freezes capped at 0.35 s (2026-10-17) | A grab, bind, cage or pull may stop the target's control for at most 0.35 s. Drag/carry can continue, but the victim regains inputs fast. Spider-Man's X (about 0.6 s carry) is a named exception, not a precedent. |
| Launch is knockback, not knockdown (2026-10-24, Spider-Man X decision) | An X/C/V can send someone into the air, provided they land and recover without a lying-down state. |
| M1 hitstun 0.3 s, parry stun 0.35 s, finisher on the 4th hit, no endless lock when attackers alternate (2026-10-17) | The M1 string is four hits, the fourth is the finisher. Identity lives in the presentation of those four contacts, not their stun values. |
| Post-combo pause 1.1 s (2026-10-25, replaces 0.6 s and 1.6 s) | After a full string, the attacker waits 1.1 s. A hero's "rhythm" must survive that gap: the finisher pose should read as a full stop. |
| Cooldowns ×1.38 in game (2026-10-17) | Hero-note cooldowns are pre-scale. A 28 s G is about 38.6 s live. Packets quote pre-scale numbers and say so. |
| Non-mesh VFX for everything except Green Lantern's constructs (2026-10-17) | Energy, fire, ice, smoke, lightning, rings and shockwaves are ParticleEmitters, Beams, Trails and flipbooks. Physical props (shield, saber hilt, mallet, car, net) stay meshes. |
| Every hero uses the same blocky R6 body (2026-10-24) | Weight and personality must come from timing, pose amplitude and silhouette props, not from proportions. |
| BZ1 Movement Pack 322 is the default walk/run; stylised heroes are rebased on it; fliers untouched (2026-10-21) | Packets may propose a stylised layer on locomotion (Bowser's sway, Sonic's lean), always as a rebase of 322, never a replacement. |
| Speedsters (Flash, A-Train, Sonic, Shadow, Reverse-Flash) have the body trail ([Heroes index](../../SMASH%20Roster/INDEX.md)) | Speed identity already has a shared carrier; packets must differentiate within it. |
| Roblox moderation: no text, links or handles in textures ([Rules](../../../99%20Vault%20Administration/Rules/INDEX.md)) | No written words in VFX flipbooks or cutscene signs (no "BOOYAH" decal for Cyborg, no "HA HA" sprite for Joker). Sound and voice carry the words. |

## The conversion table every packet uses

When a source move or an existing catalog move breaks a rule, packets convert it like this:

| Source effect | Allowed on X/C/V/special | Allowed only on G |
|---|---|---|
| Freeze, petrify, time stop, genjutsu paralysis | A slow (state the %), or a hold of 0.35 s or less | Full freeze or stun of any length the owner approves |
| Knockdown, trip, sweep, impale-and-pin, "slam into the ground" | Knockback or a launch that lands on the feet | Knockdown and get-up |
| Bind, root, cage, net, choke-lift | Hold of 0.35 s or less, then the target keeps moving (can be dragged) | Longer binds |
| Command grab with a long animation | Short grab (0.35 s hold) that ends in a throw/push; long beatdown only as G | Full paired cinematic |
| "Blind", "daze", "confuse" | Visual-only effect (screen vignette on the victim's client) with no control loss | Control effects |

## What this means for identity

Fighting-game identity often lives in control (MK's spear stun, Sub-Zero's freeze, Raven's demon stance binds). Under SMASH rules most of that control moves to G, so X/C/V identity has to come from:
1. **Shape of threat:** lane, cone, circle, homing, delayed trap, counter window, reposition.
2. **Distance and direction of displacement:** pull toward, push away, launch up, swap places.
3. **Timing signature:** instant, charged, delayed detonation, sustained beam.
4. **Presentation:** pose, prop, colour and sound.

[02 Control-denial audit](02%20Control-denial%20audit%20of%20catalog%20moves.md) lists every catalog move in this track that conflicts with these limits.

## Failure checklist
- [ ] A packet proposal gives X, C, V or the special key a stun, freeze or knockdown.
- [ ] A grab/bind holds control longer than 0.35 s without naming the owner exception.
- [ ] A cooldown is quoted as live when it is a pre-scale catalog value.
- [ ] Identity depends on a mesh effect for a non-Green-Lantern hero.
- [ ] A proposal changes approved locomotion instead of layering on Movement Pack 322.
- [ ] Words appear inside a texture or flipbook.

## Sources and what was read
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md), lines dated 2026-10-12 to 2026-10-25 (combat, VFX, body, locomotion); [Rules index](../../../99%20Vault%20Administration/Rules/INDEX.md); [Heroes index](../../SMASH%20Roster/INDEX.md); [Animations 323](../../../02%20R6%20Animation/SMASH%20Production/Animations%20323.md) (how weapon M1s are time-warped onto existing contact seconds).
- No external source; this is a restatement of project rules.

## Evidence limits and next exercise
This note reads the vault, not live scripts. Catalog numbers in hero notes may lag the live game. **Exercise:** pick three packets, check their X/C/V proposals against the table above, and count violations (target: zero).

Related: [Track index](INDEX.md) · [02 Control-denial audit](02%20Control-denial%20audit%20of%20catalog%20moves.md) · [01 Translating fighting-game moves](01%20Translating%20fighting-game%20moves%20into%20SMASH%20keys.md) · [Knockback and knockdown (track A)](../../../02%20R6%20Animation/Claude%20Research/R6%20Combat%20Animation/20%20Knockback%20knockdown%20and%20get-up.md)
