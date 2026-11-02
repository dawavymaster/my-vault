---
title: "Add Icosphere"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/3dview/toolbar/add_icosphere.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/toolbar/add_icosphere.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/toolbar/add_icosphere.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `tool-add-icosphere`. ^rst-e34f9f33aa1be03c

# Add Icosphere

Section anchor. ^rst-a2d2879df6dcd0ff

**UI reference**
:Mode:      Object Mode, Edit Mode, and Sculpt Mode
:Tool:      **Toolbar → Add Icosphere**
Interactively add an [Icosphere mesh object](../../../modeling/meshes/primitives.md#^rst-772cde8c2393455f).

## Usage

Section anchor. ^rst-a0bb35a6ea71fdd7

First define the base of the object by dragging with **LMB**.
Next, release **LMB** and move the mouse to define the height of the object.
Finally, click **LMB** to confirm the shape of the object.

You can use the following hotkeys to temporarily change a setting
(for as long as the key is held):

**Table — structured rows**
Table option: :widths: 10 90
**Row 1**
**Column 1:**
**Ctrl**
**Column 2:**
Toggles snapping.
**Row 2**
**Column 1:**
**Alt**
**Column 2:**
Toggles the *Origin* setting.
**Row 3**
**Column 1:**
**Shift**
**Column 2:**
Toggles the *Aspect* setting.

## Tool Settings

Section anchor. ^rst-e5c5d7b187d0e40b

**Depth**
The initial depth (from the screen into the scene) used when placing the object.

**:Surface:**
Start placing on the surface under the mouse cursor.
If there is no surface, this does the same as *Cursor Plane*.
**:Cursor Plane:**
Start placing on a plane that goes through the [3D Cursor](../3d_cursor.md)
and is aligned according to the *Orientation* and *Plane Axis*.
- :Cursor View: Start placing on a plane that goes through the 3D Cursor and is aligned to the view.

**Orientation**
The new object's orientation -- a set of three axes, out of which *Plane Axis* chooses one.

- :Surface: The object uses the normal orientation of the surface under the mouse cursor.
If there is no surface, this does the same as *Default*.
- :Default: The object uses the default [Transform Orientation](../controls/orientation.md).

**Snap To**
The target to use while [Snapping](../controls/snapping.md).

- :Geometry: Snap to all types of geometry (vertices, edges, and faces).
- :Default: Snap to the target defined in the global snapping options.

**Plane Axis**
Which of the three *Orientation* axes (X, Y or Z) is "up" for the object.
The object's base will be perpendicular to this axis.

**Auto Axis**
Rather than using the *Orientation* axis indicated by *Plane Axis*,
use the one that's closest to the viewport's viewing direction
(when not hovering over a surface).

### Base
**Origin**
How the base is defined.

- :Edge: The base is defined from one corner to the opposing corner.
- :Center: The base is defined from the centerpoint to a corner.

**Aspect**
Whether the base has a free or fixed aspect ratio.

- :Free: The width and depth of the base can be chosen independently.
- :Fixed: The width and depth of the base are forced to be equal.

### Height
**Origin**
How the height is defined.

- :Edge: The base becomes the bottom, after which you define the top.
- :Center: The base becomes the center, after which you define the top.

**Aspect**
Whether the side of the bounding box has a free or fixed aspect ratio.

- :Free: The height can be chosen independently of the base.
- :Fixed: The height is forced to be equal to the largest side of the base.

**Subdivisions**
Influences how many vertices are used to define the sphere.
At level 1 the icosphere is an icosahedron, a solid with 20 equilateral triangular faces.
Each increase in the number of subdivisions splits each triangular face into four.

**Note**
Subdividing an icosphere raises the vertex count very quickly even with few iterations
(10 times creates 5,242,880 triangles).
Adding such a dense mesh is a sure way to cause the program to crash.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/toolbar/add_icosphere.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/3dview/toolbar/add_icosphere.html)
