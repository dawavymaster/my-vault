---
title: "Sacrifice - making a helping grip readable before the body rises"
tags: [research, cinematography, animation, acting, sampled-evidence]
date: 2026-10-16
status: research-proposal
source: https://www.youtube.com/watch?v=Nzq9epS2b1A
implementation-tested: false
---

# Sacrifice - making a helping grip readable before the body rises

Related: [Performance cinematography studies](INDEX.md)

## Evidence boundary

Primary visual source: [official original Sacrifice cinematic](https://www.youtube.com/watch?v=Nzq9epS2b1A), published by swtheoldrepublic on June 15, 2015. Source identity and broad context were checked against the [official SWTOR catalog](https://www.swtor.com/info/media/trailers/%E2%80%98sacrifice%E2%80%99-cinematic-trailer-4k-ultra-hd); that page describes a later rerelease, which was not downloaded. The [official Brothers story](https://www.swtor.com/info/news/blog/20150728) was read for limited character context, not substituted for footage inspection. Review uses contact sheets and selected standalone 1280-pixel-wide extractions. No continuous viewing, audio review, full-source-resolution inspection, or tested implementation is claimed. Exact requested seeks and decoded presentation timestamps are recorded in [the evidence manifest](Evidence/manifest.json).

[38.750s](Frames/00038.750s.jpg) · [39.000s](Frames/00039.000s.jpg) · [39.250s](Frames/00039.250s.jpg) · [39.500s](Frames/00039.500s.jpg) · [40.750s](Frames/00040.750s.jpg) · [41.250s](Frames/00041.250s.jpg)

<!-- ORIGINAL_BODY_START -->
The childhood assistance sequence makes a small contact event unusually legible. At 38.750 the boy in light clothing is low to the ground and an arm in a dark sleeve enters from the right. At 39.000 he looks toward the offered arm. The view changes to the hands at 39.250: the palms are approaching the opposite wrists rather than forming a conventional palm-to-palm handshake. At 39.500 both hands visibly wrap around the other forearm. Across the following samples through 40.750, the grip remains the main subject. At 41.250 the light-clothed boy is upright beside the dark-clothed boy. The sequence establishes offer, acceptance, mutual grasp, and a changed body level.

The hand insert is useful because it tells the viewer what kind of connection supports the next action. Fingers curl around a sleeve and a wrist; the contrasting light and dark clothing preserves ownership. A generic pair of overlapping fists would convey less. The supporting action can be read as cooperation because both participants contribute to the grasp. This is a visual interpretation of the inspected poses, not a force measurement. The camera does not continuously show both feet during the rise, so the images cannot certify the exact distribution of weight or the source animation’s contact constraints.

For an original SMASH cutscene, a helping or bracing interaction should have a defined contact geometry before the body movement is polished. Decide whether the hand holds a wrist, palm, shoulder, forearm, or costume feature. Give that decision visible consequences for finger shape, thumb position, elbow direction, and the distance between the torsos. The animation should not treat every social interaction as the same hand target. A forearm grasp offers a different silhouette and range of movement from fingertips touching, and the camera should expose the distinction that matters to the action.

Build the interaction with two simple proxy bodies and explicit surface landmarks. Identify which hand closes first and when the second participant responds. Then establish the moment at which the supported body can begin changing level. This proposed order is a production aid, not a reconstruction of the trailer’s rig. Keep the contact readable in a neutral lighting pass before refining cloth, skin, or reflected highlights. If the hands only appear connected under bloom or motion blur, the connection has not yet been demonstrated. The local support lab’s surface-witness test is relevant to that diagnosis, although its sphere-to-plane experiment does not solve a full finger grasp.

The main failure case is an attractive close-up that hides an impossible reach in the wider action. Verify the same interaction from a diagnostic side view, with the shoulders and elbows visible, then return to the intended cinematic camera. Check the frames immediately before closure, during the hold, and during separation. A partner’s rising body should not pull the gripping wrist through the other forearm. If an inverse-kinematics adjustment is proposed, it still needs a separate test for joint limits and hand penetration. This note offers a review procedure rather than claiming an engine implementation.

The beat also supplies an economical character statement. The offered hand, the recipient’s look, and the mutually closed grip give the assistance a social meaning before a face close-up explains it further. A short arena introduction can use that economy when allies coordinate or a hero steadies a civilian. Keep the action consistent with the approved character role; the reference does not establish a new SMASH relationship or revive mechanic. Existing locomotion and UI remain unchanged. If a paired action denies a player control, including a forced rise or restraint, keep it within an approved G sequence instead of silently adding the behavior to an ordinary interaction.
<!-- ORIGINAL_BODY_END -->

## Connections and evidence

- [Sacrifice - staggering attention between characters inside one composition](Sacrifice%20-%20staggering%20attention%20between%20characters%20inside%20one%20composition.md): continues from physical assistance into the two boys’ different attention targets.
- [Sacrifice - repeating a hand gesture with a changed outcome](Sacrifice%20-%20repeating%20a%20hand%20gesture%20with%20a%20changed%20outcome.md): compares the established helping grip with its later changed outcome.
- [Contact witnesses belong on surfaces rather than object centers](../../../02%20R6%20Animation/Cinematic%20Atlas/Support%20and%20contact%20lab/Contact%20witnesses%20belong%20on%20surfaces%20rather%20than%20object%20centers.md): provides the offline distinction between visible surface contact and misleading transform-center agreement.
- [Saved official video](Media/Nzq9epS2b1A.mp4) · [source metadata](Media/Nzq9epS2b1A.info.json)
