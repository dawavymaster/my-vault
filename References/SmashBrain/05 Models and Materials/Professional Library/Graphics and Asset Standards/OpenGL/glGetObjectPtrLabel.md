---
title: "glGetObjectPtrLabel"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetObjectPtrLabel.xml"
license: "OPUBL-1.0"
---

# glGetObjectPtrLabel

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/glGetObjectPtrLabel.xml). Copyright Copyright 2013-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

glGetObjectPtrLabel — 
 retrieve the label of a sync object identified by a pointer

## C Specification

```c
void glGetObjectPtrLabel(void * ptr, GLsizei bufSize, GLsizei * length, char * label);
```

## Parameters

**ptr**

The name of the sync object whose label to retrieve.

**bufSize**

The length of the buffer whose address is in `label`.

**length**

The address of a variable to receive the length of the object label.

**label**

The address of a string that will receive the object label.

## Description

`glGetObjectPtrLabel` retrieves the label of the sync object identified by
 `ptr`.

`label` is the address of a string that will be used to store the object label.
 `bufSize` specifies the number of characters in the array identified by `label`.
 `length` contains the address of a variable which will receive the number of characters in the object label.
 If `length` is NULL, then it is ignored and no data is written. Likewise, if `label`
 is NULL, or if `bufSize` is zero then no data is written to `label`.

## Errors

`GL_INVALID_ENUM` is generated if `identifier`
 is not one of the accepted object types.

`GL_INVALID_VALUE` is generated if `ptr`
 is not the name of an existing sync object.

`GL_INVALID_VALUE` is generated if `bufSize` is
 zero.

If not NULL, `length` and `label` should be addresses
 to which the client has write access, otherwise undefined behavior, including process termination
 may occur.

## Associated Gets

glGet with argument `GL_MAX_LABEL_LENGTH`.

## Version Support

```text
 | OpenGL Version
Function / Feature Name | 2.0 | 2.1 | 3.0 | 3.1 | 3.2 | 3.3 | 4.0 | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 4.6
glGetObjectPtrLabel | - | - | - | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔
```

## See Also

glPushDebugGroup,
 glPopDebugGroup,
 glObjectLabel,
 glGetObjectLabel.

## Copyright

Copyright 2013-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [glGet](glGet.md), [glGetObjectLabel](glGetObjectLabel.md), [glObjectLabel](glObjectLabel.md), [glPushDebugGroup](glPushDebugGroup.md).
