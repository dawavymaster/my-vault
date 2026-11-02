---
title: "Spreadsheet"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/spreadsheet.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/spreadsheet.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/spreadsheet.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../README.md) and [full license](../../LICENSE.txt).

**Source index terms:** Editors; Spreadsheet
Reference anchor: `bpy.ops.spreadsheet`. ^rst-7b2e4701b3bba0db

Reference anchor: `bpy.types.SpaceSpreadsheet`. ^rst-05077962853481f8

# Spreadsheet

Section anchor. ^rst-91b18bcc0c525159

The Spreadsheet editor is used to inspect the geometry attributes of the [Active](../glossary/index.md#^rst-ba5d4c21c3e5957a) object,
typically in order to debug [geometry nodes](../modeling/geometry_nodes/introduction.md).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_spreadsheet_interface.png).
> Figure option: :align: center
The Spreadsheet editor.

## Header

Section anchor. ^rst-d5a3661e4bc3c08e

Reference anchor: `bpy.types.SpaceSpreadsheet.show_only_selected`. ^rst-e7027cbf790bf266

**Show Only Selected**
This option is only available if the object is in Edit Mode.
When checked, only data for the selected geometry elements is shown.

Reference anchor: `bpy.types.SpaceSpreadsheet.use_filter`. ^rst-5208ad3b40ccf20d

**Use Filter**
Whether to use the filters that are defined in the Sidebar (see below).

### View Menu

Section anchor. ^rst-ecd25e4b9bc9cdbe

Reference anchor: `bpy.types.SpaceSpreadsheet.show_region_toolbar`. ^rst-5de60ef9e63be8e2

**Toolbar **T****
Show or hide the tab panel on the left for creating and manipulating markers and masks.

Reference anchor: `bpy.types.SpaceSpreadsheet.show_region_ui`. ^rst-3a04847d505dbedf

**Sidebar **N****
Show or hide the [Sidebar](../interface/window_system/regions.md#^rst-c22970fcbe61abc1).

----------

Reference anchor: `bpy.types.SpaceSpreadsheet.show_internal_attributes`. ^rst-8155eec9ef4e06b1

**Internal Attributes**
Display attributes with names starting with a period that are meant for internal use.

----------

**Area**
Area controls. See the [user interface](../interface/window_system/areas.md)
documentation for more information.

## Main Region

Section anchor. ^rst-43d0978d1ead9bf6

The main region displays the attribute data in a spreadsheet format.
Each column corresponds to an attribute or data property,
and each row represents an element such as a vertex, face, spline, or instance.

Column names and row indices remain visible while scrolling both vertically and horizontally.

Reference anchor: `bpy.ops.spreadsheet.resize_column`. ^rst-059d3f66cae5fa9c

Reference anchor: `bpy.ops.spreadsheet.fit_column`. ^rst-d8877f2992d831da

Reference anchor: `bpy.ops.spreadsheet.reorder_columns`. ^rst-0bd64e275f50156e

- Columns can be resized by clicking and dragging the vertical line between columns.
- Double clicking the vertical line automatically sizes the column to fit the content.
- Columns can be reordered by clicking and dragging the column header.

**Note**
Tooltips give more detail about the value, depending on the [type](../modeling/geometry_nodes/attributes_reference.md#^rst-633b14f2afe27db7).
For example, *Byte Color* attributes are displayed as scene linear floats,
but the actual integer values are displayed when hovering over the float values,
and *Matrix* attribute values are only displayed in tooltips.

## Data Set Region

Section anchor. ^rst-06a4e3b374c9dae1

Located on the left, this region controls which data is displayed in the spreadsheet.

### Context Path

Section anchor. ^rst-f45174f5e09e9a33

Displays the active object name in the panel header.

Clicking one of the arrows between the names to hide the modifier.

Reference anchor: `bpy.ops.spreadsheet.toggle_pin`. ^rst-6c97825f01db6b5b

Clicking the [icon omitted: unpinned] icon locks the Spreadsheet editor to the currently active object and data path,
keeping it visible even if you select another object. Click again to unlock.

Reference anchor: `bpy.types.SpaceSpreadsheet.object_eval_state`. ^rst-774f0c2d214eb615

**Object Evaluation State**
Defines which state of the object's data is displayed:

- :Evaluated: Shows data with all modifiers applied.
- :Original: Shows the original object data, without modifiers.
- :Viewer Node: Displays data from the active [Viewer Node](../modeling/geometry_nodes/output/viewer.md) in Geometry
Nodes.

You can also toggle between *Evaluated* and *Viewer Node* by clicking the
[icon omitted: restrict_view_off] / [icon omitted: restrict_view_on] icon in the Viewer node's header.

#### Viewer Path

Section anchor. ^rst-dd487ca1e74872ad

Visible when *Object Evaluation State* is set to *Viewer Node*.

Shows the path from the modifier to the active viewer node.
If the viewer node is nested inside group nodes, each group will appear in the path.

#### Viewer Data

Section anchor. ^rst-97185205c56e5a18

Visible when *Object Evaluation State* is set to *Viewer Node*.

Specifies which [bpy.types.NodeGeometryViewerItem](../modeling/geometry_nodes/output/viewer.md#^rst-16ec6da32ab6a1dd) from the active Viewer node
is displayed in the [Spreadsheet Editor](spreadsheet.md).

When a Viewer node outputs multiple data sets (for example, geometry and one or more evaluated fields),
each of these appears as a separate *Viewer Item*.
This setting allows choosing which item to display, such as a specific attribute, value field,
or geometry component, without changing the Viewer node connection itself.

**Note**
The available viewer items depend on the currently active Viewer node and its connected inputs.
Changing the active viewer or modifying its connections will update this list automatically.

Reference anchor: `bpy.types.SpaceSpreadsheet.geometry_component_type`. ^rst-a00b3505033cff95

### Geometry

Section anchor. ^rst-aa86fb580d64ada4

Lets you browse nested geometries (e.g., a mesh inside an instance or a geometry collection).

Reference anchor: `bpy.types.SpaceSpreadsheet.attribute_domain`. ^rst-cb4bde97ed517764

### Domain

Section anchor. ^rst-ad1ca15df2618b76

Lets you choose the attribute domain to display, such as mesh vertices or curve splines.

The number of elements in each domain is shown next to its entry.

#### Volume Grids

Section anchor. ^rst-7c5744de32657694

When the selected geometry component is a **Volume**, the Spreadsheet displays detailed
information about each grid contained in the volume.
Each grid represents a single data field, such as *density*, *color*, or *velocity*,
and can be inspected individually to understand its structure and memory usage.

The following information is shown for each grid:

* **Grid Name** -- The name of the grid data, such as *density* or *temperature*.
* **Data Type** -- The type of data stored in the grid, for example *Float*, *Vector*, or *Boolean*.
* **Class** -- The grid class, describing its purpose or usage,
such as *Fog Volume*, *Level Set*, or *Unknown*.
* **Voxel Extent** -- The grid's bounding box in voxel coordinates.
Shows the number of voxels in the X, Y, and Z directions.
* **Min Voxel** -- The minimum voxel coordinates of the grid's bounding box.
This represents the lowest X, Y, and Z voxel indices occupied by the grid,
indicating where the grid begins in voxel space.
* **Voxels** -- The total number of active voxels in the grid.
This includes all voxels that are explicitly stored, even when contained in *tiles*
(e.g., a single leaf tile contains 512 voxels).
* **Leaf Voxels** -- The number of active voxels stored in *leaf nodes*.
Unlike *Voxels*, this count excludes voxels that belong to higher-level tiles.
* **Tiles** -- The number of active tiles in the grid.
Tiles are higher-level voxel containers used by sparse volume formats (like OpenVDB) to optimize storage.
* **Size** -- The estimated memory size of the grid, including all voxel and tile data currently allocated.

These statistics make it possible to analyze the complexity, density, and performance cost of
volumetric data produced by Geometry Nodes or imported volume files.

**Note**
Since volume grids use a sparse data structure, the *Extent* can be much larger than the actual
number of active voxels. Only active regions of the grid are stored in memory, which keeps
volume data efficient even for large domains.

Reference anchor: `bpy.types.SpreadsheetRowFilter`. ^rst-1d6bb1fa33166c58

## Sidebar

Section anchor. ^rst-0e46b4e5c3863ac1

Reference anchor: `bpy.ops.spreadsheet.add_row_filter_rule`. ^rst-6acc7b3df19a0372

Reference anchor: `bpy.ops.spreadsheet.remove_row_filter_rule`. ^rst-94a81706700e17d7

In the Sidebar, you can define filters so that only the rows matching these filters
are displayed. Click *Add Row Filter* and set up the properties described below.

Reference anchor: `bpy.types.SpreadsheetRowFilter.enabled`. ^rst-84a05ced067a001c

**Enabled**
Uncheck to temporarily disable the filter.

Reference anchor: `bpy.types.SpreadsheetRowFilter.column_name`. ^rst-b4221c62fe1428ca

**Column**
The name of the column to filter on. If there is no column with the specified name,
the filter will be grayed out and ignored.

If you want to filter on an attribute from another domain, you can use the
[Store Named Attribute Node](../modeling/geometry_nodes/attribute/store_named_attribute.md) to create a copy
that's converted to the current domain, then filter on that.

Reference anchor: `bpy.types.SpreadsheetRowFilter.operation`. ^rst-9a3cc3f6e27bc301

**Operation**
For numerical columns, you can select one of the following comparison operators.
Other columns only support *Equal To*.

- :Equal To: Only display rows whose value for the column is equal to the filter value
(within the specified threshold).
- :Greater Than: Only display rows whose value for the column is greater than the filter value.
- :Less Than: Only display rows whose value for the column is less than the filter value.

**Value**
The filter value to compare the row value to.

Reference anchor: `bpy.types.SpreadsheetRowFilter.threshold`. ^rst-9953fbdf321993c2

**Threshold**
How much the row's value is allowed to deviate from the filter value before it is excluded.

## Status Bar

Section anchor. ^rst-502841359c4280fc

The status bar shows how many rows and columns there are, and how many rows remain after filtering.

---

[Reference library index](../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/spreadsheet.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/spreadsheet.html)
