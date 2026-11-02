---
title: Sniper - support the prop before polishing the gesture
tags: [cinematics, animation, r6, props, reference]
date: 2026-10-26
---
# Sniper - support the prop before polishing the gesture

## Sampled primary evidence

The recovered Valve upload was examined through two twelve-image sheets. In the detail interval, the rifle is supported near the shoulder and by the forward hand at 54 seconds. Body and rifle shift together by 55.5–56.5. A cut changes the staging at 57. The seated character lowers one hand while retaining the rifle; at 60 he raises a cup. The overview also places the character in driving, aiming and phone contexts. These are sampled observations, not dialogue analysis or continuous motion review. [Valve video](https://www.youtube.com/watch?v=9NZDwZbyDus), [overview](Media/Session010/9NZDwZbyDus-overview010.jpg), [detail](Media/Session010/9NZDwZbyDus-detail010.jpg).

## Original R6 production problem

A physical prop is a relationship between the performer, the object and its support. Animating an arm first and attaching the prop afterward can create a floating grip, a stock that cuts through the torso, or a support hand that slides along the object. For a rigid R6 body, the problem is especially visible because an unavailable elbow cannot absorb the error. Plan the allowed contact before making expressive offsets.

Write a contact register for each beat. Identify the prop's primary owner, its orientation, any second contact, and which contacts are intentionally released. A two-handed pose and a one-handed gesture are different states. Decide the release beat explicitly rather than letting a hand drift away while the prop remains inexplicably fixed in space. This register is a production proposal; no constraint setup or animation was tested here.

Block the torso and shoulder relationships with a plain proxy. The visible hand end of a block arm can imply a grip through placement and overlap, but it cannot articulate fingers or bend at an elbow. Preserve the approved body. If the required contact cannot work, change the prop placement, staging or shot angle and document the adaptation. Do not conceal an impossible relationship behind glow or camera shake.

## Weight without constant noise

Separate a purposeful adjustment from idle jitter. A body shift can lead into a prop adjustment; a held pose can retain clear support; a released arm can perform a secondary gesture. Giving every joint a separate oscillating curve produces movement without a readable reason. Use fewer, stronger changes whose purpose is identifiable in a plain silhouette pass.

Check the prop in world space as well as in the selected camera. A grip may appear stable in a close view while its contact point travels through the arm from the side. Conversely, a deliberate screen-space cheat may be acceptable for a bounded shot if it is documented and never exposed elsewhere. A reusable gameplay animation requires a stronger multiview contract than a single-camera cinematic insert.

## Review exercise

Create three future blocking candidates: one with a stable primary grip, one with a drifting secondary contact, and one with a sudden unsupported prop transfer. Ask the reviewer to identify the contact failure and name the earliest beat where it appears. Require a side view and a return-to-gameplay view before accepting a correction. Then review actual playback for abrupt velocity changes that still images cannot reveal.

Keep animation-tool choice separate from the principle. Eclipse remains the primary authoring tool, with Blender used only where its role is justified and available. This note establishes neither an Eclipse command sequence nor a successful transfer. The reference is evidence for acting and contact questions, not permission to change the live moveset, locomotion or character model.

Related: [Character direction packet](37%20A%20compact%20character%20direction%20packet%20for%20Claude.md), [Prop and body review prompt](41%20A%20prop-body-camera%20review%20packet%20for%20Claude.md), [Model pivots](../../../05%20Models%20and%20Materials/Studio%20Mastery/Modeling%20and%20Reference%20Accuracy/04%20Import%20pivots%20are%20part%20of%20the%20model%20contract.md).
