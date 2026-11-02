---
title: "Camera Info Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/input/scene/camera_info.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/scene/camera_info.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/scene/camera_info.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Camera Info
Reference anchor: `bpy.types.GeometryNodeCameraInfo`. ^rst-eae4ea26a512fb81

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/scene/camera_info.rst#L3).

# Camera Info Node

Section anchor. ^rst-058ec917f9964e0e

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeCameraInfo.webp).
> Figure option: :align: right
> Figure option: :alt: Camera Info node.
The *Camera Info* node outputs the information about the selected camera object.

It can be used to customize geometry based on the camera's parameters,
for example when building camera-based visual effects or aligning geometry with the camera view.

## Inputs

Section anchor. ^rst-eaf6780b0f39b54f

**Camera**
The camera object to retrieve information from.

To get the active camera, use the [Active Camera Node](active_camera.md).

## Outputs

Section anchor. ^rst-0bd61353978ea2af

**Projection Matrix**
A 4x4 matrix that represents the camera's projection transform, combining focal length,
sensor size, shift, and clipping range. Can be used to project 3D coordinates into screen space.

**Focal Length**
The focal length of the camera in millimeters. Affects field of view in perspective cameras.

**Sensor**
The physical size of the camera sensor in millimeters, as a 2D vector (X and Y dimensions).
This value is influenced by the sensor fit properties.

**Shift**
Horizontal and vertical shift of the camera view, expressed as a 2D vector.

**Clip Start**
The near clipping distance of the camera.

**Clip End**
The far clipping distance of the camera.

**Focus Distance**
The distance from the camera to the focus point, in Blender units.
Typically used for depth of field calculations.

**Is Orthographic**
A boolean output that is *true* when the camera is in orthographic mode, and *false* when in perspective mode.

**Orthographic Scale**
The orthographic scale used when the camera is set to orthographic mode.
Controls the size of the view area instead of using focal length.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/input/scene/camera_info.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/input/scene/camera_info.html)
