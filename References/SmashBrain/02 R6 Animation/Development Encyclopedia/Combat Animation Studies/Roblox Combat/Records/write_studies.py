from pathlib import Path
import json, re, os
from urllib.parse import quote
V=Path(r"C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain")
C=V/"02 R6 Animation/Development Encyclopedia/Combat Animation Studies/Roblox Combat"
A=C.parent.parent/"Animation Research"
names=[
"01 Janxt - staged counters and a rigid-limb kick.md",
"02 Tze - early Jujutsu Shenanigans impact readability.md",
"03 Heroes Battlegrounds - approach rotation and recovery.md"
]
def link(label,p):
    return "["+label+"]("+quote(os.path.relpath(p,C).replace("\\","/"),safe="/.")+")"
def header(title):
    return f'---\ntitle: "{title}"\ndate: 2026-10-17\ntags: [animation, r6, combat, visual-study, sampled-reference]\nstatus: sampled-visual-study\nimplementation: false\n---\n\n# {title}\n\n'
texts={}
texts[names[0]]=header("Janxt: staged counters and a rigid-limb kick")+r'''## Source and evidence boundary

[Janxt — another fight animation](https://www.youtube.com/watch?v=1JEQCHBOfXo), published 2025-04-12, is an original Moon Animator showcase. The description credits VFX to @reshiftedblue. It is an authored sequence, not evidence of a playable combat implementation. The source is 1080p, 60 fps. Review used an overview, 200 ms samples from 13.2–18.6 seconds, and 50 ms samples from 14.8–15.4. One 15.15-second image was additionally inspected at its saved 960-pixel width. No continuous playback or audio review occurred.

[Local reference](Media/1JEQCHBOfXo/reference.mp4) · [Kick samples](Frames/1JEQCHBOfXo/kick-detail.jpg) · [Earlier exchange](Frames/1JEQCHBOfXo/exchange-a.jpg) · [Later exchange](Frames/1JEQCHBOfXo/exchange-b.jpg)

## Observed poses, not inferred rig controls

At 14.0 seconds the gray fighter's arm crosses the purple fighter's head region. By 14.4 the purple torso leans back near the wall. The 15.15–15.20 samples show the gray torso leaning away while a rigid-looking leg extends toward the purple fighter's middle; the other gray leg is lower. Purple is displaced wallward in subsequent samples. At 16.6–16.8, purple's pale forearm extends toward gray's upper body. Gray is airborne by 17.0, with a white ring near purple. Purple is upright again at 17.4–17.6. At 18.0–18.2, afterimages and another large action obscure parts of the exchange.

![Kick sequence sampled every 50 ms](Frames/1JEQCHBOfXo/kick-detail.jpg)

These frames do not reveal the joint hierarchy, prove a planted support foot, or establish continuous smoothness between samples. “Rigid-looking” describes the rendered blocks, not an inspected R6 asset.

## Production inference: make the counter legible as a change of control

The useful design question is who appears to own the next beat. A two-character animation often looks noisy when both actors perform equally strong gestures at once. For a new rehearsal, assign one dominant action to each beat and make the other actor answer it through position, guard shape, or gaze. This is an original staging recommendation, not a claim about the author's timeline.

Write the exchange as short verbs before rotating joints: threaten, avoid, counter, reset. Give each verb a spatial result. “Avoid” must change the relation between the threatening limb and the defended body; rotating an unrelated shoulder adds movement without explaining the event. “Counter” needs a new line of action that can be recognized from a distant camera. “Reset” should restore an actionable stance rather than collapse all channels into their starting values simultaneously.

For classic R6, lower-body readability should come from whole-leg orientation, hip placement through the actual rig, torso counterbalance, root travel where permitted, and camera separation. Do not insert a knee or ankle into the explanation merely because the pose resembles a human kick. If the existing joint contract cannot reach the intended contact without excessive stretching or floating, adjust the staging or distance. More keyed rotations will not make an unreachable arrangement physically consistent.

## Proposed kick authoring exercise

Start with one attacker and an inert measuring target in an offline rehearsal scene. Record the intended contact region, attack direction, body clearance, and the foot expected to carry support before the kick. Block five poses: readable guard, weight transfer, leg extension, recoil, and a stance able to start the next action. The number of authored poses is a planning device, not a mandated number of exported keys.

Evaluate the five poses from a fixed three-quarter view and the intended gameplay distance. Keep the extension readable without particles. If a leg silhouette merges with the target, move the camera or change the body angle rather than using bloom to announce what the pose cannot communicate. Compare the foot position against a ground marker while the root is moving; image-space stability alone can be produced by a tracking camera.

Next examine interpolation. A strong extension pose can still be approached through a weak arc that cuts through the torso. Inspect intermediate poses around the hip and leg sweep, including the approach to maximum extension and the direction reversal. An exported curve may introduce a tiny reversal or a long ease that changes the intended strike. Preserve the relationship between recoil and the return to support rather than easing every channel identically.

Only then add a response actor. In SMASH Universe, a visual reference never authorizes copying the source's victim launch or forced movement. Ordinary attacks must preserve the project's G-only control-denial rule. A cinematic rehearsal can document an idea, but integrating any stun, knockdown, anchoring, dragging, or input freeze remains subject to that rule.

## Claude production brief

Before authoring, open the three local sheets and the actual reference file if playback is available. State which portions were viewed. Produce a contact ledger and five-pose board tied to the real rig. Identify the expected supporting leg, allowed root movement, intended silhouette, and next-action stance. Mark every unverified inference about the reference as an inference.

Do not describe success as “anime quality” without an artifact. Deliver an effects-off render, a fixed-camera ground view, an in-engine export comparison when implementation is authorized, and a list of remaining faults. Do not repair a drifting support leg by shaking the whole body, add random jitter to imply speed, or hide the extension behind an impact flash. Do not claim knee flexion on classic R6.

## Acceptance and failure questions

Can a reviewer identify the attacking limb with effects hidden? Does the body prepare for the leg extension without an unrelated oscillation? Does the foot expected to support the body remain consistent with the root trajectory during its declared support interval? Is the return stance usable immediately, or does a secondary adjustment appear after the supposed end?

A failure in the pose board is an authoring problem. A clean board that changes after export requires an export comparison. A clean exported solo clip that twitches only in combat requires an ownership and blend audit. Keep these diagnoses separate. None of those implementation checks were performed for this research study.

## Related

'''
texts[names[1]]=header("Tze: early Jujutsu Shenanigans impact readability")+r'''## Source and evidence boundary

[Tze — jujutsu shenanigan clips](https://www.youtube.com/watch?v=TTN-C_7ErSY), published 2024-01-19, explicitly describes the game as unreleased. This is early development footage, not a statement about current Jujutsu Shenanigans. The existing vault video was reused instead of downloading another copy. Its video stream is 720p, 60 fps. Review used an overview and 200 ms samples over 0.2–3.0 and 26.6–29.4 seconds. The latter interval includes non-combat footage before the close exchange. No continuous playback or audio review occurred.

LOCAL_REFERENCE_TOKEN

[Opening samples](Frames/TTN-C_7ErSY/opening-exchange.jpg) · [Close exchange samples](Frames/TTN-C_7ErSY/close-exchange.jpg)

## Observed contrast between body staging and effects

In the opening room, two dark-clothed figures face each other. The near figure changes torso direction, arm height, and lean across 0.2–1.6 seconds. A black-and-white slash appears near the lower body at 1.8. The view changes by 2.0, so a complete recovery cannot be inferred.

In the later overhead room view, cyan light appears around the near actor's arm region at 28.2–28.4. A bright white/cyan square-like impact obscures much of the body at 28.6. Floor fragments and displaced character parts occupy later samples. By 29.4, two figures are again visible amid the damaged environment. The preceding green minigame screen is unrelated to these combat observations.

![Opening exchange sampled every 200 ms](Frames/TTN-C_7ErSY/opening-exchange.jpg)

These samples do not establish the number of punches, contact accuracy, input timing, collision behavior, or a continuous support-foot path.

## Production inference: distinguish preparation from confirmation

The new production lesson is to assign different jobs to body motion and impact graphics. A player should receive an attack direction before the strongest flash. Otherwise the visual system asks the burst to communicate preparation, contact, power, and outcome at the same instant. That may produce a bright image while making the actual move difficult to read.

For an R6 punch, draft a preparation silhouette that exposes the attacking side. This can involve torso orientation, opposing arm placement, and unequal leg angles within the actual rig. The goal is a specific threat line, not generic busyness. A useful preparation can be short; length alone does not guarantee clarity. Check whether a player at the normal camera distance can distinguish it from the preceding recovery.

Treat impact as confirmation of a spatial event. Define a contact plane or region in the rehearsal, then make the visual accent describe that location. A burst centered on the root may be convenient but can imply a body collision when the motion is meant to be a hand strike. If the hand and target overlap badly, fix the pose or spacing before expanding the burst.

After the accent, leave enough visible body information to understand what happened. The proposed production check is to inspect the first unobscured frame after the burst and ask whether the actor has a coherent follow-through. A particle lifetime should not become the accidental duration of an unreadable pose. This is a design check, not a measured timing rule extracted from the clip.

## A three-pass R6 repair experiment

Pass one contains only the actor, neutral lighting, and a marked floor. Author the punch with a clear start, reach, and return. Record the intended torso turn and whether each leg is supporting, stepping, or merely changing pose. Do not let both legs shuffle because an AI generated independent alternating sine waves. If the actor is stationary, the root contract must explain any body translation that changes reach.

Pass two adds a simple target marker and a small contact accent. Render the exact same motion. The accent should make the event easier to locate without changing its apparent direction. Compare the silhouette before the accent and after it clears. If these do not belong to the same motion, the effect is masking a discontinuity.

Pass three introduces the intended cosmetic density. Perform an ablation comparison by switching off one layer at a time: contact flash, trail, debris, camera shake, then all VFX. Record which layer contributes useful information and which only increases screen coverage. A beautiful debris pattern is not evidence that the underlying footwork has improved.

This experiment is proposed. No animation asset, effect system, or live SMASH Universe implementation was changed during this study. The early source clip supplies visual questions; it does not supply engine parameters that can be copied into a production script.

## Ground destruction is a separate system

A cracked floor may communicate force, but it cannot establish how an attacker remained balanced. Debris can hide the exact area needed to judge the support foot. Keep animation review and environmental-effect review separate, then reunite them in the final shot.

For SMASH Universe, do not treat the source's displaced opponent or destruction as a permission to add ordinary-attack control denial. Only G may stun, knock down, anchor, drag, freeze input, or otherwise deny the opponent's control. A proposed environmental accent should also avoid silently changing navigation or collision unless that behavior is part of the authorized gameplay design.

The technical implementation of the source is unknown. Its bright accent does not prove whether it used a mesh, a particle, a beam, a GUI, or a combination. Recreating the visual purpose with non-mesh components is a separate design proposal and must be labeled that way.

## Claude production brief and acceptance

Read the reference-first workflow, this study, and the support/contact notes before generating motion. Return a short statement of what is visible, what is inferred, and what remains unknown. Build the effects-off action first. Request critique on the contact region, body direction, and return stance rather than asking whether the clip looks impressive.

Reject random root oscillation, automatic full-body resets at impact, and a trail that suggests a path the limb never follows. Reject a “perfect foot plant” claim based on a moving camera or an obscured sole. For each correction, identify whether it changed the authored pose, interpolation, exported representation, or runtime owner. A source reference becomes useful when it drives a falsifiable decision; saving it alone does not train a reliable animation process.

## Related

'''
texts[names[2]]=header("Heroes Battlegrounds: approach, rotation, and recovery")+r'''## Source and evidence boundary

[Heroes Battlegrounds — MASTERY BAKUGO and IIDA REWORK](https://www.youtube.com/watch?v=dN_3hJdGB5o), published 2026-08-29, comes from the game's named channel with its community links. It is a recent update showcase, not an inspected project. The local video is 1080p, 60 fps. Review used 22 broad samples, 250 ms samples at 0–4 seconds, 500 ms samples at 96–106, and 50 ms samples at 99.4–100.4. The later broad samples include cosmetics and emotes. They are not counted as additional combat studies. No continuous playback or audio review occurred.

[Local reference](Media/dN_3hJdGB5o/reference.mp4) · [M1 samples](Frames/dN_3hJdGB5o/m1-sequence.jpg) · [Iida samples](Frames/dN_3hJdGB5o/iida-sequence.jpg) · [Turbine detail](Frames/dN_3hJdGB5o/turbine-detail.jpg)

## Observed staging in the sampled windows

The opening M1 samples alternate body lean and orange arm-region accents; a larger burst appears at 1.75 seconds, followed by a more upright figure around 2.25–2.5.

In Turbine Drive, the actor approaches the dummy at 99.4–99.65 with light near the legs. At 99.7–99.9, the body is lower and rotated near the target. White/cyan circular effects become dominant at 99.95–100.10. The actor is more upright at 100.15–100.20; by 100.30–100.40, the strongest ring has cleared and the attacker is separated from the target. The camera, small dark legs, and effects prevent reliable sole-contact judgments.

![Turbine Drive sampled every 50 ms](Frames/dN_3hJdGB5o/turbine-detail.jpg)

The samples support these pose and coverage observations, not the backend move logic, exact hit count, joint type, network behavior, or every-frame continuity.

## Production inference: build a move as spatial phases

A useful proposed structure is approach, redirection, accent, and recovery. These are animation design phases, not claims about the game's code. Each phase should answer a different question: where is the attacker going, how does the body redirect force, what confirms the event, and where can the actor go afterward?

For an original SMASH Universe action, sketch those phases in a top-down path diagram and a side-view pose strip. The top-down diagram reveals whether an apparent spin is an in-place rotation, a curved travel path, or both. The side view reveals whether a low torso is supported by the intended leg configuration or merely intersects the floor. Avoid using camera rotation to compensate for an unclear world-space path.

For classic R6, a low rotational action needs deliberate whole-limb arrangements. There is no automatic knee solution hidden inside the standard six-part silhouette. Decide which leg is extended, which leg is closest to support, and how the torso keeps the action readable. If a pose requires anatomical articulation that the actual rig lacks, redesign the silhouette or explicitly use an authorized different rig; do not pretend the limitation disappeared.

## Separate travel direction from pose rotation

AI-authored movement often becomes twitchy when direction selection and pose rotation continually overwrite one another. The research implication is to specify a stable coordinate frame for the move. State whether the intended forward direction is captured when the action begins or updated under a documented steering rule. State which system owns actual character travel and which system produces cosmetic lean.

A proposal can allow steering without chasing a new look direction every render frame. For example, define a constrained turn interval and a later committed strike interval. The exact allowed angles and times must come from gameplay requirements and testing, not this video. The important principle is that a moving input target should not repeatedly reset the animation's reference frame.

Likewise, a turning leg should not be interpreted as a new root destination. Keep root travel, torso orientation, and limb pose as separate authored intentions until the runtime composition is designed. When the preview is clean but gameplay jitters, inspect competing writers and blend ownership before adding smoothing. Smoothing a conflict can reduce the symptom while preserving wrong contacts.

## Proposed dense review protocol

Render an effects-off version from a fixed three-quarter camera. Add a floor grid, a root path trace, and a marker for the declared support region. Sample the approach, rotation maximum, reversal, and recovery at a spacing appropriate to the export frame rate. Inspect the actual intervening frames when a reversal appears; a 50 ms study like this one skips two frames between samples in a 60 fps source.

Then view the complete action in real time. Frame inspection can find a bad pose, but it cannot certify the perceived rhythm or absence of flicker. Record playback separately from sampling. Add the effects only after the naked motion passes the intended contact and silhouette checks. Repeat from the real gameplay camera, since an action designed for a close showcase can become unreadable at a distant arena view.

Inspect cancellation too. Stop the proposed action before contact, during its strongest rotation, and after the visual accent. The character must return through an intentional transition without a root jump or a lingering procedural offset. No cancellation behavior was observed or tested in the source video; this is a required production check for a future implementation.

## Claude production brief

Use the source as a spatial and readability reference. Do not copy its opponent displacement into ordinary attacks: SMASH Universe reserves stun, knockdown, anchoring, dragging, input freezing, and other control denial for G. Preserve the approved locomotion and Theme089/Inked Steel UI.

Before building, deliver an annotated four-phase board, the true rig contract, movement ownership, a support/contact ledger, and an effects-off review plan. Explain which visible features motivate the design and which choices are original. Provide a fallback pose if the requested low spin cannot be made coherent on the current R6 rig.

Reject a spinning root used only to hide awkward feet. Reject a burst that begins before the action direction is readable. Reject a recovery that snaps to idle while the movement controller still carries the actor forward. Reject claims of zero bugs, perfect contacts, or successful replication without the corresponding evidence. The finished reference is a quality target; reliable production comes from these explicit checks and subsequent implementation testing.

## Related

'''
old=V/"02 R6 Animation/R6 Production/Mechanics"
workflow=V/"14 Studio Production/Workflows/Reference-first creation and visual acceptance.md"
relations=[
[(names[1],C/names[1]),(names[2],C/names[2]),("Reachability before IK",A/"09 Evaluate R6 contact reachability before adding IK.md"),("Preserve anime timing",A/"07 Preserve anime timing through curve representation changes.md"),("Support planning",old/"02 Plan support before moving the root.md"),("Fighting steps and pivots",old/"05 Fighting steps pivots and stops need contact intent.md"),("Reference-first acceptance",workflow)],
[(names[0],C/names[0]),(names[2],C/names[2]),("Per-joint combat blend matrix",A/"04 Design a per-joint blend matrix for combat.md"),("Procedural motion ownership",A/"02 Compose procedural motion without accumulating stale poses.md"),("Separate animation owners",old/"03 Diagnose twitching by separating animation owners.md"),("Rigid R6 silhouettes",old/"01 Classic R6 is a rigid silhouette system.md"),("Reference-first acceptance",workflow)],
[(names[0],C/names[0]),(names[1],C/names[1]),("Animation interruption transitions",A/"12 Test interruptions as animation state transitions.md"),("Three-observer replication",A/"03 Prove animation replication with three observers.md"),("Procedural motion composition",A/"02 Compose procedural motion without accumulating stale poses.md"),("Time-based rhythm",old/"06 Use time-based rhythm without smoothing away impact.md"),("Reference-first acceptance",workflow)]
]
existing=V/"90 Research Archive/Campaigns/Deep Archive/Media/Tutorials/TTN-C_7ErSY.mp4"
texts[names[1]]=texts[names[1]].replace("LOCAL_REFERENCE_TOKEN",link("Existing local reference",existing))
for i,n in enumerate(names):
    texts[n]+="\n".join("- "+link(label,p) for label,p in relations[i])+"\n"
    (C/n).write_text(texts[n],encoding="utf-8")
print(json.dumps({"written":names},indent=2))

