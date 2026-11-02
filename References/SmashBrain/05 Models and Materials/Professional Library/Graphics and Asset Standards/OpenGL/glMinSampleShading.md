---
title: "glMinSampleShading"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMinSampleShading.xml"
license: "OPUBL-1.0"
---

# glMinSampleShading

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glMinSampleShading.xml). Copyright Copyright 2011-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glMinSampleShading — 
 specifies minimum rate at which sample shading takes place

## C Specification

```c
void glMinSampleShading(GLfloat value);
```

## Parameters

**value**

Specifies the rate at which samples are shaded within each covered pixel.

## Description

`glMinSampleShading` specifies the rate at which samples are shaded within
 a covered pixel. Sample-rate shading is enabled by calling glEnable
 with the parameter `GL_SAMPLE_SHADING`. If `GL_MULTISAMPLE`
 or `GL_SAMPLE_SHADING` is disabled, sample shading has no effect.
 Otherwise, an implementation must provide at least as many unique color values for
 each covered fragment as specified by `value` times `samples` where
 `samples` is the value of `GL_SAMPLES` for the current
 framebuffer. At least 1 sample for each covered fragment is generated.

A `value` of 1.0 indicates that each sample in the framebuffer should be
 independently shaded. A `value` of 0.0 effectively allows the GL to ignore
 sample rate shading. Any value between 0.0 and 1.0 allows the GL to shade only a subset
 of the total samples within each covered fragment. Which samples are shaded and the algorithm
 used to select that subset of the fragment's samples is implementation dependent.

## Notes

The type of the `value` parameter was
 changed from GLclampf to GLfloat. This change is transparent
 to user code and is described in detail on the
 removedTypes
 page.

## Errors

None.

## Associated Gets

glGet with argument `GL_MIN_SAMPLE_SHADING`.

glGet with argument `GL_SAMPLES`.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glMinSampleShading | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

removedTypes

## Copyright

Copyright 2011-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glEnable](glEnable.md), [glGet](glGet.md), [removedTypes](removedTypes.md).
