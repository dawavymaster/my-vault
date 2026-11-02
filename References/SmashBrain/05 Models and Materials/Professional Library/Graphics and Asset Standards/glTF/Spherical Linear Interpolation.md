---
title: "Spherical Linear Interpolation"
tags: ["graphics-reference", "gltf", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/glTF/blob/7cee0fcddd5730e90d488bfb5aa2e52171483dde/specification/2.0/Specification.adoc"
license: "CC-BY-4.0"
---

# Spherical Linear Interpolation

> **Applicability:** Asset-interchange reference; exporter/importer support must be verified in the current tools.

Source: [pinned upstream entry](https://github.com/KhronosGroup/glTF/blob/7cee0fcddd5730e90d488bfb5aa2e52171483dde/specification/2.0/Specification.adoc). Copyright 2013–2026 The Khronos Group Inc. and glTF contributors. Source-markup adaptation under CC-BY-4.0; not an official ratified publication.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

This mode is used when the animation sampler interpolation mode is set to `LINEAR` and the animated property is `rotation`, i.e., values of the animated property are unit quaternions.

Let
[none]
* $a = \arccos(|v_k \cdot v_{k+1}|)$ be the arccosine of the absolute value of the dot product of two consecutive quaternions;
* $s = \frac{v_k \cdot v_{k+1}}{|v_k \cdot v_{k+1}|}$ be the sign of the dot product of two consecutive quaternions.

The interpolated sampler value $v_t$ at the timestamp $t_c$ is computed as follows.

v_t = \frac{\sin(a \cdot (1 - t))}{\sin(a)} \cdot v_k + s \cdot \frac{\sin(a \cdot t)}{\sin(a)} \cdot v_{k+1}

**NOTE**
### Implementation Note
Using the dot product's absolute value for computing $a$ and multiplying $v_{k+1}$ by the dot product's sign ensure that the spherical interpolation follows the short path along the great circle defined by the two quaternions.

Implementations **MAY** approximate these equations to reach application-specific accuracy and/or performance targets.

**NOTE**
### Implementation Note
When $a$ is close to zero, spherical linear interpolation turns into regular linear interpolation.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).
