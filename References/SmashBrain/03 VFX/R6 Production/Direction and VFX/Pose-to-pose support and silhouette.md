---
title: Pose-to-pose support and silhouette
date: 2026-10-17
tags: [animation, r6, posing, footwork, silhouette]
status: research-and-production-guidance
implementation: false
---

# Pose-to-pose support and silhouette

## Start with what this rig can express

Roblox distinguishes legacy R6 from the more articulated R15 rig. The official Rig Generator description is evidence for the platform distinction; the current game's actual joint hierarchy still has to be inspected before authoring. [Roblox Rig Generator](https://create.roblox.com/docs/studio/rig-builder). Classic R6's arms and legs are single rigid segments. References containing wrists, knees, articulated soles or a segmented spine must be translated into equivalent readable body shapes, not treated as directly retargetable instructions.

The following is an original authoring procedure for this project. Begin with a blank contact ledger containing each important pose, the intended supporting limb, whether the character is planted, stepping, airborne or deliberately sliding, and the next transfer of support. Label a deliberate skid separately from an accidental planted-foot drift. “No sliding” is a useful rejection rule for a declared planted interval; it is not a demand to erase intentional movement from all choreography.

## Build the support before the decoration

For a punch, choose which leg accepts the body and which leg can relocate. Place the body so the visible action has a plausible base. Then stage the shoulders, head and free arm. Do not animate both legs as independent pendulums and hope the torso movement makes sense afterward. When the next strike requires a turn, provide a purposeful pivot or step. The feet should not shuttle randomly between poses merely to avoid intersections.

A rigid leg cannot satisfy every combination of root height, arbitrary hip rotation and flat-bottom contact. If the desired pose is geometrically incompatible with the current rig, change the pose or its support interpretation. Do not solve it by hiding a sunken leg, stretching the body without approval, or baking an invisible knee that will disappear at import. Use the actual bottom of the rigid leg as the visible contact region. There is no independently articulated toe roll unless the inspected rig explicitly includes one.

Separate character-root travel from relative body posing. A beautiful pose in character space can still drift through a planted foot when the root moves. Review the combined result in world space, including turning and any cinematic placement. For a planted span, compare contact to a marker fixed in the supporting surface's coordinate frame while the torso moves. World coordinates suffice on static ground; a moving platform requires support-local comparison, with its world motion tracked separately. This is a visual diagnostic proposal, not a claim that a particular numerical tolerance has been validated for this game. The correct tolerance depends on the shot scale, floor, camera and intended contact.

## Read the pose at useful distances

Capture the pose in silhouette, in the gameplay framing and in the intended close-up. Ask whether the attacking arm separates from the torso, whether the support leg is legible, whether the head has a clear target and whether the free arm contributes balance or intention. A shape that looks exciting from the authoring viewport may collapse into an undifferentiated block at the actual camera angle. Adjust the pose and camera together while retaining believable contact. Do not rely on an effect flash to explain a fist that never reads.

Check the breakdown between poses. The route matters as much as the endpoints: an arm might pass through the torso, a hip might reverse briefly, or a planted leg might swing away and return between two acceptable keys. Review continuous playback and targeted intermediate samples. Increase sampling near known discontinuities rather than assuming uniform coarse screenshots cover the failure. Keep a before-and-after view of the actual defect so “polish” has a concrete meaning.

## Claude pose review prompt

“For each key pose, identify the action, the support state, the direction of force and the silhouette priority. Mark the intervals where contact must remain fixed relative to its supporting surface; use world space only for static ground. Find one pose that fails from the gameplay camera and revise it before adding detail. Explain how the reference's articulated anatomy was translated to this rigid R6 body. Show the breakdown path and the first frame after a support change. Reject random foot shuffling, unexplained levitation and fake knee solutions.”

Related: [Direction and VFX index](INDEX.md), [Anime rhythm](Anime%20rhythm%20on%20a%20rigid%20R6%20body.md), [Combo contact](R6%20combo%20contact%20and%20recovery%20staging.md), [Animation and Rigging Specialist](../../../14%20Studio%20Production/Agents/Animation%20and%20Rigging%20Specialist.md).
