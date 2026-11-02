---
title: "Point Cloud Properties"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/point_cloud/properties.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/point_cloud/properties.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/point_cloud/properties.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Point Cloud Properties

Section anchor. ^rst-d998c59aa82b6424

## Type

Section anchor. ^rst-c7f8a7fa19d7369d

Representation type of the pointcloud. Options:

* Points - simple point cloud represented by points with position and radius.
* 3D Gaussian Splat - a point cloud that represents the original 3D Gaussian Splats technique.

**Warning: Rendering of 3D Gaussian Splats**
The 3D Gaussian Splats are expected to be trained in sRGB space. However, since render engines operate
in linear space, render results in areas with low opacity and high radiance will mismatch with the
ground-truth.

## Attributes

Section anchor. ^rst-84e032d423c1eac9

The *Attributes* panel displays the available data fields associated with each point in the point cloud.
These attributes define characteristics like point position, size, color, and motion.

Use the [List View](../../interface/controls/templates/list_view.md#^rst-30b0b2b861105e66) interface to browse, create, edit, or remove attributes.

### Attribute Types

Section anchor. ^rst-8b71a0dbf256f197

The following are common built-in attributes supported by point cloud objects:

**See also**
For more attribute types used across Blender's geometry system, refer to [geometry-nodes_builtin-attributes](../geometry_nodes/attributes_reference.md#^rst-3a6ae89b37bafd76).

**Table — structured rows**
Table option: :widths: 10 10 10 50
Table option: :header-rows: 1
**Row 1**
**Column 1:**
Name
**Column 2:**
Type
**Column 3:**
Domain
**Column 4:**
Description

**Row 2**
**Column 1:**
`position`
**Column 2:**
*Vector*
**Column 3:**
*Point*
**Column 4:**
Stores the 3D coordinates of each point in the object's local space.

**Row 3**
**Column 1:**
`radius`
**Column 2:**
*Float*
**Column 3:**
*Point*
**Column 4:**
Defines the visual radius (size) of each point when rendered or displayed.

**Row 4**
**Column 1:**
`color`
**Column 2:**
*Color*
**Column 3:**
*Point*
**Column 4:**
The display color of the point. Used in viewport rendering or shading.

**Row 5**
**Column 1:**
`id`
**Column 2:**
*Integer*
**Column 3:**
*Point*
**Column 4:**
A unique identifier assigned to each point. Useful for persistent referencing.

**Row 6**
**Column 1:**
`velocity`
**Column 2:**
*Vector*
**Column 3:**
*Point*
**Column 4:**
Indicates the directional movement and speed of the point (e.g., for simulations or motion blur).

**Row 7**
**Column 1:**
`scale`
**Column 2:**
*Vector*
**Column 3:**
*Point*
**Column 4:**
Scale of the point. Only used if the Point Cloud object is of type 3D Gaussian Splat.

**Row 8**
**Column 1:**
`rotation`
**Column 2:**
*Quaternion*
**Column 3:**
*Point*
**Column 4:**
Rotation the point. Only used if the Point Cloud object is of type 3D Gaussian Splat.

**Row 9**
**Column 1:**
`radiance:base`
**Column 2:**
*4D Vector*
**Column 3:**
*Point*
**Column 4:**
The base (DC) radiance of the point, followed by opacity.
Only used if the Point Cloud object is of type 3D Gaussian Splat.

**Row 10**
**Column 1:**
[inline code/literal example omitted; source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/point_cloud/properties.rst)
**Column 2:**
*Vector*
**Column 3:**
*Point*
**Column 4:**
Spherical harmonics coefficients for bands >= 1.
The order is `<L=1 M=-1>`, `<L=1 M=0>`, `<L=1 M=1>`, `<L=2 M=-2>` ..
where `L` is the band index, `M` is the basis function.
Only used if the Point Cloud object is of type 3D Gaussian Splat.

**Custom Attributes**
Custom attribute can be given to particles to hold a custom characteristic.

**Name**
The name of the attribute.
**Data Type**
The type of data to store in the attribute.

- :Float: Floating-point value
- :Integer: 32-bit integer
- :Vector: 3D vector with floating-point values
- :Color: RGBA color with floating-point precision
- :Byte Color: RGBA color with 8-bit precision
- :String: Text string

**Domain**
The type of element the attribute is stored in.
Currently, attributes can only be stored per *Point*.

## Custom Properties

Section anchor. ^rst-79449f1c80a5728a

Custom properties can also be assigned to point cloud objects themselves.
These properties are stored at the object level and not per point.

See the [Custom Properties](../../files/custom_properties.md#^rst-180c031bb6ccd1fb)
documentation for more information on how to add and use them.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/point_cloud/properties.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/point_cloud/properties.html)
