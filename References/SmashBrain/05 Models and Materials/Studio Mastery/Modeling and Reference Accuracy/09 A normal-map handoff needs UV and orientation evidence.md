---
title: A normal-map handoff needs UV and orientation evidence
tags: [modeling, normals, uv, handoff, reference]
date: 2026-10-25
---
# A normal-map handoff needs UV and orientation evidence

## Keep the destination contract explicit

Roblox's current PBR guide states that normal maps alter apparent surface direction and that the supported convention is OpenGL tangent space. It also warns that UV seams and differences between authoring and Studio rendering can matter. [Primary PBR guide](https://create.roblox.com/docs/art/modeling/surface-appearance). These facts do not establish that any particular Blender export or imported asset is correct. The following is an original handoff and review plan; no new destination import was performed in this session.

The source package should include the physical mesh, its UVs, the normal image, the intended interpretation and a small set of diagnostic views. The image alone cannot explain which surface directions its channels refer to. A handoff that includes only a pretty shaded screenshot loses the information needed to distinguish an inverted channel from a changed light or a misplaced seam.

## Use an asymmetric witness

Create a small physical panel with an unmistakable orientation cue, such as a clipped upper-right corner. Place a directional raised or recessed feature in its texture. Save front and oblique views under two light directions. The clipped corner makes accidental image rotation easier to detect. Label the expected raised side and the coordinate orientation. This proposed witness has not been rendered here; the [existing neutral-map experiment](MaterialLab006/README.md) covers only a constant texture.

An entirely symmetric circular dent can be a weak diagnostic because some rotations remain visually plausible. A smooth plane with a uniform normal color is useful for interpretation, but cannot establish correct UV orientation across a complex object. Choose a witness whose wrong states visibly disagree with the declared intent. This is how a test earns diagnostic value rather than merely adding a green checkmark.

## Separate three changes

First, verify the image and its interpretation before touching channels. Second, verify placement and UV orientation before rebaking. Third, verify the actual exported and imported mesh before deciding that the destination renderer is at fault. A green-channel flip is a hypothesis for a convention mismatch, not a universal repair button. Applying it to a correct map creates a new error. The appropriate evidence is a controlled comparison with known raised and recessed directions.

Check seams at the intended view distance and under grazing illumination. Save an untextured comparison so the reviewer can see whether a visible line exists in the geometry or only in the normal response. If the defect is limited to a particular island boundary, mark that region in the review packet. Do not globally blur the map to hide a local problem without recording the loss of useful detail elsewhere.

## What Claude should deliver

The handoff report should identify the mesh revision, normal image hash, UV layer, declared normal convention, source material interpretation and export route. It should contain one neutral control, one orientation witness and at least one representative asset close-up. The conclusion must separate observed source behavior from untested destination behavior. If imported appearance differs, compare the same camera, light direction and roughness before blaming the map.

For R6 costume pieces, inspect shoulder and hip clearances while preserving rigid body proportions. The purpose is to keep physical attachments from hiding the joint's readable motion; it is not permission to add knees or change approved locomotion. Hair remains catalog UGC under current owner rules. Energy streaks and auras remain in the nonmesh effects workflow except explicitly allowed construct cases.

## Failure criteria

A package fails review if it cannot identify its UV map, supplies a normal image without orientation evidence, claims cross-engine equality from one Blender render, or fixes every mismatch by arbitrary channel inversion. A pass is narrower: the package documents a reproducible source state and a clear next comparison. Destination correctness requires destination evidence. A higher polygon count or larger texture does not answer this particular question.

Related: [Neutral normal witness](07%20Neutral%20normal%20maps%20can%20become%20false%20surface%20direction.md), [Import pivots](04%20Import%20pivots%20are%20part%20of%20the%20model%20contract.md), [Rigid costume silhouette](05%20Rigid%20R6%20costume%20detail%20without%20silhouette%20debt.md).
