---
title: "Godot 4.7 - WorldEnvironment"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_worldenvironment.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_worldenvironment.rst) · [Unmodified local source](../../Source%20Files/classes/class_worldenvironment.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# WorldEnvironment


**Inherits:** [Node](class_node.md) **<** [Object](class_object.md)

Default environment properties for the entire scene (post-processing effects, lighting and background settings).



## Description


The **WorldEnvironment** node is used to configure the default [Environment](class_environment.md) for the scene.

The parameters defined in the **WorldEnvironment** can be overridden by an [Environment](class_environment.md) node set on the current [Camera3D](class_camera3d.md). Additionally, only one **WorldEnvironment** may be instantiated in a given scene at a time.

The **WorldEnvironment** allows the user to specify default lighting parameters (e.g. ambient lighting), various post-processing effects (e.g. SSAO, DOF, Tonemapping), and how to draw the background (e.g. solid color, skybox). Usually, these are added in order to improve the realism/color balance of the scene.



## Tutorials


- [Environment and post-processing](../tutorials/3d/environment_and_post_processing.md)

- [3D Material Testers Demo](https://godotengine.org/asset-library/asset/2742)

- [Third Person Shooter (TPS) Demo](https://godotengine.org/asset-library/asset/2710)



## Properties




```text
+-------------------------------------------------+-----------------------------------------------------------------------------+
| :ref:`CameraAttributes<class_CameraAttributes>` | :ref:`camera_attributes<class_WorldEnvironment_property_camera_attributes>` |
+-------------------------------------------------+-----------------------------------------------------------------------------+
| :ref:`Compositor<class_Compositor>`             | :ref:`compositor<class_WorldEnvironment_property_compositor>`               |
+-------------------------------------------------+-----------------------------------------------------------------------------+
| :ref:`Environment<class_Environment>`           | :ref:`environment<class_WorldEnvironment_property_environment>`             |
+-------------------------------------------------+-----------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_camera_attributes**\ (\ value\: [CameraAttributes](class_cameraattributes.md)\ )
- [CameraAttributes](class_cameraattributes.md) **get_camera_attributes**\ (\ )

The default [CameraAttributes](class_cameraattributes.md) resource to use if none set on the [Camera3D](class_camera3d.md).


----





- |void| **set_compositor**\ (\ value\: [Compositor](https://docs.godotengine.org/en/4.7/classes/class_compositor.html)\ )
- [Compositor](https://docs.godotengine.org/en/4.7/classes/class_compositor.html) **get_compositor**\ (\ )

The default [Compositor](https://docs.godotengine.org/en/4.7/classes/class_compositor.html) resource to use if none set on the [Camera3D](class_camera3d.md).


----





- |void| **set_environment**\ (\ value\: [Environment](class_environment.md)\ )
- [Environment](class_environment.md) **get_environment**\ (\ )

The [Environment](class_environment.md) resource used by this **WorldEnvironment**, defining the default properties.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Node](class_node.md) · [Object](class_object.md) · [Environment](class_environment.md) · [Camera3D](class_camera3d.md) · [CameraAttributes](class_cameraattributes.md) · [Environment and post-processing](../tutorials/3d/environment_and_post_processing.md)
