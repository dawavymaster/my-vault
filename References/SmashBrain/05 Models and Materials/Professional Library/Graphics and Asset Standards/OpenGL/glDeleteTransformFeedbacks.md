---
title: "glDeleteTransformFeedbacks"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glDeleteTransformFeedbacks.xml"
license: "OPUBL-1.0"
---

# glDeleteTransformFeedbacks

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/glDeleteTransformFeedbacks.xml). Copyright Copyright 2010-2015 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glDeleteTransformFeedbacks — 
 delete transform feedback objects

## C Specification

```c
void glDeleteTransformFeedbacks(GLsizei n, const GLuint *ids);
```

## Parameters

**n**

Specifies the number of transform feedback objects to delete.

**ids**

Specifies an array of names of transform feedback objects to delete.

## Description

`glDeleteTransformFeedbacks` deletes the `n` transform feedback objects
 whose names are stored in the array `ids`. Unused names in `ids`
 that have been marked as used for the purposes of glGenTransformFeedbacks,
 are marked as unused again. Unused names in `ids` are
 ignored, as is the name zero. After a transform feedback object is deleted, its name is again unused and it
 has no contents. If an active transform feedback object is deleted, its name immediately becomes unused, but
 the underlying object is not deleted until it is no longer active.

## Associated Gets

glGet with argument `GL_TRANSFORM_FEEDBACK_BINDING`

## API Version Support

```text
 | OpenGL ES API Version
Function Name | 2.0 | 3.0 | 3.1 | 3.2
glDeleteTransformFeedbacks | - | ✔ | ✔ | ✔
```

## See Also

glGenTransformFeedbacks,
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

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glBeginTransformFeedback](glBeginTransformFeedback.md), [glBindTransformFeedback](glBindTransformFeedback.md), [glGenTransformFeedbacks](glGenTransformFeedbacks.md), [glGet](glGet.md).
