---
title: "Black Panther — poised pounces and kinetic punctuation"
tags: [character-combat, black-panther, r6, pounce, research]
date: 2026-10-17
status: primary-text-and-sampled-visual-research
implementation: false
---

# Black Panther — poised pounces and kinetic punctuation

Related: [Profiles](INDEX.md) · [Hero record](../../SMASH%20Roster/Black%20Panther.md) · [Earlier dossier](../../Quality%20Expansion/Characters/Black%20Panther.md) · [Rigid-leg kicks](../../../02%20R6%20Animation/Development%20Encyclopedia/Combat%20Animation%20Studies/Animation%20Direction/03%20Critique%20rigid-leg%20kicks%20through%20support%20and%20return.md) · [Wolverine's contrasting claw identity](Wolverine%20-%20compact%20claw%20pressure%20and%20deliberate%20recovery.md)

## T'Challa and the selected game continuity

This profile selects T'Challa. Marvel's indexed reading guide identifies him as Wakanda's king, an Avenger and a warrior; its full page was inaccessible here. Those limited publisher excerpts support identity, not a claim about every Black Panther's abilities. Shuri and other holders of the mantle must not be silently merged into this performance. [Publisher reading route](https://www.marvel.com/comics/discover/460/black-panther).

Crystal Dynamics' readable War for Wakanda recap explicitly calls its story an original Marvel's Avengers continuity. Studio representative Hunter Wolfe describes a martial-arts-inspired playstyle, pouncing, kinetic-energy release and dagger-based attacks. The description does not name a specific real-world martial art. This profile therefore uses preparation, rake, turn, leap and recovery as observable/action-design vocabulary rather than claiming a verified capoeira or other style lineage. The same page identifies collaboration with comics writer Evan Narcisse, which establishes a creator connection without proving that the game reproduces a particular panel. [Studio-authored recap](https://blog.playstation.com/?p=352148).

## Sampled scene evidence

The originally selected War Table video could not be downloaded because the service requested sign-in verification. That failure remains recorded; it was not treated as viewed. A separate accessible PlayStation cinematic trailer was acquired instead. In its [targeted samples](Media/Frames/ubN1J444rnE/targeted.jpg), 67 seconds shows crossed arms and a violet body accent; 68 shows a low asymmetric shape; 69–71 show substantially airborne or inverted body arrangements near a mechanical opponent; 72 returns to a low close foreground pose. At 85 seconds in the [overview](Media/Frames/ubN1J444rnE/overview.jpg), the mask and forward-leaning upper body dominate a calm close shot. These edited samples support contrasting low/action and composed/presentation silhouettes. They do not establish a seamless trajectory, exact strike count or fluid footwork. [Official cinematic trailer](https://www.youtube.com/watch?v=ubN1J444rnE).

## Original stance and guarded intent

The proposed identity is poised compression followed by a chosen line of attack. Keep T'Challa upright enough during decision-making that low poses retain significance. A permanent crouch would erase the contrast and make every ordinary walk look like a hunt. Let the head and chest establish attention, then lower the root only when preparing a specific action. A stable held pose is more authoritative than an idle vibrating continuously to advertise power.

Hands should have an active purpose. One arm may protect the approach line while the other prepares a rake, but neither should float as a claw display with no relationship to the target. R6 cannot articulate fingers, wrists or elbows, so model attachment and whole-arm orientation carry the intent. Distinguish the smaller hand-adjacent claw silhouette from Wolverine's longer visible blades. Reusing the same arm animation with a purple trail would make their identities collapse.

For short punches or palm-like contacts, define a clear body-led forward action and a recovery that can become a rake or turn. Do not treat every close strike as an enormous pounce. An intimate short-range action gives the larger gap-closing motion a different purpose. The target's size should influence the intended contact height, but the animation must not silently relocate the target to make contact convenient.

## Pounces, kicks and locomotion

A pounce needs a compression pose, directional commitment, airborne interval and planned reception. On rigid R6, lowering the root and pitching a leg toward the torso can imply compression; outward hip roll and wide splits cannot. Follow the [owner crouch standard](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md). There is no literal knee flexion, ankle spring or toe roll to key. The body must communicate loading with the joints it actually possesses.

For a proposed kick, show the weight transfer before the leg rises. A compact turning kick can preserve the hunter-like line through the head and torso while the arms counterbalance. The support position is an explicit witness. The turn should not drag that support across the ground just because root yaw changes. After contact, re-chamber the rigid leg and place it on a chosen footprint. If a flip is used, plan its exit rather than letting its last airborne key dissolve into a stationary crouch.

Directional agility should emerge from routes with destinations. In a three-angle offline study, mark three launch locations and three arrival orientations. The body should face a new threat because the movement made that turn possible, not because a final frame changes the entire root orientation. Keep those studies separate from live movement. The approved locomotion is preserved and ordinary target control is prohibited.

Recovery should often restore a compact guarded shape before a second commitment. This creates contrast with Wolverine's sustained forward pressure. A brief still interval can signal calculation, while a larger pounce marks a decision. No real-time duration is claimed from the sampled trailer: test proposed intervals at the actual camera distance and input context.

## Proposed moveset identity matrix

| Existing role | Original presentation focus | Boundary |
|---|---|---|
| M1 close attack | Short body-led strike into distinct claw paths | Do not force enemy facing or contact alignment |
| X Pounce | Compressed preparation, a visible route, a planned landing | Actor movement only outside G |
| C Claw Flurry | A small number of clearly different rakes with connected stance changes | Historical final throw conflicts with current G-only control denial |
| V Vibranium Dash | One readable actor route followed by a short mark/release cue | Cosmetic markers do not authorize hidden immobilization |
| RMB Kinetic Release motif | Stored-state cue followed by a directional, brief release | No added knockback, slow or immunity inferred from an energy burst |
| G Panther's Hunt | Deliberately staged multi-angle commitment | Paired target motion requires the approved G and a clean exit |

The matrix is a visual-design exercise. It changes no ability names, balance, unlocks or live scripts. A historical note's mention of an effect or buff is not evidence that the current implementation contains the same behavior. Inspect Studio only in an authorized implementation task.

## Kinetic effects and Claude prompt

For this character, all glow, stored energy, trails, dust and bursts must use spatial non-mesh effects under the newest owner direction. The suit and claws remain physical costume/weapon forms. Keep a visible difference between a small stored-state accent and the actual release. A constant saturated violet coating removes that distinction and hides body shape. Particle origins should follow the suit or contact region, and any expanding layer must not exaggerate the true gameplay reach.

Reject a pounce that has no launch contact, a landing that splays both rigid legs sideways, a claw action that shares Wolverine's identical silhouette, or a supposed kinetic read that can only be understood with maximum bloom. Check two target heights, a clear background and a dark environment. Review the actor without effects and the effects without the actor so each system's contribution is understandable.

**Claude production prompt:** Retrieve this T'Challa profile and the current hero note. State that the sampled trailer is Crystal Dynamics' game continuity, not a universal canon demonstration. Inspect the actual selected samples and then a complete relevant movement phrase before authoring. Design an offline R6 sequence alternating composed attention, one compact close strike, one whole-body kick and one prepared pounce. Supply launch/landing footprints, arm/torso silhouettes and a named recovery. Keep approved locomotion/UI, avoid invented R6 joints and reserve every forced enemy movement or other denial for G. Use non-mesh kinetic accents with visible charge/release distinction. Reject hidden contact, sideways splits, uncontrolled flips and jitter. Report what was actually viewed and tested.

[Local cinematic trailer](Media/ubN1J444rnE.mp4) · [Evidence record](Records/evidence.json). No continuous viewing, audio review or implementation is claimed.
