---
title: "Geometry"
tags: ["graphics-reference", "gltf", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/glTF/blob/7cee0fcddd5730e90d488bfb5aa2e52171483dde/specification/2.0/Specification.adoc"
license: "CC-BY-4.0"
---

# Geometry

> **Applicability:** Asset-interchange reference; exporter/importer support must be verified in the current tools.

Source: [pinned upstream entry](https://github.com/KhronosGroup/glTF/blob/7cee0fcddd5730e90d488bfb5aa2e52171483dde/specification/2.0/Specification.adoc). Copyright 2013–2026 The Khronos Group Inc. and glTF contributors. Source-markup adaptation under CC-BY-4.0; not an official ratified publication.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

### Overview

Any node **MAY** contain one mesh, defined in its `mesh` property.

Mesh primitives of the mesh **MAY** have morph targets.

The mesh **MAY** be skinned using information provided in the referenced `skin` object.

### Meshes

#### Overview

A _mesh_ is defined as an array of _primitives_.

A primitive object describes vertex attributes (data associated with each vertex), primitive topology (e.g., triangle list), vertex connectivity, and an optional material.

Vertex attribute values are provided by accessors associated with vertex attribute semantics defined in the `attributes` property, primitive topology is defined in the enumerated `mode` property, and vertex connectivity is either directly derived from the order of attribute values, or it is defined by the index values provided by the accessor referenced by the `indices` property.

The material used for rendering the primitive is defined by the `material` property. If the `material` property is not defined, then a default material is used.

**NOTE**
### Implementation Note
Splitting one mesh into several primitives can be useful to limit the amount of geometry rendered per a single draw call or to assign different materials to different parts of the mesh.

**NOTE**
### Example
The following example defines a mesh containing one primitive with explicit vertex indices.

```json
{
    "meshes": [
        {
            "primitives": [
                {
                    "attributes": {
                        "NORMAL": 23,
                        "POSITION": 22,
                        "TANGENT": 24,
                        "TEXCOORD_0": 25
                    },
                    "indices": 21,
                    "material": 3,
                    "mode": 4
                }
            ]
        }
    ]
}
```

#### Vertex Attributes

The `attributes` property is a JSON object that maps attribute semantic names to the indices of accessors providing the corresponding data.

The `attributes` JSON object differs from the most of glTF JSON objects. In particular, it is treated as a flat key-value storage and thus it **MUST NOT** have any nested objects or values that are not accessor references.

Properties of the `attributes` object **SHOULD** belong to one of the following categories as follows:

- Attribute semantics defined in this Specification, i.e., `POSITION`, `NORMAL`, and `TANGENT`.
- Indexed attribute semantics defined in this Specification, i.e., `TEXCOORD_n`, `COLOR_n`, `JOINTS_n`, and `WEIGHTS_n`, where `n` is an index placeholder.
- Attribute semantics defined in glTF extensions using the `<extension>:<attribute>` syntax, e.g., `EXT_my_extension:ATTRIBUTE`, provided that the corresponding extension is listed in the `extensionsUsed` property of the root glTF JSON object and that extension defines the attribute semantic used.
- Attribute semantics that start with an underscore, e.g., `_TEMPERATURE`. These are considered application-specific.

Attribute semantic names not belonging to any of these categories are out of scope of this Specification and **SHOULD NOT** be present in the `attributes` object.

The following table provides attribute semantic names with their compatible accessor types and effective accessor component types for the attribute semantics defined in this Specification. Any combination of types and/or effective component types not present in this table **MUST NOT** be used for attribute semantics defined in this Specification.

Future specification versions or extensions **MAY** define new attribute semantics as well as additional compatible types and/or effective component types for existing attribute semantics.

Accessors of the _uint32_ effective component type **SHOULD NOT** be used for any vertex attribute semantic, including application-specific semantics, unless explicitly enabled by future specification versions or extensions.

```text
| Semantic Name | Accessor Type(s)| Effective Component Type(s) | Description
| `POSITION`    | VEC3            | _float32_                   | Unitless XYZ vertex positions
| `NORMAL`      | VEC3            | _float32_                   | Normalized XYZ vertex normals
| `TANGENT`     | VEC4            | _float32_                   | XYZW vertex tangents where the XYZ portion is normalized, and the W component is a sign value (-1 or +1) indicating handedness of the tangent basis
| `TEXCOORD_n`  | VEC2            | _float32_ +
                                    _unorm8_ +
                                    _unorm16_                   | ST texture coordinates
| `COLOR_n`     | VEC3 +
                  VEC4            | _float32_ +
                                    _unorm8_ +
                                    _unorm16_                   | RGB or RGBA vertex color
| `JOINTS_n`    | VEC4            | _uint8_ +
                                    _uint16_                    | See Skinned Mesh Primitive Attributes
| `WEIGHTS_n`   | VEC4            | _float32_ +
                                    _unorm8_  +
                                    _unorm16_                   | See Skinned Mesh Primitive Attributes
```

The `TEXCOORD_n`, `COLOR_n`, `JOINTS_n`, and `WEIGHTS_n` attribute semantic property names have the form `[semantic]_[index]`, e.g., `TEXCOORD_0`, `TEXCOORD_1`, `COLOR_0`. The following rules apply to the `[index]` syntax:

- the `[index]` value **MUST** be a non-negative decimal integer;
- the `[index]` value **MUST NOT** use leading zeroes for positive index values, e.g., `TEXCOORD_01` is invalid;
- the `[index]` value **MUST NOT** have more than nine digits.

**NOTE**
In other words, the `[index]` value is a decimal number from 0 to 999999999 without leading zeros.

Any attribute semantic name that starts with `TEXCOORD_`, `COLOR_`, `JOINTS_`, or `WEIGHTS_` characters that are not followed by a valid index value is invalid and **MUST NOT** be present.

Index values used for the same attribute semantic within a single primitive **MUST NOT** have gaps, i.e., if an indexed attribute semantic name with index `n` is present for any positive `n`, then the same indexed attribute semantic name with index `n-1` **MUST** also be present.

**NOTE**
The `JOINTS_n` and `WEIGHTS_n` vertex attribute semantics are described in the Skinned Mesh Primitive Attributes section below.

Among all possible indexed attribute semantic names, client implementations **SHOULD** support at least `TEXCOORD_0` and `TEXCOORD_1`, `COLOR_0`, and `JOINTS_0` with `WEIGHTS_0`.

Attribute data accessed with floating-point accessors **MUST NOT** contain infinite or NaN values.

Accessors for the `POSITION` semantic **MUST** have their bounds, i.e., `min` and `max` properties, defined.

The W components provided by accessors for the `TANGENT` semantic **MUST** have the absolute value of $1.0$.

All components of each `COLOR_0` accessor element **MUST** be in the $[0.0, 1.0]$ range.

All attribute accessors for a given primitive **MUST** have the same number of elements, i.e., values of their `count` properties **MUST** be equal.

#### Topology and Connectivity

Accessors referenced from the `attributes` object only provide attribute values without implying any specific topology or connectivity. Assembling the mesh primitive from those attribute values is controlled by the `indices` and `mode` properties.

If the primitive's `indices` property is not defined, the mesh primitive is assembled by taking all elements of the attribute accessors in the order as they are provided by the accessors. The total number of the primitive's vertices is equal to the value of the `count` property of any attribute accessor referenced from the primitive's `attributes` object.

**NOTE**
### Implementation Note
In other words, the attribute values of the $i$-th vertex of the mesh primitive are given by the $i$-th elements of the corresponding accessors. For example, the position and normal of the first vertex of the mesh primitive are given by the first elements of the accessors referenced by the `POSITION` and `NORMAL` attributes, respectively; the position and normal of the second vertex of the mesh primitive are given by the second elements of those accessors, and so on.

This kind of data layout is often called "`non-indexed`" because there is no indirection between the primitive's vertices and the attribute values. It is typically used for topology types that do not reuse the same vertex multiple times, such as point lists, line strips, or triangle strips (see below).

If the primitive's `indices` property is defined, it refers to the accessor that provides vertex indices, and the mesh primitive is assembled by taking the elements of the vertex indices accessor and fetching the corresponding elements of the attribute accessors in the order as they are provided by the vertex indices accessor. The total number of the primitive's vertices is equal to the value of the `count` property of the vertex indices accessor.

**NOTE**
### Implementation Note
In other words, the attribute values of the $i$-th vertex of the mesh primitive are given by the $k_i$-th elements of the corresponding accessors, where $k_i$ is the $i$-th element value of the vertex indices accessor. Let's say the `POSITION` accessor provides five elements ${ p_0, p_1, p_2, p_3, p_4 }$, and the vertex indices accessor provides the following six elements ${ 1, 2, 4, 2, 3, 4 }$. Then the mesh primitive has six vertices with positions ${ p_1, p_2, p_4, p_2, p_3, p_4 }$. Note that the index values do not have to be unique or cover all possible accessor elements.

If there are multiple vertex attributes, the same index values are used for all of them. For example, it is not possible to specify separate index values for positions and normals, so representing a cube made of twelve triangles with positions and flat normals would require 24 unique index values.

This kind of data layout is often called "`indexed`" and it is typically used for topology types that reuse colocated vertices, such as triangle lists or line lists (see below).

The accessor referenced by the `indices` property **MUST** have the `"SCALAR"` type and any of the _uint8_, _uint16_, or _uint32_ effective component types.

All values provided by the indices accessor **MUST** be less than the value of the `count` properties of the attribute accessors, i.e., each index value **MUST** refer to an existing vertex attribute value.

Additionally, the accessor **MUST NOT** provide the maximum possible value for its component type, i.e., 255 for _uint8_, 65535 for _uint16_, or 4294967295 for _uint32_.

**NOTE**
### Implementation Note
The maximum values unconditionally trigger primitive restart in some graphics APIs and would require client implementations to rebuild the index data.

The rest of this section uses the "`number of the primitive's vertices`" term as defined above, i.e., the value of the `count` property of the vertex indices accessor if it is defined, or the value of the `count` property of the attribute accessors otherwise. In all cases, the number of the primitive's vertices **MUST** be positive.

The primitive's vertices are connected based on the value of the enumerated `mode` property that defines the topology type of the mesh primitive. The following list provides all topology types defined by this specification. Most topology types have specific requirements for the number of the primitive's vertices.

* **Point Lists**
Each vertex defines a single point primitive, according to the equation:

  {empty}:: $P_i = { v_i }$

* **Line Strips**
The number of the primitive's vertices **MUST** be greater than or equal to two.
One line primitive is defined by each vertex and the following vertex, according to the equation:

  {empty}:: $P_i = { v_i, v_{i+1} }$

* **Line Loops**
The number of the primitive's vertices **MUST** be greater than or equal to two.
Loops are the same as line strips except that a final segment is added from the final specified vertex to the first vertex.

* **Line Lists**
The number of the primitive's vertices **MUST** be divisible by two.
Each consecutive pair of vertices defines a single line primitive, according to the equation:

  {empty}:: $P_i = { v_{2i}, v_{2i+1} }$

* **Triangle Lists**
The number of the primitive's vertices **MUST** be divisible by three.
Each consecutive set of three vertices defines a single triangle primitive, according to the equation:

  {empty}:: $P_i = { v_{3i}, v_{3i+1}, v_{3i+2} }$

* **Triangle Strips**
The number of the primitive's vertices **MUST** be greater than or equal to three.
One triangle primitive is defined by each vertex and the two vertices that follow it, according to the equation:

  {empty}:: $P_i = { v_i, v_{i+(1+i%2)}, v_{i+(2-i%2)} }$

* **Triangle Fans**
The number of the primitive's vertices **MUST** be greater than or equal to three.
Triangle primitives are defined around a shared common vertex, according to the equation:

  {empty}:: $P_i = { v_{i+1}, v_{i+2}, v_0 }$

Mesh geometry **SHOULD NOT** contain degenerate lines or triangles, i.e., lines or triangles that use the same vertex more than once per topology primitive.

#### Using Primitive Data

When positions are not specified, client implementations **SHOULD** skip primitive's rendering unless its positions are provided by other means (e.g., by an extension). This applies to both indexed and non-indexed geometry.

When normals are not specified, the mesh primitive has implicit flat normals. The provided tangents are ignored in this case and thus they **SHOULD NOT** be present.

**NOTE**
### Implementation Note
Flat normals mean that there is only one normal vector value per each rendered triangle. Depending on the mesh primitive connectivity, precomputing flat normals could require increasing the number of vertices and reassembling the mesh primitive.

When tangents are not specified and the material has a normal texture, the tangent vectors are calculated using default MikkTSpace algorithms with the vertex positions, normals (specified or generated as mentioned above), and texture coordinates associated with the normal texture.

Vertices of the same triangle **SHOULD** have equal W components of their `TANGENT` values. When vertices of the same triangle have different W values, its tangent space is considered undefined.

The bitangent vectors are computed by taking the cross product of the XYZ components of the normal and tangent vectors and multiplying that cross product against the W component of the tangent.

\vec{B} = (\vec{N_{xyz}} \times \vec{T_{xyz}}) \cdot T_w

When a `COLOR_n` attribute uses an accessor of the `"VEC3"` type, its alpha component is assumed to have a value of $1.0$.

#### Morph Targets

##### Overview

A mesh primitive **MAY** define _morph targets_.

A morph target defines an alternative state of the primitive's vertex attribute values stored as differences (deltas) between the target vertex attribute values and the original vertex attributes values.

Morph targets are specified in the primitive's `targets` array. The number of elements of the `targets` array defines the number of morph targets for the mesh primitive. Each element of that array is a non-empty JSON object that maps attribute semantic names to the indices of accessors providing the corresponding morph target difference values. Similarly to the primitive's `attributes` object, each element of the `targets` array is treated as a flat key-value storage and thus it **MUST NOT** have any nested objects or values that are not accessor references.

Vertex attribute semantic names not present in the primitive's `attributes` object **MUST NOT** be present in its morph targets. Extension-defined and application-specific attribute semantics use the same naming conventions as for the primitive's `attributes` object.

If a vertex attribute semantic name is not present in a morph target, the difference values for that vertex attribute semantic are zeros, i.e., the morph target does not modify values of that vertex attribute.

**NOTE**
### Implementation Note
This allows omitting zero-filled accessors and implies that different morph targets of the same primitive can modify different vertex attributes.

The number of morph targets of the mesh is the number of morph targets of the first mesh primitive that has morph targets. If a mesh has multiple mesh primitives, all mesh primitives of that mesh that define morph targets **MUST** have the same number of morph targets.

**NOTE**
### Implementation Note
When a mesh has a mix of mesh primitives with and without defined morph targets, the mesh primitives without morph targets can be interpreted as if they define the same number of morph targets with all difference values set to zeros.

Each morph target is applied to the mesh primitive according to the morph target's weight. When a mesh has multiple mesh primitives, the same morph target weights are used for all mesh primitives that have morph targets.

The `weights` property of the mesh, if defined, provides an array of default morph target weights; the number of elements of the `weights` array **MUST** be equal to the number of the morph targets of the mesh. If the `weights` property is not defined, the default morph target weights are zeros.

**NOTE**
### Example
The following example shows a mesh with three primitives and two morph targets. The first primitive has no morph targets and thus its vertex attributes have only one state. The second primitive defines two morph targets with difference values for both vertex attribute semantics. The third primitive defines two morph targets and each morph target provides difference values for only one vertex attribute. The mesh also defines default morph target weights.

```json
{
    "primitives": [
        {
            "attributes": {
                "POSITION": 0,
                "NORMAL": 1
            }
        },
        {
            "attributes": {
                "POSITION": 2,
                "NORMAL": 3
            },
            "targets": [
                {
                    "POSITION": 4,
                    "NORMAL": 5
                },
                {
                    "POSITION": 6,
                    "NORMAL": 7
                }
            ]
        },
        {
            "attributes": {
                "POSITION": 8,
                "COLOR_0": 9
            },
            "targets": [
                {
                    "POSITION": 10
                },
                {
                    "COLOR_0": 11
                }
            ]
        }
    ],
    "weights": [ 0.5, 1.75 ]
}
```

**NOTE**
### Implementation Note
A significant number of authoring and client implementations associate names with morph targets. While the glTF 2.0 specification currently does not provide a way to specify names, many tools add a `targetNames` array of strings to the `extras` object of the mesh containing the morph targets. The number of elements of the `targetNames` array is equal to the number of the morph targets of the mesh.

##### Difference Data Storage

The following table provides attribute semantic names that support morph targets with their compatible accessor types and effective accessor component types for the attribute semantics defined in this Specification. Any combination of types and/or effective component types not present in this table **MUST NOT** be used for attribute semantics defined in this Specification.

Future specification versions or extensions **MAY** define new attribute semantics that support morph targets.

Accessors of the _uint32_ effective component type **SHOULD NOT** be used for morph target differences, unless explicitly enabled by future specification versions or extensions.

```text
| Name         | Accessor Type(s) | Effective Component Type(s) | Description
| `POSITION`   | VEC3             | _float32_                   | XYZ vertex position displacements
| `NORMAL`     | VEC3             | _float32_                   | XYZ vertex normal displacements
| `TANGENT`    | VEC3             | _float32_                   | XYZ vertex tangent displacements
| `TEXCOORD_n` | VEC2             | _float32_ +
                                    _snorm8_ +
                                    _snorm16_ +
                                    _unorm8_ +
                                    _unorm16_                   | ST texture coordinate displacements
| `COLOR_n`    | VEC3 +
                 VEC4             | _float32_ +
                                    _snorm8_ +
                                    _snorm16_ +
                                    _unorm8_ +
                                    _unorm16_                   | RGB or RGBA color deltas
```

Client implementations **SHOULD** support at least three attributes -- `POSITION`, `NORMAL`, and `TANGENT` -- for morphing. Client implementations **MAY** optionally support morphed `TEXCOORD_n` and/or `COLOR_n` attributes.

Morph data accessed with floating-point accessors **MUST NOT** contain infinite or NaN values.

Accessors for the `POSITION` semantic **MUST** have their bounds, i.e., `min` and `max` properties, defined.

Accessors for the `TANGENT` semantic do not have the W component for handedness since handedness cannot be displaced.

All morph target accessors for a given primitive **MUST** have the same number of elements as the accessors providing original vertex attributes.

##### Applying Morph Data

Let:

- $M$ be the number of morph targets for a primitive and $m$ be the index of a morph target, $m \in [0,M\)$;
- $A_i$ be the original value of an attribute $A$ at a vertex index $i$;
- $\Delta{A}_{m,i}$ be the difference value of the attribute $A$ for the morph target $m$ at vertex index $i$;
- $W_m$ be the scalar weight for the $m$-th morph target.

Then the effective value of the vertex attribute $A$ for the vertex $i$ is computed as follows.

A'_i = A_i + \sum_{m=0}^{M-1} \Delta{A}_{m,i} \cdot W_m

If the accessor providing $A_i$ values has fewer components than are otherwise supported for the vertex attribute semantic, the omitted components are considered present with their implied values for the purpose of this computation.

**NOTE**
### Implementation Note
For example, original `COLOR_n` values stored with the `"VEC3"` type imply that their alpha values are $1.0$ and thus `COLOR_n` delta values provided by `"VEC4"` accessors are applied as if the original values also used the `"VEC4"` type.

If the accessor providing $\Delta{A}_{m,i}$ values has fewer components than are otherwise supported for the vertex attribute semantic, the omitted components are considered zeros for the purpose of this computation.

**NOTE**
### Implementation Note
For example, deltas for the `TANGENT` vertex attribute semantic do not contain the W component so morph targets do not modify tangent space handedness.

Similarly, deltas for `COLOR_n` vertex attribute semantics provided via `"VEC3"` accessors do not modify alpha components.

These computations **SHOULD** use at least 32-bit floating-point precision.

Displacements for `POSITION`, `NORMAL`, and `TANGENT` attributes are applied before any transformation matrices affecting the mesh vertices such as skinning or node transforms.

If the mesh primitive does not specify normals, i.e., if they are implicitly flat, then each morph target also has flat normals, adjusted for the vertex position deltas if necessary.

If the mesh primitive does specify normals but a morph target does not provide deltas for them, the normal vectors remain intact for that morph target.

If the tangent vectors were calculated for the mesh primitive (because they were not provided or because the provided tangent vectors were ignored), the tangent vector deltas are also calculated for each morph target using the same algorithms and vertex positions, normals, and texture coordinates with the corresponding deltas applied. The provided tangent deltas are ignored in this case and thus they **SHOULD NOT** be present.

If the mesh primitive does specify normals and tangents but a morph target does not provide tangent deltas, the tangent vectors remain intact for that morph target.

Client implementations **SHOULD** clamp all `COLOR_0` attribute components to the to $[0, 1]$ range after applying morph deltas.

The number of morph targets is not limited. Client implementations **SHOULD** support at least eight morphed attributes. This means that they **SHOULD** support eight morph targets when each morph target has one attribute, four morph targets where each morph target has two attributes, or two morph targets where each morph target has three or four attributes.

For assets that contain more morphed attributes than could be efficiently supported, client implementations **SHOULD** choose morph targets with the highest weights.

#### Skinned Mesh Primitive Attributes

A mesh primitive **MAY** define attributes used for _linear blend skinning_.

When a mesh primitive has skinning-related vertex attributes and it is instantiated by a node that references a skin object, the mesh primitive becomes skinned and its vertices are influenced by the skinning data that includes per-vertex influence information and a list of _joints_ defined by the skin object. This section describes skinning-related vertex attribute semantics; the details of skin objects and skinned mesh primitive instantiation are provided in the corresponding sections.

The `JOINTS_n` attributes provide indices of the joints that influence each vertex and `WEIGHTS_n` attributes provide weights of those joints, i.e., how strongly each joint influences the vertex. These attribute semantics are always used together, so either both `JOINTS_n` and `WEIGHTS_n` names **MUST** be present or none for any given `n`.

Each attribute pair provides up to four joint indices and their weights per vertex.

**NOTE**
### Implementation Note
The accessor type for these attribute semantics is always `"VEC4"` so a mesh primitive that uses no more than four influences per vertex would define `JOINTS_0` and `WEIGHTS_0` vertex attribute semantics, a mesh primitive that uses no more than eight influences per vertex would define `JOINTS_0`, `WEIGHTS_0`, `JOINTS_1`, and `WEIGHTS_1`, and so on.

Accessors for the `WEIGHTS_n` semantic **MUST** provide non-negative values.

Joint indices associated with non-zero weights **MUST** be unique for a given vertex. Each unused component of the joint data, i.e., associated with zero weights, **SHOULD** be set to zero.

**NOTE**
### Example
For a single vertex, let:

- `JOINTS_0` value be $\langle 0, 1, 2, 3 \rangle$;
- `JOINTS_1` value be $\langle 5, 8, 13, 0 \rangle$;
- `WEIGHTS_0` value be $\langle 0.15, 0.05, 0.2, 0.3 \rangle$;
- `WEIGHTS_1` value be $\langle 0.18, 0.02, 0.1, 0.0 \rangle$.

Then for that vertex:

- the joint $0$ has a weight of $0.15$;
- the joint $1$ has a weight of $0.05$;
- the joint $2$ has a weight of $0.2$;
- the joint $3$ has a weight of $0.3$;
- the joint $5$ has a weight of $0.18$;
- the joint $8$ has a weight of $0.02$;
- the joint $13$ has a weight of $0.1$.

As this particular vertex is influenced only by seven joints, the joint index zero is used twice: with its actual weight ($0.15$) and with zero weight (as the last component of the second pair of attributes).

If all sets of weights are provided by accessors that use the _unorm8_ or _unorm16_ effective component types, the linear sum of weights for every vertex of that mesh primitive **MUST** be exactly $1.0$ after dequantization.

**NOTE**
### Implementation Note
To confirm the linear sum of weights in this case without using floating-point math, i.e., prior to dequantization, an implementation can multiply all integer _unorm8_ values by $257$ to upscale them to the equivalent _unorm16_ values and confirm that the sum is $65535$.

For example, let

- `WEIGHTS_0` value be $\langle 1, 4, 16, 64 \rangle$ provided by a _unorm8_ accessor;
- `WEIGHTS_1` value be $\langle 640, 2080, 8200, 32770 \rangle$ provided by a _unorm16_ accessor.

Then the sum of the weights would be

\frac{85}{255}+\frac{43690}{65535} = \frac{85 \cdot 257 + 43690}{65535} = \frac{65535}{65535} = 1

If any set of weights is provided by an accessor that has a floating-point component type, the linear sum of weights for every vertex of that mesh primitive **SHOULD** be as close as reasonably possible to $1.0$. The **RECOMMENDED** epsilon value is $2 \cdot 10^{-7}$ multiplied by the number of non-zero weights per vertex.

**NOTE**
### Implementation Note
Without these requirements, vertices would be deformed significantly because the weight error would get multiplied by the joint position. For example with _unorm8_ storage, an error of $1/255$ in the weight sum would result in an unacceptably large difference in the joint position.

When using quantized component types, the weight sum may need to be renormalized after quantization during asset authoring.

Client implementations **MAY** support only a single set of up to four weights and joints, however not supporting all weight and joint sets present in the file may have an impact on the asset's appearance.

### Skins

#### Overview

glTF 2.0 mesh primitives support Linear Blend Skinning via skin objects, joint hierarchies, and designated vertex attributes.

Skins are stored in the `skins` array of the asset. Each skin contains a **REQUIRED** `joints` property that lists the indices of nodes used as joints and an **OPTIONAL** `inverseBindMatrices` property that points to an accessor with inverse bind matrix data.

The `joints` array defines mapping between skin's joint indices and glTF nodes.

If the `inverseBindMatrices` property is defined, the elements of the referenced accessor provide inverse bind matrices in the order of joints. If the `inverseBindMatrices` property is not defined, all inverse bind matrices of the skin are implicitly identity.

**NOTE**
### Example
The following example defines node 3 as the first joint and node 5 as the second joint.

The first accessor element provides an inverse bind matrix for node 3 and the second accessor element provides an inverse bind matrix for node 5. Note that these matrices are associated with those joints only within the scope of this skin object.

```json
{
    "skins": [
        {
            "joints": [ 3, 5 ],
            "inverseBindMatrices": 1
        }
    ]
}
```

The `inverseBindMatrices` property (if defined) **MUST** refer to an accessor with the `"MAT4"` type, the _float32_ effective component type, and the number of elements that is greater than or equal to the number of elements of the `joints` array. Inverse bind matrices associated with the joints, i.e., accessor elements with indices from zero to the number of joints (exclusive), **MUST NOT** contain infinite or NaN values and their fourth row **MUST** be $\langle 0, 0, 0, 1 \rangle$.

**NOTE**
### Implementation Note
Some authoring pipelines support a matrix defining how to pose the skin's geometry for use with the joints (also known as "`Bind Shape Matrix`"). Such matrix is not supported in glTF and therefore it would have to be premultiplied to mesh data or to Inverse Bind Matrices.

The `skeleton` property (if present) identifies the node that is the skeleton root of the skin. That node **MUST** be the root of all nodes listed in the `joints` array or their common ancestor.

**NOTE**
### Implementation Note
Although the `skeleton` property is not needed for computing skinning transforms, it may be used to provide a specific "`pivot point`" for the skinned geometry.

#### Joint Hierarchy

The joint hierarchy used for controlling skinned mesh pose is simply the node hierarchy, with each node designated as a _joint_ by a reference from the `joints` array.

Joints of a skin **MUST** have a common ancestor node called _common root_, which may or may not be a joint node itself. When a skin is referenced by a node within a scene, the common root **MUST** belong to the same scene.

**NOTE**
### Implementation Note
A node object does not specify whether it is a joint. Client implementations that care about this distinction may need to traverse the `skins` array first, marking each joint node.

A joint node **MAY** have other nodes attached to it, even a complete node sub graph with meshes.

**NOTE**
### Implementation Note
It's common to have an entire geometry attached to a joint node without having it being skinned (e.g., a sword attached to a hand). Note that the node transform is the local transform of the node relative to the joint, like any other node in the glTF node hierarchy as described in the Transformations section.

### Instantiation

#### Overview

A mesh is instantiated by a node's `mesh` property. The same mesh **MAY** be instantiated by multiple nodes, which **MAY** specify different transforms, morph weights, and/or skins.

**NOTE**
### Implementation Note
This example instantiates the same mesh twice: without any transforms and with the specified translation.

```json
{
    "nodes": [
        {
            "mesh": 11
        },
        {
            "mesh": 11,
            "translation": [
                -20,
                -1,
                0
            ]
        }
    ]
}
```

After applying the node's global transform, mesh vertex position values are meters.

When a mesh primitive uses any triangle-based topology (i.e., _triangle lists_, _triangle strips_, or _triangle fans_), the determinant of the node's global transform defines the winding order of the instantiated mesh primitives:
- if the determinant is a positive value, the front-facing triangles use the counterclockwise order, and the back-facing triangles use the clockwise order;
- if the determinant is a negative value, the front-facing triangles use the clockwise order, and the back-facing triangles use the counterclockwise order.

**NOTE**
### Implementation Note
Switching the winding order to clockwise enables mirroring geometry via negative scale transforms.

#### Morph Targets

When an instantiated mesh has morph targets, the node's `weights` array property overrides mesh's default morph target weights; the number of elements of that array **MUST** be equal to the number of the morph targets of the mesh. If the `weights` property is not defined, the mesh is instantiated with its default morph target weights.

**NOTE**
### Implementation Note
Default morph target weights of a mesh are either specified by the `weights` property of the mesh, if that property is defined, or zeros otherwise.

**NOTE**
### Example
The example below instantiates a Morph Target with non-default weights.

```json
{
    "nodes": [
        {
            "mesh": 11,
            "weights": [ 0, 0.5 ]
        }
    ]
}
```

#### Skinned Mesh Primitives

If a node defines the `skin` property, the mesh primitives that contain skinning-related attributes are instantiated as skinned mesh primitives. The `skin` property points to a skin object to use.

Mesh primitives that do not have skinning-related attributes are instantiated as if the `skin` property is not defined.

If none of the mesh primitives contain skinning-related attributes, the node's `skin` property **SHOULD NOT** be defined.

All joint indices provided by the `JOINTS_n` vertex attribute accessors of the skinned mesh primitives **MUST** be less than the number of elements of the `joints` array of the referenced skin object.

A skinned mesh primitive does not use the global transform of the node that instantiates the mesh. Instead, the transformation matrix is computed separately for each vertex of the mesh primitive as follows.

Let:

- $N$ be the number of joints with non-zero weights for the current vertex as derived from the skinning-related vertex attributes;
- $J_i$ be one joint index as provided by `JOINTS_n` vertex attribute accessor components, $i \in [0,N\)$;
- $W_i$ be one joint weight as provided by `WEIGHT_n` vertex attribute accessor components, $i \in [0,N\)$;
- $M_j$ be the global transformation matrix of the node associated with the joint index $j$ (as defined by the skin's `joints` property);
- $B_j$ be the inverse bind matrix associated with the joint index $j$ (as provided by the skin's `inverseBindMatrices` property).

Then the effective transformation matrix of the current vertex is computed as a weighted linear sum of the global transformation matrices of the joints premultiplied with the corresponding inverse bind matrices.

\sum_{i=0}^{N-1} W_i \cdot M_{J_i} \cdot B_{J_i}

**NOTE**
### Implementation Note
A skinned mesh primitive cannot have vertices not affected by skinning because its vertices are controlled exclusively by the joint nodes, ignoring the transform of the node that instantiates the mesh. Therefore, a vertex with all-zero joint weights would not have any applicable transformation matrix.

**NOTE**
### Example
The example below instantiates a mesh with a skin. The rotation of the node 1 and the scale of the node 2 are ignored for the skinned mesh primitives but the translation and scale parameters of nodes 3 and 4 are applied through skinning because those nodes are used as the skin's joints.

```json
{
    "nodes": [
        {
            "children": [ 1, 3 ]
        },
        {
            "children": [ 2 ],
            "rotation": [ 0.0, 1.0, 0.0, 0.0 ]
        },
        {
            "mesh": 0,
            "scale": [ 2.0, 2.0, 2.0 ],
            "skin": 0
        },
        {
            "children": [ 4 ],
            "translation": [ 0.0, 1.0, 0.0 ]
        },
        {
            "scale": [ 0.5, 0.5, 0.5 ]
        }
    ],
    "skins": [
        {
            "joints": [ 3, 4 ],
            "skeleton": 0
        }
    ]
}
```

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [Materials](Materials.md), [Scenes](Scenes.md).
