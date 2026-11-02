---
title: "02 Color textures versus numerical material maps"
tags: ["smash", "graphics-production", "claude-execution"]
date: 2026-10-24
type: original-production-study
---

# 02 Color textures versus numerical material maps

**Evidence status:** Original production synthesis. Linked primary passages inform the distinction being discussed; proposed tests were not executed. No live game, model, animation, profiler or audio changes are claimed.

Primary references: [Materials](../glTF/Materials.md), [Texture Data](../glTF/Texture%20Data.md), [glTexImage2D](../OpenGL/glTexImage2D.md).

The glTF material source distinguishes color encoding from numerical material channels. Its metallic-roughness texture stores roughness in green and metalness in blue with linear encoding, while base-color texture RGB uses sRGB encoding. That is a precise interchange rule, not a universal rule for every engine's texture slots. The original production task is to preserve each map's meaning across tools.

Create a material-channel sheet with columns for semantic purpose, source image, channel packing, intended transfer function and destination slot. Label base color, opacity, normal, roughness, metalness and occlusion independently. Do not classify a file only by whether it looks colorful or gray. A gray image may encode a physical parameter, an artistic mask or a color value.

Test with a simple reference material before a complete character. Use a small set of distinguishable roughness regions and a clearly separated metal/non-metal region. Check whether the destination preserves the intended ordering and boundaries. Avoid correcting a data-map interpretation error by repainting every texture; that embeds a pipeline mistake in the asset.

For Iron Man, distinguish painted armor, exposed metal and emissive components. A bright red painted surface should not automatically receive the same metalness as an exposed metallic edge. Likewise, raising emission is not a substitute for preserving the armor's form under ordinary lighting. Compare the asset under a neutral inspection setup and its intended cinematic setup, keeping exposure and camera positions documented.

A suspicious result needs a targeted diagnosis. If rough surfaces become unusually smooth, inspect channel assignment and interpretation before changing the model. If color becomes washed out across every asset, inspect the shared color-management path. If only one material fails, inspect its own factors, textures and export representation.

Claude's review should show the channel sheet, one controlled comparison and the specific boundary where appearance changed. Acceptance means a repeatable mapping that preserves intended distinctions. It does not mean matching one screenshot by arbitrary compensation, and it does not establish that Roblox exposes the same lower-level texture format controls as OpenGL.

Related: [05 Texture sampling at production distances](05%20Texture%20sampling%20at%20production%20distances.md), [06 Material identity across lights and exposure](06%20Material%20identity%20across%20lights%20and%20exposure.md), [15 Model texture memory and LOD as separate budgets](15%20Model%20texture%20memory%20and%20LOD%20as%20separate%20budgets.md), [Study index](INDEX.md).
