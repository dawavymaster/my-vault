---
title: "Spider-Man 2 - preserving the floor relationship through a low rescue transition"
tags: [research, cinematography, animation, dense-sample-study]
date: 2026-10-16
status: research-proposal
evidence: sampled-frames
implementation: false
---

# Spider-Man 2 - preserving the floor relationship through a low rescue transition

Related: [Contact and continuity index](INDEX.md) · [Dragons - connecting a grounded recovery to the next attack](Dragons%20-%20connecting%20a%20grounded%20recovery%20to%20the%20next%20attack.md) · [Spider-Man 2 - handing attention between airborne partners before a target contact](Spider-Man%202%20-%20handing%20attention%20between%20airborne%20partners%20before%20a%20target%20contact.md) · [Spider-Man 2 - staging a rescue beneath a looming overhead mass](../Showcase%20staging%20studies/Spider-Man%202%20-%20staging%20a%20rescue%20beneath%20a%20looming%20overhead%20mass.md)

## What changes between the broad samples

At 564.000 seconds Miles is close to the deck in a compact crouch, one hand low. At 564.250 the body rotates and extends toward the pier. From 564.500 to 565.000 the overhead sign and people ahead become the main destination, with a controller prompt visible in the source. At 565.250 the hero stretches forward beneath the sign; by 565.500 the sign is angled and web-like strands are visible around the structure. At 565.750 the body is low and nearly horizontal with the legs raised. This sequence is more specific than the earlier isolated image of a hero under a heavy object.

At 566.000 the back and hip region are close to the deck, with one leg raised and the sign overhead. At 566.250 the view presents the front of the body low to the boards, both hands near the surface. At 566.500 the head and shoulders rise under the sign's edge. The 566.750 sample returns to a more sideways low pose; at 567.000 both arms extend forward, and at 567.250 a compact crouched pose is visible from behind. The camera and body both change orientation, so these observations should not be converted into a simple world-space rolling axis without reconstructing the scene.

## Designing around a real obstruction

An original SMASH rescue or evasive G insert can benefit from this sequence of changing clearances. Define the overhead obstacle's swept space and the hero's intended low route before making the camera dramatic. In Blender, use a simple slab and a plain deck. Add the hero's head, shoulders, hips, and feet as readable volumes. The path should make sense when the camera is removed from consideration: a close framing cannot rescue an impossible clearance.

Separate the body supports by phase. A hand may guide the first low transition, the back or hip may become nearest the ground, and a later hand placement may support the rise. The adaptation should choose a coherent sequence rather than copying every sampled pose from a different rig. Keep an independently readable silhouette at the point where the hero passes the obstacle. A cape, backpack, or oversized accessory may require a different route even if the torso clears.

The people near the sign make the destination meaningful, but these stills do not prove the exact result for every bystander. An original scene should identify which person or object is actually affected. If the move protects an ally, show that ally's safe region or resulting position instead of expecting a crowd to communicate success. Do not copy the source's controller prompt into the approved SMASH interface; the prompt is reference context, not a UI requirement.

## Verify the support changes separately from the edit

Review the blockout from a locked side camera first. Mark the lowest point of the head and hips at each intended support change. Then compare the authored cinematic view. If a palm seems to support weight but never reaches the deck, or if the raised foot passes through the obstacle, correct the geometry or animation rather than adding motion blur. Keep any dust subordinate until the route passes this visual check.

For a future gameplay integration, a rescue insert must not silently create a new forced movement or prone state outside G. Camera restoration and approved locomotion remain separate existing responsibilities. Quarter-second stills support an ordered set of poses, not precise velocity, contact duration, friction, or a verified physics solution. The close sequence suggests questions for a model-specific animation test; it does not report that test as completed.

## Evidence boundary and connections

Source: [official publisher upload](https://www.youtube.com/watch?v=ZRhJT2nmvA4). [Interval evidence](Evidence/spider-rescue-impact.json). Timestamps in the prose are requested seek labels at 0.25-second spacing. The interval evidence also records independently verified decoded presentation times; selected frames occur zero to 0.016667 seconds after those labels. All interval contact sheets were visually inspected. Standalone checks use saved 1280-pixel-wide extractions; they are not native-resolution inspection. No continuous playback or audio review.

Key samples: [564.000s](Frames/spider-rescue-impact/00564.000s.jpg) · [564.250s](Frames/spider-rescue-impact/00564.250s.jpg) · [564.500s](Frames/spider-rescue-impact/00564.500s.jpg) · [565.000s](Frames/spider-rescue-impact/00565.000s.jpg) · [565.250s](Frames/spider-rescue-impact/00565.250s.jpg) · [565.500s](Frames/spider-rescue-impact/00565.500s.jpg) · [565.750s](Frames/spider-rescue-impact/00565.750s.jpg) · [566.000s](Frames/spider-rescue-impact/00566.000s.jpg) · [566.250s](Frames/spider-rescue-impact/00566.250s.jpg) · [566.500s](Frames/spider-rescue-impact/00566.500s.jpg) · [566.750s](Frames/spider-rescue-impact/00566.750s.jpg) · [567.000s](Frames/spider-rescue-impact/00567.000s.jpg) · [567.250s](Frames/spider-rescue-impact/00567.250s.jpg).

The archer recovery isolates support and weapon clearance; the airborne-partner study follows the next change of scale and attention. The existing linked primer supplies broader planning context rather than additional watched evidence.
