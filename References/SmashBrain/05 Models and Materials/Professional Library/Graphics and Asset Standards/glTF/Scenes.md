---
title: "Scenes"
tags: ["graphics-reference", "gltf", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/glTF/blob/7cee0fcddd5730e90d488bfb5aa2e52171483dde/specification/2.0/Specification.adoc"
license: "CC-BY-4.0"
---

# Scenes

> **Applicability:** Asset-interchange reference; exporter/importer support must be verified in the current tools.

Source: [pinned upstream entry](https://github.com/KhronosGroup/glTF/blob/7cee0fcddd5730e90d488bfb5aa2e52171483dde/specification/2.0/Specification.adoc). Copyright 2013–2026 The Khronos Group Inc. and glTF contributors. Source-markup adaptation under CC-BY-4.0; not an official ratified publication.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

### Overview

glTF 2.0 assets **MAY** contain zero or more _scenes_, the set of visual objects to render. Scenes are defined in a `scenes` array. All nodes listed in `scene.nodes` array **MUST** be root nodes, i.e., they **MUST NOT** be listed in a `node.children` array of any node. The same root node **MAY** appear in multiple scenes.

An additional root-level property, `scene` (note singular), identifies which of the scenes in the array **SHOULD** be displayed at load time. When `scene` is undefined, client implementations **MAY** delay rendering until a particular scene is requested.

A glTF asset that does not contain any scenes **SHOULD** be treated as a library of individual entities such as materials or meshes.

The following example defines a glTF asset with a single scene that contains a single node.

```json
{
    "nodes": [
        {
            "name": "singleNode"
        }
    ],
    "scenes": [
        {
            "name": "singleScene",
            "nodes": [
                0
            ]
        }
    ],
    "scene": 0
}
```

### Nodes and Hierarchy

glTF assets **MAY** define _nodes_, that is, the objects comprising the scene to render.

Nodes **MAY** have transform properties, as described later.

Nodes are organized in a parent-child hierarchy known informally as the _node hierarchy_. A node is called a _root node_ when it doesn't have a parent.

The node hierarchy **MUST** be a set of disjoint strict trees. That is node hierarchy **MUST NOT** contain cycles and each node **MUST** have zero or one parent node.

A node lists its children node indices in the `children` array property. Each of those nodes could in turn have its own children, creating a hierarchy of nodes.

**NOTE**
### Example
In the following example, the node named `Car` has four children each of which has one child node.

```json
{
    "nodes": [
        {
            "name": "Car",
            "children": [1, 2, 3, 4]
        },
        {
            "name": "wheel_1",
            "children": [5]
        },
        {
            "name": "wheel_2",
            "children": [6]
        },
        {
            "name": "wheel_3",
            "children": [7]
        },
        {
            "name": "wheel_4",
            "children": [8]
        },
        {
            "name": "tire_1"
        },
        {
            "name": "tire_2"
        },
        {
            "name": "tire_3"
        },
        {
            "name": "tire_4"
        }
    ]
}
```

### Transformations

By default, a node's local space transform is identity.

Any node **MAY** define a local space transform either by supplying a precomputed transformation matrix in the `matrix` property, or any of `translation`, `rotation`, and `scale`  properties (also known as _TRS properties_). _Translation_ and _scale_ are 3D vectors in the local coordinate system; _rotation_ is a quaternion value stored in XYZW order where W is the scalar. If defined, the rotation quaternion **MUST** be unit.

When the `matrix` property is not defined, the local transform is computed from the TRS properties as follows, where

- $t_x$, $t_y$, and $t_z$ are the translation vector components;
- $r_x$, $r_y$, $r_z$, and $r_w$ are the rotation quaternion components;
- $s_x$, $s_y$, and $s_z$ are the scale vector components.

[stem]
((s_x * (1 - 2(r_y^2 + r_z^2)), s_y * 2(r_xr_y - r_zr_w),     s_z * 2(r_xr_z + r_yr_w),     t_x),
 (s_x * 2(r_xr_y + r_zr_w),     s_y * (1 - 2(r_x^2 + r_z^2)), s_z * 2(r_yr_z - r_xr_w),     t_y),
 (s_x * 2(r_xr_z - r_yr_w),     s_y * 2(r_yr_z + r_xr_w),     s_z * (1 - 2(r_x^2 + r_y^2)), t_z),
 (0, 0, 0, 1))

When the `matrix` property is defined, it **MUST** be decomposable to TRS properties, i.e., the specified matrix **MUST** conform to the following conditions:

- the last row is $(0, 0, 0, 1)$;
- none of the first three columns is all-zeros;
- the absolute value of the determinant of the upper-left 3x3 matrix formed by dividing each matrix element by the length of its column is close to positive one.

**NOTE**
### Implementation Note
These conditions ensure that the matrix has the following properties:

- the matrix does not contain shear or perspective transforms;
- decomposing the matrix into TRS properties and composing them back would produce nearly the same matrix, subject to floating-point precision.

The `matrix` property cannot represent zero scale; assets would need to use the explicit `scale` property for that.

The global transformation matrix of a node is the product of the global transformation matrix of its parent node and its own local transformation matrix. When the node has no parent node, its global transformation matrix is identical to its local transformation matrix.

**NOTE**
### Example
In the example below, a node named `Box` defines non-default rotation and translation.

```json
{
    "nodes": [
        {
            "name": "Box",
            "rotation": [
                0,
                0,
                0,
                1
            ],
            "scale": [
                1,
                1,
                1
            ],
            "translation": [
                -17.7082,
                -11.4156,
                2.0922
            ]
        }
    ]
}
```

The next example defines the transform for a node with attached camera using the `matrix` property rather than using the individual TRS values:

```json
{
    "nodes": [
        {
            "name": "node-camera",
            "camera": 1,
            "matrix": [
                -0.99975,
                -0.00679829,
                0.0213218,
                0,
                0.00167596,
                0.927325,
                0.374254,
                0,
                -0.0223165,
                0.374196,
                -0.927081,
                0,
                -0.0115543,
                0.194711,
                -0.478297,
                1
            ]
        }
    ]
}
```

Computing local and global transformation matrices **SHOULD** be done in double precision.

**NOTE**
### Implementation Note
Keeping double precision for intermediate values usually helps with preventing visual artifacts that could be caused by specific combinations of vertex data and/or node transforms. Since most GPUs do not directly support double-precision data, final values might still be truncated to single precision prior to rendering.

**NOTE**
### Implementation Note
When the scale is zero on all three axes (by node transform or by animated scale), implementations are free to optimize away rendering of the node's mesh, and all of the node's children's meshes. This provides a mechanism to animate visibility. Skinned meshes must not use this optimization unless all of the joints in the skin are scaled to zero simultaneously.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
