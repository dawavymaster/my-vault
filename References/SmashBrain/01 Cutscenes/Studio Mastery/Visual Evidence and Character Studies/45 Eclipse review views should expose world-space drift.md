---
title: Eclipse review views should expose world-space drift
tags: [eclipse, camera, cinematics, diagnostic, animation]
date: 2026-10-26
---
# Eclipse review views should expose world-space drift

## Recorded tool evidence

Creator-tutorial samples around 187–320 seconds show a camera object, a separate preview pane, utilities and a pivot-edit display. The chapter list names camera preview, motion paths, onion skin and pivot editing. These observations establish recorded workflow locations; they do not test the installed plugin. [Tutorial](https://www.youtube.com/watch?v=kBKwmw2hcSk), [sample sheet](Media/Session011/eclipse-review-tools011.jpg).

## Original camera-review method

Use the cinematic view to judge the intended presentation and a stable diagnostic view to judge spatial relationships. A moving camera can keep an actor centered while hiding root displacement relative to the floor. A close crop can remove the support foot. A dramatic angle can make a miss resemble contact. These are reasons to add a diagnostic view, not reasons to reject expressive cameras.

For each critical beat, name the question that each view answers. The hero camera may establish the receiver's experience. The diagnostic view may establish whether a prop grip or pivot remains stable. The return view may establish whether the ending connects to gameplay. A view with no defined question can generate more screenshots without adding evidence.

## Apply the pivot fixture carefully

The two pivot versions share matching endpoints, so comparing only their opening and ending images misses the defect. Their intermediate images and evaluated marker data expose it. This suggests a useful future Eclipse review: inspect the same authored interval through a fixed camera with a visible ground reference, then through the intended cinematic camera.

The Blender fixture does not prove that Eclipse has the same defect or that its preview behaves identically. It supplies a controlled failure to carry through the review process. If the destination appears correct, compare evaluated positions before attributing the difference to camera perception or interpolation.

## Overlays are diagnostics with limits

A path display can reveal unexpected direction changes, but it matters which point the path represents. A root path is not a sole path when parent rotation changes the foot's world position. Similarly, onion-skin poses can reveal spacing or overlap without proving collision, contact pressure or smoothness at every intervening time.

Label the inspected point and reference frame in the handoff. If the tool only exposes a convenient proxy, state that limitation. Do not rename a root trajectory as a foot-contact test because it is easier to display. The most useful overlay is the one that answers the current question accurately.

## Protect the final direction

After repairing a spatial defect, return to the intended shot. A technically stable pivot can still produce stiff acting or an unhelpful composition. Verify that the correction preserves the intention, receiver relationship and visual hierarchy. Then review camera return and interruption behavior in the actual implementation when authorized.

Keep the current approved camera and locomotion systems distinct from a proposed diagnostic setup. This research did not add a camera controller, change controls or edit the live place. A temporary review view should not silently become a new gameplay camera.

## Completion evidence

Provide a matched set of diagnostic and intended views at the relevant events, plus continuous playback when it has actually been reviewed. Explain which defect each view exposes and what remains uncertain. The current tutorial samples and Blender selected renders are partial evidence; they do not establish continuous viewing, audio review, runtime correctness or a demonstrated improvement in Claude's authoring.

Related: [Pivot experiment](42%20Matching%20endpoints%20can%20hide%20a%20sliding%20pivot.md), [Foreground occlusion](../../../05%20Models%20and%20Materials/Studio%20Mastery/Modeling%20and%20Reference%20Accuracy/12%20Foreground%20detail%20can%20erase%20the%20pose%20being%20reviewed.md), [Selection contract](44%20Eclipse%20timeline%20operations%20need%20a%20selection%20contract.md).
