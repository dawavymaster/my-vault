---
title: "Godot 4.7 - GLTFCamera"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_gltfcamera.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_gltfcamera.rst) · [Unmodified local source](../../Source%20Files/classes/class_gltfcamera.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# GLTFCamera


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Represents a glTF camera.



## Description


Represents a camera as defined by the base glTF spec.



## Tutorials


- [Runtime file loading and saving](../tutorials/io/runtime_file_loading_and_saving.md)

- [glTF camera detailed specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html#reference-camera)

- [glTF camera spec and example file](https://github.com/KhronosGroup/glTF-Tutorials/blob/master/gltfTutorial/gltfTutorial_015_SimpleCameras.md)



## Properties




```text
+---------------------------+-----------------------------------------------------------+---------------+
| :ref:`float<class_float>` | :ref:`depth_far<class_GLTFCamera_property_depth_far>`     | ``4000.0``    |
+---------------------------+-----------------------------------------------------------+---------------+
| :ref:`float<class_float>` | :ref:`depth_near<class_GLTFCamera_property_depth_near>`   | ``0.05``      |
+---------------------------+-----------------------------------------------------------+---------------+
| :ref:`float<class_float>` | :ref:`fov<class_GLTFCamera_property_fov>`                 | ``1.3089969`` |
+---------------------------+-----------------------------------------------------------+---------------+
| :ref:`bool<class_bool>`   | :ref:`perspective<class_GLTFCamera_property_perspective>` | ``true``      |
+---------------------------+-----------------------------------------------------------+---------------+
| :ref:`float<class_float>` | :ref:`size_mag<class_GLTFCamera_property_size_mag>`       | ``0.5``       |
+---------------------------+-----------------------------------------------------------+---------------+
```




## Methods




```text
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------+
| :ref:`GLTFCamera<class_GLTFCamera>` | :ref:`from_dictionary<class_GLTFCamera_method_from_dictionary>`\ (\ dictionary\: :ref:`Dictionary<class_Dictionary>`\ ) |static| |
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------+
| :ref:`GLTFCamera<class_GLTFCamera>` | :ref:`from_node<class_GLTFCamera_method_from_node>`\ (\ camera_node\: :ref:`Camera3D<class_Camera3D>`\ ) |static|                |
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Dictionary<class_Dictionary>` | :ref:`to_dictionary<class_GLTFCamera_method_to_dictionary>`\ (\ ) |const|                                                        |
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Camera3D<class_Camera3D>`     | :ref:`to_node<class_GLTFCamera_method_to_node>`\ (\ ) |const|                                                                    |
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_depth_far**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_depth_far**\ (\ )

The distance to the far culling boundary for this camera relative to its local Z axis, in meters. This maps to glTF's `zfar` property.


----





- |void| **set_depth_near**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_depth_near**\ (\ )

The distance to the near culling boundary for this camera relative to its local Z axis, in meters. This maps to glTF's `znear` property.


----





- |void| **set_fov**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_fov**\ (\ )

The FOV of the camera. This class and glTF define the camera FOV in radians, while Godot uses degrees. This maps to glTF's `yfov` property. This value is only used for perspective cameras, when `perspective` is `true`.


----





- |void| **set_perspective**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_perspective**\ (\ )

If `true`, the camera is in perspective mode. Otherwise, the camera is in orthographic/orthogonal mode. This maps to glTF's camera `type` property. See [Camera3D.projection](class_camera3d.md) and the glTF spec for more information.


----





- |void| **set_size_mag**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_size_mag**\ (\ )

The size of the camera. This class and glTF define the camera size magnitude as a radius in meters, while Godot defines it as a diameter in meters. This maps to glTF's `ymag` property. This value is only used for orthographic/orthogonal cameras, when `perspective` is `false`.


----



## Method Descriptions





Creates a new GLTFCamera instance by parsing the given [Dictionary](class_dictionary.md).


----




Create a new GLTFCamera instance from the given Godot [Camera3D](class_camera3d.md) node.


----




Serializes this GLTFCamera instance into a [Dictionary](class_dictionary.md).


----




Converts this GLTFCamera instance into a Godot [Camera3D](class_camera3d.md) node.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [float](class_float.md) · [bool](class_bool.md) · [Dictionary](class_dictionary.md) · [Camera3D](class_camera3d.md) · [Runtime file loading and saving](../tutorials/io/runtime_file_loading_and_saving.md)
