---
title: "Blender operators — render"
date: 2026-10-17
tags: [index, blender-operators]
evidence: imported-unreviewed
implementation: false
---

# render operators

Related: [Operator archive](../INDEX.md) · [Method and limitations](../METHOD.md)

These are registered names grouped by their actual `bpy.ops` namespace. Namespace membership does not establish required editor context or permission to execute.

## Documented operation cards

| Call | Installed description |
| --- | --- |
| [bpy.ops.render.color_management_white_balance_preset_add](../Operators/render/color_management_white_balance_preset_add.md) | Add or remove a white balance preset |
| [bpy.ops.render.cycles_integrator_preset_add](../Operators/render/cycles_integrator_preset_add.md) | Add an Integrator Preset |
| [bpy.ops.render.cycles_performance_preset_add](../Operators/render/cycles_performance_preset_add.md) | Add an Performance Preset |
| [bpy.ops.render.cycles_sampling_preset_add](../Operators/render/cycles_sampling_preset_add.md) | Add a Sampling Preset |
| [bpy.ops.render.cycles_viewport_sampling_preset_add](../Operators/render/cycles_viewport_sampling_preset_add.md) | Add a Viewport Sampling Preset |
| [bpy.ops.render.eevee_raytracing_preset_add](../Operators/render/eevee_raytracing_preset_add.md) | Add or remove an EEVEE ray-tracing preset |
| [bpy.ops.render.opengl](../Operators/render/opengl.md) | Take a snapshot of the active viewport |
| [bpy.ops.render.play_rendered_anim](../Operators/render/play_rendered_anim.md) | Play back rendered frames/movies using an external player |
| [bpy.ops.render.preset_add](../Operators/render/preset_add.md) | Add or remove a Render Preset |
| [bpy.ops.render.render](../Operators/render/render.md) | Render active scene |
| [bpy.ops.render.view_cancel](../Operators/render/view_cancel.md) | Cancel show render view |
| [bpy.ops.render.view_show](../Operators/render/view_show.md) | Toggle show render view |

## Sparse or excluded operations

These genuine names remain searchable here and in the raw snapshot; they did not receive standalone cards.

| Call | Description | Reason |
| --- | --- | --- |
| `bpy.ops.render.shutter_curve_preset` | Set shutter curve | Sparse description below four words and no parameter description at least four words; namespace row only. |
