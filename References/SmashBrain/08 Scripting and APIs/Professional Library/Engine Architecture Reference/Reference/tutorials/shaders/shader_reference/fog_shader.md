---
title: "Godot 4.7 - Fog shaders"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "shaders"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/shaders/shader_reference/fog_shader.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/shaders/shader_reference/fog_shader.rst) · [Unmodified local source](../../../../Source%20Files/tutorials/shaders/shader_reference/fog_shader.rst) · [CC-BY-3.0 license](../../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Fog shaders


Fog shaders are used to define how fog is added to (or subtracted from) a scene in
a given area. Fog shaders are always used together with
one processing function, the `fog()` function.

The resolution of the fog shaders depends on the resolution of the
volumetric fog froxel grid. Accordingly, the level of detail that a fog shader
can add depends on how close the [FogVolume](../../../classes/class_fogvolume.md) is to the
camera.

Fog shaders are a special form of compute shader that is called once for
every froxel that is touched by an axis-aligned bounding box of the associated
touch a given [FogVolume](../../../classes/class_fogvolume.md) will still be used.


## Built-ins


Values marked as `in` are read-only. Values marked as `out` can optionally
be written to and will not necessarily contain sensible values. Samplers cannot
be written to so they are not marked.


## Global built-ins


Global built-ins are available everywhere, including in custom functions.


```text
+-----------------------------------+-------------------------------------------------------------------------------------------------+
| Built-in                          | Description                                                                                     |
+===================================+=================================================================================================+
| in float **TIME**                 | Global time since the engine has started, in seconds. It repeats after every ``3,600``          |
|                                   | seconds (which can be changed with the                                                          |
|                                   | :ref:`rollover<class_ProjectSettings_property_rendering/limits/time/time_rollover_secs>`        |
|                                   | setting). It's affected by                                                                      |
|                                   | :ref:`time_scale<class_Engine_property_time_scale>` but not by pausing. If you need a           |
|                                   | ``TIME`` variable that is not affected by time scale, add your own                              |
|                                   | :ref:`global shader uniform<doc_shading_language_global_uniforms>` and update it each           |
|                                   | frame.                                                                                          |
+-----------------------------------+-------------------------------------------------------------------------------------------------+
| in float **PI**                   | A ``PI`` constant (``3.141592``).                                                               |
|                                   | The ratio of a circle's circumference to its diameter and the number of radians in a half turn. |
+-----------------------------------+-------------------------------------------------------------------------------------------------+
| in float **TAU**                  | A ``TAU`` constant (``6.283185``).                                                              |
|                                   | Equivalent to ``PI * 2`` and the number of radians in a full turn.                              |
+-----------------------------------+-------------------------------------------------------------------------------------------------+
| in float **E**                    | An ``E`` constant (``2.718281``).                                                               |
|                                   | Euler's number, the base of the natural logarithm.                                              |
+-----------------------------------+-------------------------------------------------------------------------------------------------+
```



## Fog built-ins


All of the output values of fog volumes overlap one another. This allows
be drawn at once.


```text
+-------------------------------+-------------------------------------------------------------------------------------------------+
| Built-in                      | Description                                                                                     |
+===============================+=================================================================================================+
| in vec3 **WORLD_POSITION**    | Position of current froxel cell in world space.                                                 |
+-------------------------------+-------------------------------------------------------------------------------------------------+
| in vec3 **OBJECT_POSITION**   | Position of the center of the current :ref:`FogVolume <class_FogVolume>` in world space.        |
+-------------------------------+-------------------------------------------------------------------------------------------------+
| in vec3 **UVW**               | 3-dimensional UV, used to map a 3D texture to the current :ref:`FogVolume <class_FogVolume>`.   |
+-------------------------------+-------------------------------------------------------------------------------------------------+
| in vec3 **SIZE**              | Size of the current :ref:`FogVolume <class_FogVolume>` when its                                 |
|                               | :ref:`shape<class_FogVolume_property_shape>` has a size.                                        |
+-------------------------------+-------------------------------------------------------------------------------------------------+
| in vec3 **SDF**               | Signed distance field to the surface of the :ref:`FogVolume <class_FogVolume>`. Negative if     |
|                               | inside volume, positive otherwise.                                                              |
+-------------------------------+-------------------------------------------------------------------------------------------------+
| out vec3 **ALBEDO**           | Output base color value, interacts with light to produce final color. Only written to fog       |
|                               | volume if used.                                                                                 |
+-------------------------------+-------------------------------------------------------------------------------------------------+
| out float **DENSITY**         | Output density value. Can be negative to allow subtracting one volume from another. Density     |
|                               | must be used for fog shader to write anything at all.                                           |
+-------------------------------+-------------------------------------------------------------------------------------------------+
| out vec3 **EMISSION**         | Output emission color value, added to color during light pass to produce final color. Only      |
|                               | written to fog volume if used.                                                                  |
+-------------------------------+-------------------------------------------------------------------------------------------------+
```

Related: [Shaders hub](../../../../Topic%20Hubs/Shaders.md) · [Library index](../../../../INDEX.md) · [FogVolume](../../../classes/class_fogvolume.md) · [ProjectSettings](../../../classes/class_projectsettings.md) · [Engine](../../../classes/class_engine.md) · [Shading language](shading_language.md)
