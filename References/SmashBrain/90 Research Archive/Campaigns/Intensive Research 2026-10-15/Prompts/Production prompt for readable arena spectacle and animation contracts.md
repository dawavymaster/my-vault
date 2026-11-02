---
title: "Production prompt for readable arena spectacle and animation contracts"
tags: [research, animation, cinematography, production]
date: 2026-10-15
---

# Production prompt for readable arena spectacle and animation contracts

Related: [Research index](../INDEX.md) · [Media index](../Media/INDEX.md)

## Purpose and authority

Use this prompt to plan, critique, and, only when separately authorized, implement polished SMASH Universe combat presentation. The ambition is a highly finished, responsive arena fighter with convincing animation, clear effects, intentional cinematography, and reliable recovery from interruptions. Terms such as AAA, cinematic, optimized, and zero bugs describe aspirations. Convert them into observable acceptance conditions; do not use them as substitutes for evidence or promise that a complex feature has no possible defects.

Start from the current vault index, rules, owner preferences, and only the relevant hero/system notes. For implementation, compare the notes against current Studio scripts and assets. Preserve approved locomotion and UI, the current hero's gameplay identity, and the G-only stun/knockdown rule. Do not revive conflicting historical non-G control effects because an older note or another game's video includes them. This research prompt does not authorize live changes, plugin installation, or acquiring raw asset packs by itself.

The shot examples are adaptable design guidance. Every cutscene does not have to follow the same order, duration, lens change, camera orbit, particle count, or impact pattern. Retain the purpose of a technique and adapt its execution to the character, ability, arena, and player perspective. A quiet, restrained gesture can be more effective for Magneto than the same full-body effort used for a physical brawler. A weather effect can feel vast without filling every pixel with equally bright lightning.

## Ask the production questions before building

State what the player needs to understand at each beat. Who acts, where does the attack originate, what region is threatened, when is the important contact, and when does ordinary play resume? Name the one visual idea that makes this character recognizable. Identify which parts of the proposed spectacle are visible only to participants and which must remain legible to nearby players. If the current system does not answer those questions, record the uncertainty and inspect the relevant code rather than inventing behavior.

Separate reference evidence from interpretation and proposal. Record the source title, uploader, publication context, exact inspected timestamps, and whether the footage is gameplay, a portfolio concept, a cinematic trailer, a fan-uploaded film excerpt, or an offline render. Do not call an old upload a current update. Do not infer a successful game's performance, balance, retention, or implementation architecture from a visually attractive clip. Metadata discovery is not visual review; sampled stills are not continuous viewing or audio analysis.

If subagents are explicitly authorized for the implementation task, assign bounded roles such as character continuity, animation/contact review, camera/readability review, and runtime integration review. Give each role the same current constraints and a concrete output. Their combined conclusions require a single integration pass. Do not spawn agents merely because this saved research note mentions delegation, and do not count overlapping agent time as extra elapsed research time.

## Build an effect around its readable cause

For each ability, define a visible origin, a main direction or affected region, a decisive change, and a clear decay. A contact spark should help locate contact. A directional trail should help explain travel. A ground ring should convey a meaningful boundary or a deliberately decorative accent without misleading the player about damage range. If an element serves no identifiable purpose at ordinary gameplay distance, remove it or demote its contrast before adding another layer.

Use the [battleground study](../Studies/Battleground%20combat%20footprints%20and%20persistent%20HUD.md) as evidence that strong local blue accents can remain readable on a relatively quiet arena floor. This is not a command to make every SMASH ability blue or to reproduce that game's combat rules. Preserve the visible attacker and target during ordinary exchanges. Reserve large screen-filling effects for beats whose presentation contract supports them, and ensure bystanders retain the information needed to navigate the shared arena.

Describe the effect in layers that can be inspected independently: character pose, primary energy or matter, directional accent, contact accent, environmental response, and residual detail. These are organizational choices, not a requirement that every effect use every layer. A non-mesh solution may use sprites, trails, beams, lighting, or interface elements where appropriate to the existing system. A mesh is justified when silhouette, volume, or perspective requires it. Neither category is automatically cheaper; inspect actual simultaneous instances, coverage, and device behavior.

## Animate contact before hiding it with effects

Block the essential body mechanics in Blender. Establish support, balance, anticipation, the path into action, contact or near-contact, and recovery. Check shoulders, elbows, wrists, hips, knees, and feet for believable relationships. Use the [Naruto study](../Studies/Naruto%20contact%20chains%20and%20clone%20staging.md) to evaluate paired contact and purposeful crowd staging. It does not authorize importing the source choreography or replacing the documented 34-second Naruto ultimate.

For paired actions, work with both rigs and the camera in one staging scene. Use a consistent scale and a clearly marked ground plane. A wrist block needs an actual contact relationship; a grapple needs an understandable support path; a throw needs a readable departure. Avoid relying on a flash to conceal a large positional correction. If the exported rig has fewer joints or different proportions, simplify the action to a strong silhouette instead of forcing an impossible hand configuration.

Review the twelve animation principles as questions about the shot, not as a checklist of exaggerations to apply everywhere. Does anticipation prepare the action? Do timing and spacing communicate the intended weight? Does staging direct attention? Do arcs make the path clear? Do follow-through and overlapping action support the main motion? Does secondary action reinforce rather than compete? Are appealing poses and solid construction preserved? Use squash, stretch, exaggeration, slow-in/slow-out, and pose planning only where they support the intended material and performance. A rigid machine and a soft cape need different treatment.

For Magneto, evaluate quiet torso control and deliberate hands before adding metal density. For Storm, evaluate the relationship between pose, weather direction, and the bright release. For Stormtrooper, evaluate weapon grip, aim, stance, and recovery before adding blaster light. These are character-specific priorities from the new studies, not measured recreations of source rig behavior. Maintain visible attachment relationships during export and playback; effects should not slide away from hands or weapons because their coordinate spaces disagree.

## Design camera movement around comprehension

Give each camera move a reason. A close view can establish intent or contact. A wider view can explain displacement, a group arrangement, or environmental scale. A low angle can establish authority when the composition supports it. A moving shot should reveal something that a static one would conceal, not merely rotate because movement sounds cinematic. Keep the important silhouettes separated during the most information-heavy action.

Use a graybox camera pass before detailed texturing. Identify the subject, intended screen region, camera path, target path, framing, and transition into and out of each shot. Check near-plane clipping, cape intersections, extreme field-of-view distortion, and accidental passage through walls. Mark the beats where the viewer must recover spatial orientation. A dramatic orbit is successful only if the target, attack direction, and next composition remain understandable.

For a Mawarikomi-style orbit in Flash's current sequence, first inspect and preserve the approved director's actual timing and geometry. The vault records a 30-second v250 baseline, a 277-degree orbit in its documented section, three Earth laps, and the later impact. This prompt does not replace those values with a generic orbit. If a different hero uses an orbit, design it for that hero instead of copying Flash's angular travel. Do not claim an uninterrupted camera path from a few still images.

## Separate cinematic presentation from combat authority

For every important cue, document the event's name, owner, trigger, payload, repeat policy, and cleanup behavior. Distinguish a cosmetic flash from authoritative damage or control. A reference hit counter does not define SMASH damage timing. Repeatedly arriving at a visual marker must not accidentally apply gameplay effects twice. A late visual effect should not retroactively create an unapproved hit.

Roblox documents named animation events and marker signals as a way to coordinate actions with animation playback. Consult the current project implementation before choosing that mechanism or an existing director timeline. [Animation events](https://create.roblox.com/docs/animation/events). In the plan, describe the intended synchronization and its failure cases; do not provide an untested replacement script merely to make the proposal look complete.

Animation stopping and animation finishing its fade are separate lifecycle concerns. Roblox's AnimationTrack documentation distinguishes Stopped from Ended, with Ended associated with the track no longer affecting the subject after its fade. [AnimationTrack](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack). Choose cleanup events according to the resource being released. Do not assume that every resource must wait for a fade, or that a stop event proves the entire cinematic has returned camera and controls.

## Make interruption behavior concrete

Plan for participant removal, target death, respawn, cancellation, round reset, a missing animation, and a camera transition interrupted by another legitimate system. Each temporary resource needs an owner and a way to release it once. Include camera ownership, temporary visual clones, connections, sounds, attachments, spawned effects, and any permitted temporary state. Restoration must use the project's current ownership model so that an old cinematic cannot overwrite a newer camera or movement state.

The [Jujutsu domain study](../Studies/Jujutsu%20domain%20spectacle%20and%20transition%20ownership.md) motivates this question through visible changes between city, close-ups, and enclosed effects. It does not reveal the source game's internal cleanup architecture. For SMASH, produce a small state diagram or written sequence that shows entering, active presentation, normal exit, and interrupted exit. A scene that looks polished only when nobody leaves is incomplete.

Keep cosmetic clones separate from playable identity and damage authority. A clone's disappearance should release its own effects, not terminate an unrelated participant's ability. A late callback should verify that its owning presentation is still current before applying a camera change. These are design requirements to validate in the actual code, not claims that a particular existing module is defective.

## Use Figma and Blender for the work they support

Use Figma for readable interface planning, vector masks, texture-layout concepts, icon studies, and documented states when that work is authorized. Keep approved SMASH interface hierarchy, typography, and combat controls intact. Do not treat a Figma mockup as proof of runtime input handling, accessibility, or performance. If producing a texture mask there, document its export size, intended channel use, scale, and how it will be checked on the final surface.

Use Blender for required geometry, rigs, animation, UV work, and material previews. Start with existing compatible assets when possible. Detailed surfaces should support readable large forms: broad cliff structure before tiny cracks, a recognizable weapon silhouette before small panel lines, a coherent cape outline before wrinkle density. Preview the asset under the intended game's approximate lighting and camera distance, then verify the imported result. An attractive offline render is not evidence that a Roblox material or rig behaves identically.

## Prove quality with bounded comparisons

Capture a baseline before changing an authorized implementation. Compare the same camera, scenario, resolution, and device conditions after the change. Review effects off, essential effects only, and full presentation. Use normal gameplay distance and a deliberately difficult background. Check whether reduced visual settings retain attack origin, direction, contact, and exit cues. Define any proposed particle or geometry budget as provisional until measured.

Roblox's MicroProfiler guidance supports examining frame behavior and adding named profiling regions around relevant work. Use that to locate recurring or intermittent costs rather than inferring performance from a showcase upload. [MicroProfiler use](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler). Record the device, scenario, measured behavior, and unresolved limitations. No runtime measurements were performed in this research session.

Deliver a reviewable package: reference evidence, the proposed visual changes, preserved gameplay constraints, shot or event plan, asset provenance, implementation notes when authorized, and actual validation results. Label untested assumptions plainly. End with the remaining concrete questions, not a claim of perfection. The successful outcome is a presentation whose character identity, contact, camera, effects, and cleanup can each be explained and checked.
