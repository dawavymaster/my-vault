---
title: "Beam endpoint axes and trail history"
date: 2026-10-25
tags: [smashbrain, engineering, beams, trails, spatial-vfx]
review_state: primary-source-reading-and-original-synthesis
runtime_tested: false
---

# Beam endpoint axes and trail history

## Evidence and question

A beam's endpoints are in the right places but its curve bends backward. Roblox's beam guide defines its cubic control points using the first attachment's positive X axis and the second attachment's negative X axis. Camera-facing beams and trails are still projections placed in three-dimensional space. Trail.Clear removes existing segments, while preventing new segments requires disabling emission as well. Sources: [Beams](https://create.roblox.com/docs/effects/beams), [Beam.FaceCamera](https://create.roblox.com/docs/reference/engine/classes/Beam#FaceCamera), [Trail](https://create.roblox.com/docs/reference/engine/classes/Trail), reviewed 2026-10-25.

## Original production reasoning

Review endpoint position, endpoint basis and curve distance as separate variables. An endpoint-only screenshot proves little about a curved beam. A reparented attachment can preserve its position while changing its axis, which changes the path between endpoints. For a whip-like or electric arc effect, that can reverse the intended energy flow even though the first and last points appear correct.

Use a four-point sketch alongside the authoring view. Mark start, first tangent control, second tangent control and end. Draw the attachment axes visibly in the diagnostic representation and record their local/world convention. If the path is wrong, compare those points before changing texture speed or segment count. More segments can smooth a wrong curve without correcting its direction.

FaceCamera is an artistic choice with consequences. It can help a ribbon remain visible, but it does not give the ribbon true solid volume. A side view can reveal whether the intended effect needs additional spatially placed layers or a different directional construction. Preserve the nonmesh requirement; a disappointing side view is a reason to refine the spatial design, not automatically replace it with a glowing mesh tube.

## Trail history is a different contract

A trail contains history between earlier attachment positions. Teleporting or reusing its owner can create an unwanted connection between old and new locations if that history is retained. Moving the current endpoints alone does not describe the entire visible trail. The production question is whether a discontinuity should leave a deliberate streak, end the current trail, or begin a fresh one.

For an ordinary dash, a continuous wake may be appropriate. For a cutscene camera reset, respawn or pooled effect reassignment, a bridge across the scene is usually an unintended artifact to investigate. Define the history boundary explicitly. A proposed reset sequence should stop new segments, remove or allow existing segments according to the authored tail, reposition the owner and restart only under the new activation's ownership. The exact order must be verified against the actual runtime rather than assumed from these conceptual steps.

## Concrete fixture and acceptance

Use two endpoint poses with unequal tangent lengths and a non-symmetric curve. Test parent rotation, swapped endpoint assignment and a change in the second attachment's axis. Expected results should be drawn or calculated before playback. For a trail, add a continuous movement interval followed by one explicit discontinuity. Capture both the directed view and an oblique view that exposes the old segment history.

Failure signatures include an arc curling behind the hand, a trail joining two unrelated actors, an effect disappearing when the camera turns edge-on, and a supposedly cleared trail immediately returning because new segments remain enabled. Acceptance requires correct path direction, intentional history behavior and readable depth from the relevant viewpoints. Do not claim success solely because both endpoint positions match.

Export review should retain attachment references as identities, not only names. Duplicate names can accidentally bind a beam to a different hand or target. Check the exact destination objects and their ancestry after export in a later authorized test. This session inspected source documentation; it did not create a beam, clear a live trail or validate plugin export.

## Claude task prompt

“For this beam, compare endpoint positions, endpoint axes and tangent control points before changing appearance. For this trail, define the history boundary across teleports, interruption and reuse. Review front and oblique motion. Preserve nonmesh construction and fix incorrect references or history ownership before adding more visual layers.”

Related: [Orientation contracts](EP13%20Effect%20orientation%20needs%20two%20coordinate%20contracts.md), [Effect export contract](EP16%20Forge%20export%20identity%20and%20runtime%20capabilities.md), [Asynchronous completion](EP17%20Effect%20completion%20is%20not%20successful%20completion.md), [Index](INDEX.md)
