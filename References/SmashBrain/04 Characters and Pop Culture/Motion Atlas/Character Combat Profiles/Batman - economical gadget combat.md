---
title: "Batman — economical gadget combat"
tags: [character-combat, batman, r6, choreography, research]
date: 2026-10-17
status: primary-text-and-sampled-visual-research
implementation: false
---

# Batman — economical gadget combat

Related: [Profiles](INDEX.md) · [Hero record](../../SMASH%20Roster/Batman.md) · [Earlier dossier](../../Quality%20Expansion/Characters/Batman.md) · [Compact R6 punches](../../../02%20R6%20Animation/Development%20Encyclopedia/Combat%20Animation%20Studies/Animation%20Direction/02%20Give%20compact%20R6%20punch%20combinations%20a%20clear%20vocabulary.md) · [Captain America's equipment contrast](Captain%20America%20-%20shield%20ownership%20and%20grounded%20initiative.md)

## Identity, versions and evidence

This profile selects Bruce Wayne. DC's readable official profile establishes extensive physical and detective training, technology, tactical preparation and no metahuman powers. Its broad martial-arts claim does not identify the exact discipline used in any sampled strike. Do not turn that claim into a list of supposedly authenticated boxing, judo or other techniques. The vocabulary below describes visible action and original animation intent. [DC character profile](https://www.dc.com/characters/batman).

The warehouse footage is the **Batman v Superman film version**, published by DC. It is not proof of Arkham gameplay mechanics, a universal Batman moral code, or SMASH damage rules. The existing vault also retains the owner's Injustice reference and Arkham trailer, but this pass did not newly watch those. The current hero note records a forty-second v257 cinematic and remaining landing pops/crowded combat after a previous repair. Those historical diagnostics are leads for a future live audit, not measurements newly reproduced here.

## What the sampled image actually shows

The existing [contact sheet](../../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/Evidence/35jogvD4tcQ-fight-detail-sheet.jpg) contains twelve samples from 126.0–129.3 seconds. A brown-jacketed opponent and Batman overlap in close framing around 126.3–127.5; an elevated wider view at 127.8–128.4 reveals several surrounding opponents and a compact central Batman silhouette. The cape occupies substantial dark screen area. This establishes a close-action spatial problem and changing coverage. It does not reveal every contact, certify a particular martial art, or establish uninterrupted foot planting. [Official DC clip](https://www.youtube.com/watch?v=35jogvD4tcQ).

The remainder is an original production proposal. Its central question is how Batman can look technically decisive without solving every action through a longer combo, a violent camera move, or a larger cloud.

## Stance, guard and the punch vocabulary

Give Batman a quiet preparatory pose with the head already attending to the threat. Separate the arm silhouettes from the cape enough to read which arm will act. A compact guard should leave room for a gadget draw, an intercepting arm path and a short strike; it should not become an eternally crossed-arm pose. On rigid R6, the shoulder joint and torso relationship must communicate the arm's purpose because there is no functioning elbow or wrist to supply fine articulation. Orient the whole arm block and its attached hand/prop deliberately.

Use three clearly different strike jobs in an offline exercise: a short direct entry, a torso-led lateral action, and a descending finishing accent. Their distinction comes from support, shoulder direction and recovery destination, not a new effect color. The opposite arm should maintain a meaningful silhouette while the striking arm travels. If the model's shoulder geometry prevents a close guard, adjust the staging or body orientation rather than passing the block through the chest and covering it with bloom.

The recovery should solve the next decision. After a direct strike, return to a guarded angle or a deliberate gadget-ready posture. After a committed lateral action, a planned step can absorb the changed facing. Do not snap both shoulders to symmetrical idle on the contact frame. That reset discards the accumulated body motion and is a common source of apparent twitch even when every isolated key is technically legal.

## Kicks, locomotion and gadget rhythm

Batman needs a kick that reads as a whole-body commitment. A proposed grounded side-directed kick begins with support transferred to one foot, torso preparation and the other rigid leg drawn toward the torso. The support footprint remains the reference for the turn; the torso counters the extending leg. Return the leg to a named landing footprint before the next action. Use the [owner's crouch and kick standard](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md), including intentional torso/upper-leg overlap for crouches. Never simulate a low stance through sideways splits or invent knee and ankle controls.

For an aerial kick, create separate launch, airborne and landing phases. A cape cannot substitute for a believable launch. Identify the last grounded support, the root's flight path and the first landing contact. A downward pose held while the root moves horizontally will read as skating through space. Review the body without the cape and then restore the cape to check whether the same action remains legible. This is a diagnostic exercise; approved locomotion stays unchanged.

Gadgets require a different rhythm from fists: select, present, release or place, then recover. A Batarang needs a visible departure and a plausible empty-hand state. Gel requires a purposeful placement/delivery cue and a warning that agrees with the actual authorized mechanic. A grapnel needs a muzzle origin, a supported anchor and a cable path. The visual priority should alternate between the actor and the object rather than making both equally bright throughout.

## Proposed moveset identity matrix

This matrix describes presentation exercises, not a replacement kit or new bindings.

| Existing role | Proposed identity cue | Required recovery and authority boundary |
|---|---|---|
| M1 close pressure | Three distinguishable compact body-led paths | Planned stance transitions; no target anchoring or automatic flinch lock |
| X Batarangs | Clear draw, release and projectile separation | Empty hand remains believable; no hidden stun |
| C Explosive Gel | Deliberate setup followed by an interpretable cue | Do not imply a guaranteed trap or forced immobilization |
| V Batclaw presentation | Tool-to-anchor geometry and Batman's own approach | Historical victim-yank descriptions conflict with current rules; no forced victim relocation outside G |
| G Aerial Takedown | A stronger vertical commitment and paired contact staging | Target control only within an explicitly authorized G execution and cancellation contract |

Batman differs from Captain America because the proposed decision sequence changes tools and ranges; he does not organize every encounter around one shield. He differs from Wolverine because his pauses can signal selection rather than replenishing aggression. These are deliberate SMASH design contrasts, not quantified statements about every comic portrayal.

## Effects, failure criteria and Claude prompt

All Batman effects in this proposal follow the latest non-mesh rule: smoke particles, cable-like Beams, short Trails and directional impact sprites distributed in world space. Batarangs, gadgets, the cape and vehicles are solid equipment, so their physical forms can remain meshes. Smoke must not hide a missing grip change. Avoid continuous luminous outlines that turn a dark equipment-driven fighter into an energy caster.

Reject a candidate if the cape hides the only readable attack hand, a projectile appears with no ownership transition, a grounded kick lifts only one hip joint, a landing teleports the feet, or the recovery aims away from the next action without an intentional turn. Check the source Blender motion, exported candidate and runtime separately when implementation is authorized. Current research has tested none of those stages. A numerical pop count cannot establish natural motion.

**Claude production prompt:** Read this profile, the current Batman hero record, the mandatory reference workflow and the owner's R6 kick standard. Inspect the linked warehouse samples, then obtain normal-speed playback of the actual phrase you intend to adapt. State which Batman version is being referenced and which details are your design. Make an offline compact-combat study with one punch entry, one whole-body kick and one gadget transition. Provide a support ledger, a prop-ownership ledger, the recovery pose for each action and a clean effects-off view. Do not invent R6 elbows, knees, wrists or ankles. Keep approved locomotion and UI. Reserve all forced target movement and other control denial for G. Use spatial non-mesh effects and solid props appropriately. Repair visible contact, silhouette and transition failures before presenting the candidate, and report unavailable checks honestly.

Evidence scope: official text read; twelve existing film samples re-inspected; no continuous viewing, audio analysis, newly measured live defects or implementation. [Evidence record](Records/evidence.json).
