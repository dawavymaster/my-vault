---
title: "Naruto contact chains and clone staging"
tags: [research, animation, cinematography, production]
date: 2026-10-15
---

# Naruto contact chains and clone staging

Related: [Research index](../INDEX.md) · [Media index](../Media/INDEX.md)

## Reference and evidence boundary

Reference: [Crunchyroll — Naruto vs Sasuke The Final Battle](https://www.youtube.com/watch?v=qi2rByJed-E). The local video was already collected during the first session; this session adds its first documented visual inspection rather than a second download. See the [video](../Media/Tutorials/qi2rByJed-E.mp4), [overview](../Evidence/qi2rByJed-E-s7-overview-sheet.jpg), [31–47-second exchange](../Evidence/qi2rByJed-E-s7-close-exchange-sheet.jpg), and [99–106-second clone staging](../Evidence/qi2rByJed-E-s7-clone-spacing-sheet.jpg). Forty-eight extracted timestamps were inspected. This is sampled visual evidence, not continuous playback, audio analysis, or a review of an entire episode.

The upload metadata names Crunchyroll and dates the clip to 2021-07-25; its visible watermark agrees with that attribution. The orange-and-black blond character is Naruto, and the gray-clothed, black-haired opponent is Sasuke. Crunchyroll's public episode listing identifies The Final Battle as episode 476 and describes their confrontation. Only indexed listing text was consulted. [Episode context](https://www.crunchyroll.com/watch/GR2PW1Q8R/the-final-battle). This does not establish that every sampled image belongs to a particular episode boundary or that every detail transfers between manga, anime, and game versions.

## A held conflict before rapid exchanges

At 31–35.3 seconds, the sampled composition repeatedly shows the two fighters close together with bent arms raised between their faces. Sasuke occupies the left, Naruto the right. Their forearms form a compact barrier near the center, with water droplets scattered in front of a blue-gray environment. Naruto's headband ties extend behind his head, and the orange back of his jacket contributes a large, simple color region. The held arrangement makes their opposition legible before the sequence expands into wider movement.

The samples around 36.3 and 37.4 seconds isolate Naruto's face and forward arm; 38.5 and 39.5 seconds isolate Sasuke. These close views let facial intent replace some of the spatial information previously supplied by the two-person composition. At 40.6 seconds, the image becomes a much wider water-surface view with one figure inverted at the left and the other upright farther right. By 41.7 seconds, both bodies are nearer the center, with curved white accents and small water disturbance around them. This contrast between close confrontation and wide separation helps explain changed body relationships.

Sparse stills cannot prove the exact duration of each shot, the number of frames in a hit, or the complete path between these poses. They do demonstrate that the sequence does not rely on a single unchanging camera distance. The relevant lesson is to establish contact, show character intention, then restore enough space for the next physical action to make sense. Constant close-ups would hide displacement; constant wide shots would lose the tension in the eyes and hands.

## Hands are part of the choreography

At 42.7 seconds, Sasuke's raised leg and bent torso form a strong diagonal beside Naruto's more upright body. At 43.8–44.9 seconds, their torsos and arms overlap against a green rock wall. The view at 45.9 seconds crops tightly to forearms and fists. At 47 seconds, the hands form a more intricate arrangement, including extended fingers and intersecting wrists. These are useful contact studies because the relationship between the two performers changes through specific limb configurations, rather than through a generic impact cloud hiding all interaction.

For SMASH, a paired animation should identify the contact that carries each beat: wrist block, forearm check, shoulder deflection, or a clearly visible near miss. Do not animate two independent attack loops and expect their hands to meet after retargeting. Block both rigs in the same Blender scene with a shared scale reference, place the intended contact in camera, and check whether elbow and shoulder motion can support it. When exact finger articulation is unavailable on the final rig, simplify the gesture into a clear palm or forearm relationship instead of producing fused-looking hands.

This is production guidance, not evidence that the anime used a three-dimensional rig or any particular constraint system. A drawn pose may deliberately distort anatomy for a specific camera. A Roblox adaptation needs to preserve the intended silhouette while remaining plausible from the camera angles that will actually be used. Test the imported pose from the intended shot and an inspection angle; the latter catches limbs that appear correct only because they pass through a torso.

## Clone staging changes height and function

The 99–102.3-second samples first place tiny figures along the arm of a giant green stone statue. The statue's vertical finger shape and enormous shoulder establish scale while the combat remains a small event near its upper edge. Around 102.7 seconds, the presentation changes to a closer view over water with mountains and a dark cloud layer behind the fighters. Several Naruto copies surround Sasuke, with small bright cyan spheres near their hands.

Across 103.2–106 seconds, the copies occupy different heights and orientations. Some lean in from the sides, one is low near the center, another appears above the defender with a bent leg, and several present a back or side silhouette instead of all facing the camera. Sasuke remains identifiable through his contrasting gray costume and dark hair. The cyan energy balls mark separate attack origins, while the orange bodies provide a consistent group identity. The closer framing is busy, but the color contrast helps distinguish the defender from the surrounding copies.

The inference for choreography is to give each clone a job and a lane. One may establish the defender's attention, another cross behind, a third threaten from above, and another carry the next contact. These proposed roles are not a verified tactical explanation of every source pose. They are a way to avoid the common generated result in which identical clones stand in an evenly spaced circle and all execute the same animation at the same time. Variation should come from purposeful staging, not random animation offsets that accidentally create collisions.

## Background detail must preserve the action

The reference's green cliffs, stone statue, distant wooded slopes, gray clouds, and broad water plane create a strong setting. Large environmental shapes remain understandable even when foreground limbs overlap. Water is also a relatively quiet visual field compared with a dense city facade. For an adapted gorge set, prioritize the cliff silhouette, statue scale cue, water horizon, and a few depth layers before adding fine rock cracks, individual leaves, or countless particles. Background richness is most useful when it explains place and movement.

A camera path should avoid placing a clone's head directly against a high-contrast statue edge at the exact moment that the player must recognize it. Check the shot with effects disabled and at ordinary playback size. Use foreground debris only when it adds depth or motivates a transition; a constant shower of debris can conceal the very hand contacts this study is intended to improve. The source frames do not establish a suitable Roblox texture budget, polygon count, or mobile transparency cost.

## Respect the existing Naruto ultimate

Current project notes describe a 34-second Shadow Clone Spiral Onslaught, with its documented damage event at 21.5 seconds and specific gorge, clone, aerial, and return beats. This reference study does not replace that timing or authorize a new ability. Use it to evaluate the quality of existing contact poses, clone spacing, energy-source readability, and transitions. Historical duel statistics and arena statistics use different contexts and must not be merged. Old smoke and mesh counts are recorded implementation history, not measured current performance.

For a future authorized refinement, first compare the live director and animation assets against those notes. Preserve approved locomotion, UI, and G-only stun/knockdown. A cinematic pose, a hit spark, or a clone passing near a target must not silently become an additional damage or control event. Any larger redesign needs an explicit gameplay decision separate from visual polish.

## Acceptance questions

Can the main Naruto and target remain identifiable when three copies overlap? Does each visible contact have a credible limb relationship before the impact flash? Can the viewer explain how the fighters moved from a close block to the wider water composition? Are the energy spheres attached to intentional hand poses, with no visible drift after export? Can the return to the arena complete safely if a participant disappears? These are proposed review questions, not passed tests. A useful next validation would be a short paired-rig graybox capture with effects off, followed by a second capture with only essential energy and contact accents enabled.
