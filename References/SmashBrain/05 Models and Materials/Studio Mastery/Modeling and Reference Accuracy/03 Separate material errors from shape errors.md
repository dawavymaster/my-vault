---
title: Separate material errors from shape errors
tags: [research, blender, materials, pbr, modeling]
date: 2026-10-25
---
# Separate material errors from shape errors

## Primary source anchor

Roblox's current PBR guide separates surface maps from mesh geometry and advises checking materials in varied lighting. It documents OpenGL tangent-space normal maps and notes that appearance can differ between authoring software and Studio. The page now lists emissive maps alongside color, normal, roughness and metalness; actual feature availability still needs a destination check. [PBR textures](https://create.roblox.com/docs/art/modeling/surface-appearance).

This source does not authorize changing project materials, enabling beta features or replacing nonmesh VFX with glowing meshes. Physical costume and prop materials remain a separate category from spatial effects. The study below is an original review design, not a newly tested shader pipeline.

## Why a beautiful render can mislead

A rounded highlight can make a flat surface seem curved. A dark edge can make a thick form seem thin. A baked shadow can suggest a recess that does not exist. Consequently, a reference-matching task should not begin with full beauty shading as its only evidence. Use distinct passes to isolate silhouette, broad form, surface response and final art direction. Each pass answers a different question.

First compare a silhouette at the intended camera. Then inspect neutral shading with a light arrangement that reveals the disputed form. Finally inspect the selected material under the intended scene lighting and an alternate useful condition. If the silhouette is correct but the object seems inflated under the final light, inspect bevel size and roughness before changing its overall width. If the silhouette is wrong, adding finer normal detail cannot repair it.

## Detail hierarchy at game distance

Classify details by their job. A helmet's outer contour communicates identity at a distance. A broad painted stripe may separate teams or costume regions. A shallow seam may become visible only in a close cinematic. Micro-scratches may disappear entirely at ordinary play distance. Spend authoring and texture budget according to those jobs, then verify the result at the actual display size.

Do not make every surface equally noisy to signal quality. A coherent polished plate beside a rough fabric region can communicate more than random wear everywhere. Wear should have a visual cause: exposed edges, repeated contact or a specific history. For a fictional costume, that cause may be stylized, but it should still be internally consistent. Avoid letting tiny bright flecks compete with the eyes, emblem, grip or weapon edge.

Texture resolution is not the same as legibility. A large image can contain indistinct values, excessive detail or inconsistent scale. Compare neighboring assets at a shared camera distance. A broad fabric weave next to microscopic concrete grain can make the scene feel assembled from unrelated scales even when both textures are individually sharp. Adjust the representation to the intended use rather than selecting the largest files available.

## Destination review

Record the source texture files, color-space decisions where applicable, intended channels and destination assignments. A correct source render does not prove those assignments survived export. Check the actual imported physical asset in a later authorized test with a known light, neutral background and labeled material variants. Preserve the exact source/export versions so a rendering difference can be traced.

An emissive accent should be judged by what it helps the player read. If it turns the whole costume into a flat luminous block, it has reduced form information. If a material works only in one dramatic dark scene, test a bright arena and a low-quality setting before calling it robust. This session did not measure GPU cost or live rendering compatibility, so no performance threshold is asserted.

## Focused prompt

Diagnose the mismatch as silhouette, broad form, surface response, texture scale or lighting. Show the smallest set of comparisons that separates those causes. Correct one cause at a time and keep accepted features fixed. Deliver an intended-distance image, a close inspection and a destination check with clear untested limits. Do not use a beauty render as the sole proof of model quality.

Related: [Index](INDEX.md), [Hidden-depth experiment](01%20A%20perfect%20front%20silhouette%20can%20hide%20a%20broken%20model.md), [Physical costume contract](05%20Rigid%20R6%20costume%20detail%20without%20silhouette%20debt.md)
