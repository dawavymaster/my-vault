---
title: "Cameras"
tags: ["graphics-reference", "gltf", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/glTF/blob/7cee0fcddd5730e90d488bfb5aa2e52171483dde/specification/2.0/Specification.adoc"
license: "CC-BY-4.0"
---

# Cameras

> **Applicability:** Asset-interchange reference; exporter/importer support must be verified in the current tools.

Source: [pinned upstream entry](https://github.com/KhronosGroup/glTF/blob/7cee0fcddd5730e90d488bfb5aa2e52171483dde/specification/2.0/Specification.adoc). Copyright 2013–2026 The Khronos Group Inc. and glTF contributors. Source-markup adaptation under CC-BY-4.0; not an official ratified publication.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

### Overview

Cameras are stored in the asset's `cameras` array. Each camera defines a `type` property that designates the type of projection (perspective or orthographic), and either a `perspective` or `orthographic` property that defines the details. A camera is instantiated within a node using the `camera` property of the node.

A camera object defines the projection matrix that transforms scene coordinates from the view space to the clip space.

A node containing the `camera` property instantiates a camera with that projection matrix and defines the associated view matrix that transforms scene coordinates from the global space to the view space.

### View Matrix

A camera is defined such that the local +X axis is to the right, the "`lens`" looks towards the local -Z axis, and the top of the camera is aligned with the local +Y axis.

The node that instantiates a camera defines the view matrix iff its global transformation matrix conforms to all of the following conditions:

- none of the first three columns is all-zeros;
- the determinant of the upper-left 3x3 matrix formed by dividing each matrix element by the length of its column is close to positive one.

**NOTE**
### Implementation Note
These conditions ensure that the rotation component can be unambiguously extracted from the matrix assuming that all scale factors are positive.

The view matrix is then derived from the rotation and translation components of the node's transformation matrix. If the node's global transform is identity, the location of the camera is at the origin.

If the node's global transformation matrix does not conform to any of the conditions above, the view matrix is undefined.

### Projection Matrices

#### Overview

The projection can be perspective or orthographic.

There are two subtypes of perspective projections: finite and infinite. When the `zfar` property is undefined, the camera defines an infinite projection. Otherwise, the camera defines a finite projection.

**NOTE**
### Example
The following example defines two perspective cameras with supplied values for Y field of view, aspect ratio, and clipping information.

```json
{
    "cameras": [
        {
            "name": "Finite perspective camera",
            "type": "perspective",
            "perspective": {
                "aspectRatio": 1.5,
                "yfov": 0.660593,
                "zfar": 100,
                "znear": 0.01
            }
        },
        {
            "name": "Infinite perspective camera",
            "type": "perspective",
            "perspective": {
                "aspectRatio": 1.5,
                "yfov": 0.660593,
                "znear": 0.01
            }
        }
    ]
}
```

The effective projection matrices would heavily depend on the implementation details, in particular the clip space conventions, such as the range (zero-to-one or minus-one-to-one) and direction of the Z axis.

**NOTE**
### Implementation Note
When the aspect ratio derived from the camera properties (regardless of the camera type) does not match the aspect ratio of the current viewport, client implementations are free to use any context-appropriate content adaptation, such as cropping and/or uniform scaling. It is generally not recommended to perform non-uniform scaling ("`stretching`") as that would distort the content.

#### Infinite Perspective Projection

The infinite perspective projection is defined by the effective aspect ratio (width over height) and the `yfov` and `znear` properties that represent the vertical field of view in radians and the distance to the near clipping plane, respectively. The far clipping plane is at infinity.

If the `aspectRatio` property is present, it defines the effective aspect ratio. If the `aspectRatio` property is not present, the effective aspect ratio is equal to the aspect ratio of the viewport.

The values of the properties mentioned in this section **MUST** be greater than zero.

#### Finite Perspective Projection

The finite perspective projection is defined by the effective aspect ratio (width over height) and the `yfov`, `znear`, and `zfar` properties that represent the vertical field of view in radians, the distance to the near clipping plane, and the distance to the far clipping plane, respectively.

If the `aspectRatio` property is present, it defines the effective aspect ratio. If the `aspectRatio` property is not present, the effective aspect ratio is equal to the aspect ratio of the viewport.

The values of the properties mentioned in this section **MUST** be greater than zero.

The value of the `zfar` property **MUST** be greater than the value of the `znear` property.

#### Orthographic Projection

The orthographic projection is defined by the `xmag`, `ymag`, `znear`, and `zfar` properties that represent the horizontal magnification factor (half of the orthographic width), the vertical magnification factor (half of the orthographic height), the distance to the near clipping plane, and the distance to the far clipping plane, respectively.

The values of the `xmag` and `ymag` properties **SHOULD** be positive and they **MUST NOT** be zeros.

The value of the `znear` property **MUST** greater than or equal to zero.

The value of the `zfar` property **MUST** be greater than zero and greater than the value of the `znear` property.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
