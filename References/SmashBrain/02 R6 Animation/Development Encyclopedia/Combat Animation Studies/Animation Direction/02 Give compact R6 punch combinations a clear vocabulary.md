---
title: "02 Give compact R6 punch combinations a clear vocabulary"
date: 2026-10-17
tags: [research, r6, combat-animation, animation-direction, claude-workflow]
evidence: primary-text-and-sampled-image-inspection
continuous_review: false
audio_review: false
implementation_tested: false
---

# 02 Give compact R6 punch combinations a clear vocabulary

## Direct a fighter, not a collection of arm swings

A compact fighter should remain identifiable when effects, clothing detail, and camera shake disappear. The direction question is what the fighter repeatedly chooses: short direct entries, guarded pressure, evasive angles, low body attacks, or emphatic rising finishes. Those choices should form a vocabulary. A combination then reads as a purposeful sentence assembled from that vocabulary. This is an original critique framework for SMASH R6, not a claim that every fighter needs realistic boxing or that a particular stance guarantees balance.

Begin with three traits and their visible consequences. For example, “economical” may mean small preparatory travel; “watchful” may mean a recognizable nonstriking-arm guard; “committed” may mean the torso clearly participates in the selected heavy accent. Do not choose contradictory instructions such as constant maximum motion and effortless economy without explaining when the performance switches between them. A character can change strategy, but the change should have an identifiable cause.

## What the inspected material actually supports

Steve Fox's targeted sheets begin with close-ups; the ordinary side view appears around 37.52 seconds. The visible sequence contrasts guarded punches, lower body levels, and a rising finish. These images motivate a vocabulary study, not exact punch timing or competitive frame analysis. The Naruto/Sasuke sheets provide a different comparison: changing hand relationships and close framing emphasize an exchange between two performers. Neither sample proves an R6 implementation.

[Riot's 2022 Illaoi development article](https://www.riotgames.com/en/news/dev-illaoi-in-project-l) describes defining character direction, exploring poses, and testing movement studies on a rough model from the game perspective. The transfer is to test whether the desired identity survives the actual proportions and camera. It is not permission to import that character's mechanics, scale, or knockdown behavior into SMASH.

## Define guard as an intentional state

The nonstriking arm needs a job that remains legible at the chosen distance. It may cover the head region, keep a compact chest silhouette, prepare the next attack, or counterbalance a committed rotation. In R6, one rigid arm cannot reproduce a bent human forearm wrapped around the face. Translate the protective shape using available shoulder orientation and torso presentation. A rectangle disappearing into the torso is not an acceptable substitute for an elbow bend.

Use at least three distinct guard intentions when the character calls for them: a neutral ready shape, a compressed transition during commitment, and a recovered shape that can branch. They may be visually similar; their relationship to the next action matters more than exaggerated difference. Do not force an extra guard pose between every punch. A meaningful continuation may flow directly into another preparation while still keeping the fighter's facing and balance intent understandable.

## Critique the combination's grammar

For each beat, write a short verb phrase: probe, commit, redirect, recover. Then identify what changes between beats. A combination with three “commit” labels may lack contrast, but it is not automatically wrong; the director must explain why repeated commitment is the desired identity. A combination with no recovery intention is incomplete for interactive use even if its final still looks impressive.

Distinguish preparation from accidental retreat. If the torso leans backward before every punch and both arms swing away, the fighter may appear surprised by their own attack. Revise one beat into a smaller preparation while retaining the other as the major commitment. Distinguish recoil from indecision too: a single controlled return can read as reset, while repeated direction changes near the same pose can erase the fighter's confidence.

## Concrete revision: mirrored hands

Imagine a left-right combination in which both arms move symmetrically outward on the first hit, cross the chest together, and reverse on the second hit. The silhouette becomes a rotating windmill. Preserve the intended striking-arm endpoint first. Reduce the opposite arm's excursion and place it in a deliberate guarding or preparatory relationship. Let the torso connect the two attacks instead of asking both arms to describe the whole rhythm.

The revision should still work from a rear three-quarter gameplay view, where a forward arm may overlap the torso. Test a small change in torso facing or arm separation before increasing the swing amplitude. If the shape only reads from a dramatic side camera, keep that limitation explicit. Do not solve gameplay readability by forcing an unapproved camera on every opponent.

## Concrete revision: every punch reaches the same place

Suppose a lead, cross, and rising strike all finish at the same height with the same torso angle. Different effect colors will not create a convincing physical vocabulary. Give the lead a compact destination, let the cross express a different degree of body commitment, and give the rising accent a visible lower preparation and a distinct endpoint. These are relative design differences, not fixed angles or durations.

Now remove the target and inspect the miss. The attacker should complete the chosen action without requiring a target teleport to make the arc plausible. Reintroduce a passive target for visual alignment, while keeping hit authority and opponent response separate. The reference's dramatic launch is a presentation observation, not authorization for ordinary attacks to deny control. Only approved G behavior may introduce stun or knockdown.

## Failure matrix for a direction review

| Failure | First revision to compare | What would invalidate the apparent improvement |
| --- | --- | --- |
| Hands read as equal competing accents | Give the nonstriking arm a smaller clear role | Main attack becomes hidden by the new guard |
| Combo feels like one loop repeated | Change one beat's level, facing, or commitment | Change exists only in effects or camera cuts |
| Fighter seems to lose the opponent | Recheck head/torso facing through transitions | Tracking creates a new neck snap or torso twitch |
| Finish collapses into idle | Author a purposeful recovered stance | Recovery changes approved locomotion or introduces a forced pause |
| Punch looks powerful only on hit | Review the same authored miss | Target manipulation is still necessary to hide the path |

Each comparison should isolate one direction decision. A table entry is not a diagnosis of the current game. The reviewer must attach an actual preview interval before marking it as present. If a body part is obscured, mark the criterion unobservable rather than inferring success from sparks.

## Recovery carries personality

The return is often where an AI-authored fighter loses character. A fast linear snap to generic idle makes a guarded boxer, a heavy brawler, and a precise martial artist converge on the same mechanical ending. Specify the destination and its meaning: ready to repeat pressure, disengage, or redirect. Keep the return compact if that is the chosen identity, but make its path and final orientation deliberate.

A recovered pose is not necessarily motionless. It is a pose from which the next approved action can begin without an unexplained correction. Compare interruption into the existing locomotion and permitted follow-ups. Do not rewrite Loco190 to accommodate a badly directed attack. Preserve Theme089/Inked Steel and all current combat control rules. The direction study proposes animation changes only; it does not certify runtime blending or replication.

## Direct instruction to Claude

“Use the local Steve and hand-to-hand studies to explain one transferable visual principle each. Define this fighter's three visible traits, then review my combination without effects. Label every main beat and assign the nonstriking arm a role. Supply one revision for the weakest silhouette and one for the least purposeful return. Keep the actual rigid R6 joint contract. Show the same camera, target setup, and timing in each comparison unless timing is the variable being tested. Report what was inspected, what was only inferred, and which transition still needs a native preview.”

Accept vocabulary that is observable across more than one move and does not destroy individual move identity. Reject generic claims that the result now “looks like Tekken.” The useful result is a defensible set of choices that Claude can apply consistently, then challenge when a new attack demands different behavior.

## Sources and evidence

- [Dev: Illaoi in Project L](https://www.riotgames.com/en/news/dev-illaoi-in-project-l) — Primary developer text read; embedded media not reviewed for this source.
- [Inspection and source receipts](Records/source-receipts.json) — distinguishes reused sheet inspections from the three newly inspected Roblox sheets.

## Related

- [Intentional timing versus twitch](01%20Direct%20intentional%20anime%20timing%20without%20excusing%20twitch.md)
- [Rigid-leg direction](03%20Critique%20rigid-leg%20kicks%20through%20support%20and%20return.md)
- [Comparison protocol](04%20Compare%20combat%20references%20without%20false%20quality%20scores.md)
- [Steve Fox corrected visual study](../Anime%20and%20Fighting%20Games/02%20Steve%20Fox%20-%20punches%20with%20a%20stable%20guard.md)
- [Naruto and Sasuke visual study](../Anime%20and%20Fighting%20Games/04%20Naruto%20and%20Sasuke%20-%20purposeful%20hand-to-hand%20choreography.md)
- [Punch construction lab](../Production%20Lab/01%20Build%20an%20R6%20punch%20from%20support%20through%20recovery.md)
- [Per-joint blend matrix](../../Animation%20Research/04%20Design%20a%20per-joint%20blend%20matrix%20for%20combat.md)
- [Ryu staging study](../Anime%20and%20Fighting%20Games/03%20Ryu%20-%20clean%20staging%20and%20a%20legible%20attack%20chain.md)
- [Animation Direction index](INDEX.md)

<!-- current-owner-precedence -->
Current owner precedence (2026-10-17): all visual effects use spatial non-mesh carriers except Green Lantern constructs. Solid physical props, weapons, costume pieces and sets remain meshes. The owner R6 standard intentionally permits upper-leg overlap into the torso for a tucked crouch and requires whole-body kicks; rigid legs still have no anatomical knee. Its numbers are project requirements, not universal biomechanics. Always record authoring FPS when converting frame counts. Research does not authorize changes to movement authority or live controls. [Owner standard](../../../Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
<!-- /current-owner-precedence -->
