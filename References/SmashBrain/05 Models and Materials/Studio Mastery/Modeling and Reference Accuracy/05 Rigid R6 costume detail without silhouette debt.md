---
title: Rigid R6 costume detail without silhouette debt
tags: [modeling, R6, character, silhouette]
date: 2026-10-25
---
# Rigid R6 costume detail without silhouette debt

## Scope and evidence

This is an original modeling review exercise grounded in the owner's current R6 rules. The [Roblox avatar body specifications](https://create.roblox.com/docs/avatar/character-bodies/specifications) page read during this session concerns standard and advanced avatar body requirements, including R15 structures. It is not authority to convert this game's rigid R6 bodies. No costume was changed or tested in the live game.

Current owner constraints matter more than a generic realism target: retain the approved blocky body, use real catalog or UGC hair, and keep physical costume modeling distinct from restrictions on mesh-based spatial effects. A highly detailed body replacement that violates those constraints is an incorrect deliverable even if its rendering looks expensive.

## Identify the information the costume must carry

Begin with a three-item identity statement: which silhouette feature identifies the character, which value or color grouping supports that identity, and which physical detail must remain visible during the intended action. Do not choose every seam as essential. A player reading a moving figure at combat distance has different information needs from someone inspecting a turntable.

Preserve negative spaces around the arms and between the legs. Large shoulder ornaments or excessive torso accessories can erase the distinction between a guard, a reach and a recovery. This is silhouette debt: detail that appears to increase quality in a still image while making future animation harder to read. The debt becomes visible when the model is rendered in a flat color, because texture no longer tells the viewer where one body part ends.

For rigid R6, examine costume pieces through the actual available joint rotations. There is no elbow or knee deformation to rescue a poorly placed cuff or bulky thigh plate. If a piece clips during a required pose, first examine its placement and clearance. Do not invent new limb joints or quietly stretch the body to hide the problem. An attachment may need a narrower shape, a different offset, or a consciously limited range that is compatible with the move's direction.

## Four review views with different jobs

The front view checks identity and left-right proportion. The side view checks thickness, face projection and whether a torso ornament would intersect an arm. The three-quarter view checks whether the two sets of evidence agree in volume. A gameplay-distance view checks whether essential identity survives scale reduction. None replaces the others; the [synthetic depth experiment](01%20A%20perfect%20front%20silhouette%20can%20hide%20a%20broken%20model.md) demonstrates why front agreement is insufficient.

Add a pose set chosen by the character's actions. A claw fighter needs an arms-forward read; a hammer user needs an overhead silhouette; a web-swinging character needs a long reaching line. Those are candidate review poses, not claims that every named character performs them in the current game. Verify the actual requested move before constructing the final pose packet.

Review physical details under neutral lighting first. A bright rim and dark background can conceal intersections just as effectively as they can dramatize a silhouette. After neutral acceptance, evaluate the dramatic lighting separately. Keep failures from one pass visible in the handoff; do not combine scores until a bright render masks the weak category.

## Claude modeling prompt

Read the current character note and owner rules. Name the character's three essential visual identifiers and map each to a specific reference. Preserve the approved R6 body and catalog hair. Build only physical details appropriate to this scope. Produce front, side, three-quarter and gameplay-distance views under fixed cameras, then a pose clearance sheet. Identify which contours changed and which details disappeared at play distance. If an identity feature exists only in a texture close-up, propose a restrained silhouette or value adjustment rather than adding random geometry. Report source uncertainty explicitly.

The success criterion is a character that remains recognizable and animatable under the approved constraints. There is no universal triangle count or automatic similarity score in this exercise. Geometry cost, draw cost and practical readability must be measured in the eventual destination, which remains untested here.

Related: [Modeling track](INDEX.md), [Material and shape diagnosis](03%20Separate%20material%20errors%20from%20shape%20errors.md), [Import contract](04%20Import%20pivots%20are%20part%20of%20the%20model%20contract.md)
