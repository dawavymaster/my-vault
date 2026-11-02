---
title: "atomicExchange"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/atomicExchange.xml"
license: "OPUBL-1.0"
---

# atomicExchange

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/atomicExchange.xml). Copyright Copyright 2011-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

atomicExchange — 
 perform an atomic exchange operation to a variable

## Declaration

```c
int atomicExchange(inout int mem, int data);
```

```c
uint atomicExchange(inout uint mem, uint data);
```

## Parameters

**mem**

The variable to use as the target of the operation.

**data**

The data to be exchanged with `mem`.

## Description

`atomicExchange` performs an atomic exhange of `data` with the contents of
 `mem`. The content of `data` is written into `mem` and the original contents of `mem`
 are returned. The contents of the memory being updated by the atomic operation are
 guaranteed not to be modified by any other assignment or atomic memory function in any shader
 invocation between the time the original value is read and the time the new value is written.

Atomic memory functions are supported only for a limited set of variables. A shader will fail to compile
 if the value passed to the mem argument of an atomic memory function does not correspond to a buffer or
 shared variable. It is acceptable to pass an element of an array or a single component of a vector to the
 mem argument of an atomic memory function, as long as the underlying array or vector is a buffer or
 shared variable.

## Version Support

```text
 | OpenGL Shading Language Version
Function Name | 1.10 | 1.20 | 1.30 | 1.40 | 1.50 | 3.30 | 4.00 | 4.10 | 4.20 | 4.30 | 4.40 | 4.50 | 4.60
atomicExchange | - | - | - | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔
```

## See Also

atomicAdd,
 atomicAnd,
 atomicOr,
 atomicXor,
 atomicMin,
 atomicMax,
 atomicCompSwap

## Copyright

Copyright 2011-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [atomicAdd](atomicAdd.md), [atomicAnd](atomicAnd.md), [atomicCompSwap](atomicCompSwap.md), [atomicMax](atomicMax.md), [atomicMin](atomicMin.md), [atomicOr](atomicOr.md), [atomicXor](atomicXor.md).
