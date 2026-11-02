---
title: "glGenTransformFeedbacks"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glGenTransformFeedbacks.xml"
license: "OPUBL-1.0"
---

# glGenTransformFeedbacks

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glGenTransformFeedbacks.xml). Copyright Copyright 2010-2015 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glGenTransformFeedbacks — 
 reserve transform feedback object names

## C Specification

```c
void glGenTransformFeedbacks(GLsizei n, GLuint *ids);
```

## Parameters

**n**

Specifies the number of transform feedback object names to reserve.

**ids**

Specifies an array of into which the reserved names will be written.

## Description

`glGenTransformFeedbacks` returns `n` transform feedback object names in `ids`.
 There is no guarantee that the names form a contiguous set of integers; however, it is guaranteed that none of the returned names
 was in use immediately before the call to `glGenTransformFeedbacks`.

Transform feedback object names returned by a call to `glGenTransformFeedbacks` are not returned by subsequent calls, unless
 they are first deleted with glDeleteTransformFeedbacks.

The names returned in `ids` are marked as used, for the purposes of `glGenTransformFeedbacks` only,
 but they acquire state and type only when they are first bound.

## Associated Gets

glGet with argument `GL_TRANSFORM_FEEDBACK_BINDING`

glIsTransformFeedback

## API Version Support

```text
 | OpenGL ES API Version
Function Name | 2.0 | 3.0 | 3.1 | 3.2
glGenTransformFeedbacks | - | ✔ | ✔ | ✔
```

## See Also

glDeleteTransformFeedbacks,
 glBindTransformFeedback,
 glIsTransformFeedback,
 glBeginTransformFeedback,
 glPauseTransformFeedback,
 glResumeTransformFeedback,
 glEndTransformFeedback

## Copyright

Copyright 2010-2015 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glBeginTransformFeedback](glBeginTransformFeedback.md), [glBindTransformFeedback](glBindTransformFeedback.md), [glDeleteTransformFeedbacks](glDeleteTransformFeedbacks.md), [glGet](glGet.md).
