---
title: "06 Choreograph effects as part of the body performance"
date: 2026-10-17
tags: [research, manga, anime, cartoon, r6, claude-workflow]
evidence: primary-text-and-inspected-stills-or-samples
continuous_review: false
audio_review: false
implementation_tested: false
---

# 06 Choreograph effects as part of the body performance

## The effect has an actor relationship

A character surrounded by a constant effect shell can look decorated rather than powerful. The effect should reveal something about the character's action: where force gathers, which direction it commits, how the environment responds, and when attention returns to the body. This study proposes an effects/body contract that Claude can author before deciding emitter settings. It is especially useful when a strong source character combines animation and effects so closely that they appear to be one performance.

This is an original R6 and non-mesh production proposal. The source is a studio explanation and sixteen inspected samples from its Te Ká breakdown. The source does not demonstrate Roblox carriers, native performance, or a non-mesh-only implementation. Its visual result must not be cited as proof that a particular ParticleEmitter, Beam, Trail, or flipbook arrangement will work in SMASH.

## Bounded source evidence

Walt Disney Animation Studios explains that Te Ká's fire, lava, smoke, and other effects reinforce character and story. The inspected progression shows a fiery figure among dark rock forms, labeled layout/animation/effects comparisons, exposed component views, and a final scene with atmospheric integration. The body and surrounding material occupy different shapes across samples. These observations support studying coordination; they do not reveal exact simulation parameters or exposure timing. [Primary effects process page](https://www.disneyanimation.com/process/effects-animation/).

## Write the body event first

Start with a body event that remains intelligible when effects are hidden. For example, a fighter gathers intention near the torso, commits through a forward arm action, reaches a destination, and returns to a stable stance. Name the source region, the intended travel direction, and the support state. If those cannot be identified in the animation, effects should wait. They cannot reliably explain a force direction that the body itself contradicts.

Next identify which part of the effect belongs to the character and which belongs to the environment. An aura may move with the torso. A contact dust burst belongs to a world location. A wake belongs to a history of movement. Treating all three as children that simply follow the current root risks making the environment slide with the actor or making a trail erase the path it was meant to reveal.

## A proposed five-layer contract

| Layer | Performance job | Proposed carrier and space | Release condition |
| --- | --- | --- | --- |
| Gathering accent | Reveal preparation without covering the pose | Sparse particles around a chosen body region | Commitment begins |
| Direction cue | Connect body intention to travel | Beam or short trail aligned to the planned action | Travel ends or is interrupted |
| Contact accent | Localize a confirmed visual outcome | World-positioned particle/flipbook burst | Accent has restored useful scene information |
| Residual wake | Preserve the event's path briefly | Trail history or sparse detached particles | Authored decay completes |
| Environmental response | Relate the action to the scene | Surface-local dust or sparks | Response finishes or context becomes invalid |

The table is a design hypothesis, not a mandatory stack. A small move might need only two layers. Each retained layer must explain something the others do not. State orientation, depth arrangement, phase, and cancellation behavior in the specification. Carrier selection does not by itself establish convincing volume, correct occlusion, or acceptable runtime cost.

## Follow the newest owner rule precisely

All energy, light, fire, smoke, dust, sparks, streaks, auras, beams, rings, shockwaves, and impact stars use spatial non-mesh VFX. Green Lantern's constructs remain the named mesh exception. Solid physical props, weapons, costume pieces, and sets remain meshes. Do not broaden the construct exception to every green effect or treat a temporary attack mesh as a physical prop merely to evade the rule.

Spatial placement means meaningful origins, depth, and direction; it does not mean true volumetric rendering. A collection of flat particles can suggest volume while retaining view-dependent limitations. A beam can provide a useful ribbon without becoming a solid cylinder. Claude must state the desired visual cue and test the carrier arrangement from relevant cameras rather than advertising it with an unsupported technical label.

## Coordinate phases without making every layer identical

Preparation can accumulate a restrained cue near the acting region while leaving the hands and face readable. Commitment can redirect that cue along the action. Contact can produce a concentrated response at the outcome location. Recovery can release the body while residual effects continue on their own decay. This phase relationship creates a performance arc without requiring every layer to share the same lifetime or maximum brightness.

Do not infer exact delays from the sampled film. Use a named event ledger and compare proposed offsets in a preview. A residue that persists too long may imply another attack; a residue that disappears instantly may make the event feel disconnected from its environment. The correct revision depends on the current move, camera, and surrounding action. Record the observed problem and the changed interval instead of presenting one delay as universally cinematic.

## Handle interruption and alternate outcomes

Specify what happens if preparation is canceled, travel ends early, contact misses, or the actor is removed. A gathering aura may fade without creating a contact burst. A detached world response may finish after the actor moves away. A trail may stop emitting while its existing history decays. These are proposed presentation outcomes; the actual lifecycle behavior requires implementation review and testing.

Nothing in this plan authorizes a new stun, knockdown, launch, or anchor. G-only opponent control denial remains protected. A dramatic dust burst must not silently introduce a gameplay knockback. Approved Loco190 movement and Theme089/Inked Steel UI stay unchanged. The body animation also follows the current crouch/kick standard, including intentional torso-leg overlap and whole-body kicks with a planned return.

## Test hierarchy before increasing detail

Review body-only, each layer alone, and the combined effect at the same camera and time. Then inspect a side and elevated view. Ask whether the source region is understandable, whether the travel cue agrees with the body, whether contact is localized, and whether the recovery becomes readable again. A single attractive screenshot cannot prove these temporal and spatial relationships.

| Failure | Smallest useful revision | Rejection condition |
| --- | --- | --- |
| Aura hides the acting limb | Move or reduce local coverage | Limb remains unreadable in the gameplay view |
| Dust follows the fighter after contact | Reconsider source space and ownership | Environment response still slides with actor |
| Wake suggests the wrong direction | Inspect recorded path and orientation | Side view still contradicts movement |
| Every phase looks equally intense | Separate layer peaks and retire redundant layers | Preparation and aftermath remain indistinguishable |
| Miss creates a successful-hit spectacle | Branch the presentation outcome | Clear miss still emits contact-specific response |

## Claude coordination prompt

“Inspect the official breakdown sheet and read its evidence limits. Start from the approved body performance, then write an effects/body contract with source region, carrier, space, orientation, phase, interruption, and alternate outcome for every layer. Use non-mesh spatial VFX except the explicit Green Lantern construct case. Show body-only, isolated-layer, and combined comparisons. Do not claim film simulation methods, native performance, or exact timing from samples. Reject decorative layers that obscure the action or imply unauthorized gameplay.”

Deliver an editable event/envelope specification, the comparison views, and a receipt that distinguishes reference inspection from implementation tests. AI can help organize and revise these artifacts, but an organized plan is still a plan. The quality gain comes when the rendered result is inspected and corrected against its stated performance job.

## Local evidence

- [disney-teka-effects: inspected still or sampled sheet](Media/disney-teka-effects/overview.jpg) · [acquisition receipt](Media/disney-teka-effects/receipt.json)
- [disney-teka-effects: local source video, sampled review only](Media/disney-teka-effects/reference.mp4)

[Evidence boundaries and inspection receipts](Records/evidence-receipts.json) record which media were inspected. Downloaded footage was not continuously watched or audio-reviewed, and no native implementation was tested. Reference imagery remains source material, not a production texture license.

## Sources

- [Walt Disney Animation Studios — Effects Animation](https://www.disneyanimation.com/process/effects-animation/)

## Related

- [01 Translate manga panels into causal R6 shots](01%20Translate%20manga%20panels%20into%20causal%20R6%20shots.md)
- [03 Build impact accents without inventing source timing](03%20Build%20impact%20accents%20without%20inventing%20source%20timing.md)
- [Existing phase guidance provides the attack-wide foundation](../../../03%20VFX/R6%20Production/Direction%20and%20VFX/Animate%20the%20effect%20across%20the%20whole%20attack.md)
- [Spatial assemblies explain carrier limits without false volume claims](../../../03%20VFX/R6%20Production/Direction%20and%20VFX/Non-mesh%203D%20effects%20are%20spatial%20assemblies.md)
- [Runtime and view studies supply the next implementation questions](../../../03%20VFX/Development%20Encyclopedia/Spatial%20Non-mesh%20VFX/INDEX.md)
- [Interruption research prevents effects outliving the intended state](../../Development%20Encyclopedia/Animation%20Research/12%20Test%20interruptions%20as%20animation%20state%20transitions.md)
- [Track index](INDEX.md)
