---
title: "Attributes"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/attributes_reference.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attributes_reference.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attributes_reference.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Attribute Reference
Reference anchor: `bpy.ops.geometry.attribute_add`. ^rst-38e306b99b351d25

Reference anchor: `bpy.ops.geometry.attribute_remove`. ^rst-0078c7613dbdeb13

# Attributes

Section anchor. ^rst-3e1da790d2104d84

An *attribute* is a generic term to describe data stored per-element in a geometry data-block.
For example, every vertex can have an associated number or vector.
Attributes can be altered by connecting a value to the *Group Output* node,
but also many nodes can change the values of specific attributes.

**Note**
Attribute data types and domains are converted implicitly where possible, just like node sockets.

## Named Attributes

Section anchor. ^rst-81f6ec0886791c11

Named attributes are created and used in other areas of Blender like shaders, painting, and UV mapping.
In the [modifier panel](../modifiers/geometry_nodes.md), a named attribute can
be used for input by clicking the icon to the right of the value button.
The string input allows you to search and choose existing attributes from the modifier's input geometry.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_attribute-reference_search.png).
> Figure option: :align: center
Attribute Search.

The attribute search gives a bit of context about each attribute.
To the left of the menu, the attribute domain is shown followed by the attribute name.
To the right of the menu, the attribute data type is shown.

Reference anchor: `anonymous-attributes`. ^rst-608b0d6fbba84fee

## Anonymous Attributes

Section anchor. ^rst-318d7c67b9f3d28e

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_attribute-reference_attribute-field.png).
> Figure option: :align: center
The *Normal* and *Rotation* outputs are examples of attribute fields,
which refer to an attribute stored on a geometry.

An anonymous attribute is a set of generic data stored on a geometry that doesn't have a name.
Usually, attributes exposed in Blender's interface all have names. However,
in geometry nodes, attributes can be passed around with node sockets.
In these cases, an *Attribute Field* output is created, which is used by
nodes to find attribute data in an input geometry.

Anonymous attributes are still stored on the geometry like other attributes, and they are even
automatically interpolated when the geometry changes with other nodes, except for a few cases.
So generally, if the node link is still accessible, the attribute it references will be available
too. However, anonymous attributes cannot be connected to a completely separate geometry
that was created from a different source. To transfer attributes between separate geometries,
the [Sample Index Node](geometry/sample/sample_index.md) or other similar nodes like the
[Sample Nearest Surface Node](mesh/sample/sample_nearest_surface.md) can be used.

Reference anchor: `attribute-data-types`. ^rst-633b14f2afe27db7

## Attribute Data Types

Section anchor. ^rst-7d7639b9bdea2099

The type of an attribute is the kind of data stored at each element.

**:Float:**
Single floating-point value, commonly used for weights or intensity values.
**:Boolean:**
True or false value for binary conditions.
**:Integer:**
32-bit integer, used for indices or discrete values.
**:Vector:**
3D vector with floating-point values, often representing directions or positions.
**:Color:**
RGBA color with 32-bit floating-point values, stored in linear [Color Space](../../glossary/index.md#^rst-cfa5ec2cb224adbe).
Suitable for high dynamic range and wide-gamut colors.
**:Byte Color:**
RGBA color with 8-bit positive integer values, useful for compact color storage.
These are always stored in the sRGB [Color Space](../../glossary/index.md#^rst-cfa5ec2cb224adbe).
For wide gamut or linear workflows, use the *Color* type instead.
**:String:**
Text string for storing names or labels.
**:2D Vector:**
Two dimension vector with floating-point values, often used for UV coordinates.
**:4D Vector:**
Four dimension vector with floating-point values, often used for rotation quaternions.
**:8-Bit Integer:**
Small integer with a range from -128 to 127.
**:2D 16-Bit Integer Vector:**
Signed 16-bit 2D vector for compact storage of integer pairs.
**:2D Integer Vector:**
Signed 32-bit 2D vector.
**:Quaternion:**
Floating-point [Quaternion](../../glossary/index.md#^rst-84e3bf87d14aad72) rotation used in 3D transformations.
**:4x4 Matrix:**
Floating-point matrix used for transformations or storing spatial relationships.

The above list is in the order of least to most "complex" (An integer can contain more data than a
boolean, so it is more complicated). When joining separate geometries together, the more complex data
type is preferred when there are matching names. This is particularly important when joining geometry
with named attributes with the [Join Geometry Node](geometry/join_geometry.md).

To store 2D Vectors (UV maps) and Byte Colors the
[Store Named Attribute Node](attribute/store_named_attribute.md) must be
used because there are no sockets for those types.

### Data Conversion

Section anchor. ^rst-b293d60eac09fad4

Through the use of Geometry Nodes, data can be converted between types.

Valid conversions:

- Between color and vector -- mapping between color channels and vector components.
- Between color and float -- the color data is converted to its grayscale equivalent.
- Between float and integer -- integers simply become floats, floats are truncated.
- Between float and vector --  when a float becomes a vector the value is used for each component.
When a vector becomes a float the average of the components is taken.
- Between float and boolean -- values greater than 0 are true, true maps to 1, and false maps to 0.

Reference anchor: `default-initialization`. ^rst-be90f977e4228701

## Default-Initialization

Section anchor. ^rst-60242ea38604d624

Attributes always have a clearly defined value. In the case where the value of an attribute is read
from a part of geometry on which its value hasn't been specified prior to the read, the value of
that attribute is default-initialized on that part of geometry. This applies whether that attribute
is named or anonymous. The default-intialization value is dependant on the data type of that attribute:

- :Float: 0
- :Boolean: False
- :Integer: 0
- :Vector: (0, 0, 0)
- :Color: (0, 0, 0, 0)
- :Byte Color: (0, 0, 0, 0)
- :String: Empty string.
:2D Vector: (0, 0)
:4D Vector: (0, 0, 0, 0)
:8-Bit Integer: 0
:2D 16-Bit Integer Vector: (0, 0)
:2D Integer Vector: (0, 0)
- :Quaternion: (1, 0, 0, 0)
:4x4 Matrix: Matrix with all components set to 0.

Reference anchor: `attribute-domains`. ^rst-61216617675fb2cb

## Attribute Domains

Section anchor. ^rst-13bbad61a25864d2

The domain of an attribute refers to what type of geometry element the attribute corresponds to.
Knowing the domain of an attribute is important because it defines how it may be interpolated and
used in nodes and shading. You can use the [Spreadsheet Editor](../../editors/spreadsheet.md)
to determine the domains of attributes.

- **Point** domain attributes are associated with single locations in space with a position:
  - Vertices of a mesh
  - Points of a point cloud
  - Curve control points
- **Edge** domain attributes are associated with the edges of a mesh.
- **Face** domain attributes are associated with the faces of a mesh.
- **Face Corner** domain attributes are associated with the corners of the faces of the mesh.
An example is a UV map attribute.
- **Spline** domain attributes are associated with a group of connected
curve control points.
- **Instance** domain attributes exist on the [Instances](instances.md) in a geometry.
They can be used to store different values on copies of geometry data. Instance domain attributes are
only supported in geometry nodes.
- **Layer** domain attributes are associated with a [Grease Pencil Layer](../../grease_pencil/properties/layers.md).

Attributes are automatically interpolated to other domains. For example, when the
[Position Node](geometry/read/position.md) is connected to the selection input of
the [Set Material Node](geometry/material/set_material.md) node, the values are interpolated
from the *Point* domain to the *Face* domain. Normally, domain conversions use simple averages
for values, but *Boolean* data type attributes have special rules for interpolation:

### Boolean Domain Interpolation

Section anchor. ^rst-e24bc69f05306383

**Table — structured rows**
Table option: :header-rows: 1
Table option: :widths: 10 10 50
**Row 1**
**Column 1:**
From
**Column 2:**
To
**Column 3:**
Conversion

**Row 2**
**Column 1:**
Point
**Column 2:**
Edge
**Column 3:**
An edge is selected if both of its vertices were selected.

**Row 3**
**Column 1:**
Point
**Column 2:**
Face
**Column 3:**
A face is selected if all of its vertices were selected too.

**Row 4**
**Column 1:**
Point
**Column 2:**
Corner
**Column 3:**
Each corner's value is simply a copy of the value at its vertex.

**Row 5**
**Column 1:**
Point
**Column 2:**
Spline
**Column 3:**
A spline is selected if all of its control points were selected.

**Row 6**
**Column 1:**
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attributes_reference.rst#L212).

**Column 2:**
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attributes_reference.rst#L213).

**Column 3:**
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attributes_reference.rst#L214).

**Row 7**
**Column 1:**
Edge
**Column 2:**
Point
**Column 3:**
A vertex is selected if any connected edge was selected.

**Row 8**
**Column 1:**
Edge
**Column 2:**
Face
**Column 3:**
A face is selected if all of its edges are selected.

**Row 9**
**Column 1:**
Edge
**Column 2:**
Corner
**Column 3:**
A corner is selected if its two adjacent edges were selected.

**Row 10**
**Column 1:**
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attributes_reference.rst#L228).

**Column 2:**
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attributes_reference.rst#L229).

**Column 3:**
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attributes_reference.rst#L230).

**Row 11**
**Column 1:**
Face
**Column 2:**
Point
**Column 3:**
A vertex is selected if any of the connected faces were selected.

**Row 12**
**Column 1:**
Face
**Column 2:**
Edge
**Column 3:**
An edge is selected if any connected face was selected.

**Row 13**
**Column 1:**
Face
**Column 2:**
Corner
**Column 3:**
Each corner's value is simply a copy of the value at its face.

**Row 14**
**Column 1:**
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attributes_reference.rst#L244).

**Column 2:**
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attributes_reference.rst#L245).

**Column 3:**
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attributes_reference.rst#L246).

**Row 15**
**Column 1:**
Corner
**Column 2:**
Point
**Column 3:**
A vertex is selected if all connected face corners were selected and it is not a loose vertex.

**Row 16**
**Column 1:**
Corner
**Column 2:**
Edge
**Column 3:**
An edge is selected if all corners on adjacent faces were selected.

**Row 17**
**Column 1:**
Corner
**Column 2:**
Face
**Column 3:**
A face is selected if all of its corners were selected.

**Row 18**
**Column 1:**
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attributes_reference.rst#L260).

**Column 2:**
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attributes_reference.rst#L261).

**Column 3:**
> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attributes_reference.rst#L262).

**Row 19**
**Column 1:**
Spline
**Column 2:**
Point
**Column 3:**
Each point's value is simply a copy of the corresponding value of the spline.

Reference anchor: `geometry-nodes_builtin-attributes`. ^rst-3a6ae89b37bafd76

## Built-In Attributes

Section anchor. ^rst-d874f373cd71083f

Built-in attributes always exist, and cannot be removed. Their data type and domain cannot be changed.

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
Notes

**Row 2**
**Column 1:**
`position`
**Column 2:**
*Vector*
**Column 3:**
*Point*
**Column 4:**
Built-in attribute describing vertex or point locations, in the local space of a geometry.
Any node that changes the location of points will adjust this attribute,
like the [Transform Geometry Node](geometry/operations/transform_geometry.md)
and the [Set Position Node](geometry/write/set_position.md).

**Row 3**
**Column 1:**
`radius`
**Column 2:**
*Float*
**Column 3:**
*Point*
**Column 4:**
A built-in attribute on point clouds used to set the size for the points in the viewport.
Also built-in on curves, where it controls the size of each curve control point when
converted to a mesh, or for other operations.

**Row 4**
**Column 1:**
`id`
**Column 2:**
*Integer*
**Column 3:**
*Point*
**Column 4:**
Created by the [Distribute Points on Faces](point/distribute_points_on_faces.md)
to provide stability when the shape of the input mesh changes,
and used on instances to create motion blur.
Values are expected to be large, with no order. This attribute is used by nodes
that generate randomness, like the [Random Value Node](utilities/random_value.md).
Unlike other built-in attributes, this attribute is not required, and can be removed.

**Row 5**
**Column 1:**
`material_index`
**Column 2:**
*Integer*
**Column 3:**
*Face*
**Column 4:**
Used to specify the material slot for every face in a mesh.

**Row 6**
**Column 1:**
`sharp_edge`
**Column 2:**
*Boolean*
**Column 3:**
*Edge*
**Column 4:**
Attribute determining if an edge should have flat (rather than smooth) shading enabled
in the viewport or a render.

**Row 7**
**Column 1:**
`sharp_face`
**Column 2:**
*Boolean*
**Column 3:**
*Face*
**Column 4:**
Attribute determining if a face should have flat (rather than smooth) shading enabled
in the viewport or a render.

**Row 8**
**Column 1:**
`resolution`
**Column 2:**
*Integer*
**Column 3:**
*Spline*
**Column 4:**
Determines the number of evaluated points between two control points of a spline.
Only NURBS and Bézier splines have this attribute, for poly splines, the value is always one.

**Row 9**
**Column 1:**
`cyclic`
**Column 2:**
*Boolean*
**Column 3:**
*Spline*
**Column 4:**
Determines whether the spline has a segment that connects its first and last control points.

**Row 10**
**Column 1:**
`handle_left`
**Column 2:**
*Vector*
**Column 3:**
*Point*
**Column 4:**
Describes the location of the left handle of a curve control point, on the side
of the curve's start. Only exists when the curve contains a Bézier spline.

**Row 11**
**Column 1:**
`handle_right`
**Column 2:**
*Vector*
**Column 3:**
*Point*
**Column 4:**
Describes the location of the right handle of a curve control point, on the side
of the curve's end. Only exists when the curve contains a Bézier spline.

## Naming Conventions

Section anchor. ^rst-305433faf46d8df5

These attributes do not exist by default, but are used implicitly by certain parts of Blender.
The data type of these attributes can be changed, just like any attribute besides the built-in attributes.
However, the attributes might be expected by Blender to have a certain type.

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
Notes

**Row 2**
**Column 1:**
`bevel_weight_vert`
**Column 2:**
*Float*
**Column 3:**
*Point*
**Column 4:**
Used as vertex control for the bevel modifier.

**Row 3**
**Column 1:**
`bevel_weight_edge`
**Column 2:**
*Float*
**Column 3:**
*Edge*
**Column 4:**
Used as edge control for the bevel modifier.

**Row 4**
**Column 1:**
`crease_edge`
**Column 2:**
*Float*
**Column 3:**
*Edge*
**Column 4:**
Edge attribute used by the Subdivision Surface modifier.
The values are expected to be in a range of 0 and 1.

**Row 5**
**Column 1:**
`crease_vert`
**Column 2:**
*Float*
**Column 3:**
*Point*
**Column 4:**
Vertex attribute used by the Subdivision Surface modifier.
The values are expected to be in a range of 0 and 1.

**Row 6**
**Column 1:**
`custom_normal`
**Column 2:**
*2D 16-Bit Integer Array*
**Column 3:**
*Face Corner*
**Column 4:**
Used by [modeling_meshes_normals_custom](../meshes/structure.md#^rst-16b24155fe7ed35b) for mesh objects.

**Row 7**
**Column 1:**
`freestyle_edge`
**Column 2:**
*Boolean*
**Column 3:**
*Edge*
**Column 4:**
Used by [freestyle-edge-marks](../../render/freestyle/view_layer/line_set.md#^rst-5c5278d78e390db4) for mesh objects.

**Row 8**
**Column 1:**
`freestyle_face`
**Column 2:**
*Boolean*
**Column 3:**
*Edge*
**Column 4:**
Used by [freestyle-face-marks](../../render/freestyle/view_layer/line_set.md#^rst-75ffa02076af297f) for mesh objects.

**Row 9**
**Column 1:**
`rest_position`
**Column 2:**
*Vector*
**Column 3:**
*Point*
**Column 4:**
Holds the position of points or vertices from before a geometry is deformed procedurally.
Can be created automatically before [Shape Keys](../../animation/shape_keys/index.md) and
[Modifiers](../modifiers/introduction.md) are evaluated with the
[Add Rest Position](../../animation/shape_keys/shape_keys_panel.md#^rst-dd870a541ade5387) option.

**Row 10**
**Column 1:**
`sculpt_face_set`
**Column 2:**
*Integer*
**Column 3:**
*Face*
**Column 4:**
Used by the [Sculpt Face Sets Feature](../../sculpt_paint/sculpting/introduction/visibility_masking_face_sets.md#^rst-d683156ac3ce4984).

**Row 11**
**Column 1:**
`sculpt_mask`
**Column 2:**
*Float*
**Column 3:**
*Point*
**Column 4:**
Used by the [Sculpt Masking Feature](../../sculpt_paint/sculpting/introduction/visibility_masking_face_sets.md#^rst-9ec2eac94502c687).

**Row 12**
**Column 1:**
`surface_uv_coordinate`
**Column 2:**
*2D Vector*
**Column 3:**
*Curve*
**Column 4:**
Used to describe curve attachment locations on a mesh surface, typically used for the hair system.

**Row 13**
**Column 1:**
`uv_seam`
**Column 2:**
*Boolean*
**Column 3:**
*Edge*
**Column 4:**
True if an edge is considered a boundary between UV islands when unwrapping.

**Row 14**
**Column 1:**
`velocity`
**Column 2:**
*Vector*
**Column 3:**
*Point*
**Column 4:**
Used to create motion blur when rendering animations.

## Custom Attributes

Section anchor. ^rst-90568fc1f53f0b40

Vertex groups, UV maps and Color Attributes are available as attributes in geometry nodes.
They are referred to by their name.
Naming collisions (e.g. a vertex group and a UV map with the same name) should be avoided.
If there is a naming collision, only one of the attributes is accessible in geometry nodes.

Attributes with any other name can also be created by nodes, when the name is used for the first time.

Note that geometry nodes does not always produce e.g. vertex groups if a node like
[Join Geometry](geometry/join_geometry.md) is used.
Similarly, if the data type of a vertex group attribute is changed from the initial "Float" type,
the attribute will no longer be a vertex group.

Reference anchor: `bpy.ops.geometry.attribute_convert`. ^rst-0503e9bbeaad79d4

## Attribute Conversion Operator

Section anchor. ^rst-822693ad52b29207

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_geometry-nodes_attribute-reference_convert.png).
> Figure option: :align: center
This operator found in the *Attributes* panel of the property editor can change the
domain or data type of an attribute.

Due to ongoing development in the area of attributes, many areas of Blender can not yet work with
the generic (identified with a name, stored on any domain with any data type) attributes used by
geometry nodes. That makes this operator an essential workaround in some cases where existing
tools must be used with data generated from geometry nodes.

**Mode**
**:Generic:**
Interpolate and convert the attribute between the domains and data types described on this page.
**:Vertex Group:**
Create a [Vertex Group](../meshes/properties/vertex_groups/index.md)
from the attribute, which corresponds to a float attribute on the point domain.

**Note**
This operator only works on *original* object data, not including the results of modifiers,
so any attributes added or changed by geometry nodes will not be affected. To change the type
of an attribute generated procedurally, modifiers must be applied.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/attributes_reference.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/attributes_reference.html)
