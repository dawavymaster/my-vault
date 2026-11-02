---
title: "memoryBarrier"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/memoryBarrier.xml"
license: "OPUBL-1.0"
---

# memoryBarrier

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/memoryBarrier.xml). Copyright Copyright 2011-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

memoryBarrier — 
 controls the ordering of memory transactions issued by a single shader invocation

## Declaration

```c
void memoryBarrier(void);
```

## Description

`memoryBarrier` waits on the completion of all memory accesses resulting from the use of
 image variables or atomic counters and then returns with no other effect. When this function returns, the
 results of any memory stores performed using coherent variables performed prior to the call will be visible
 to any future coherent memory access to the same addresses from other shader invocations. In particular,
 the values written this way in one shader stage are guaranteed to be visible to coherent memory accesses
 performed by shader invocations in subsequent stages when those invocations were triggered by the
 execution of the original shader invocation (e.g., fragment shader invocations for a primitive resulting
 from a particular geometry shader invocation).

## Version Support

```text
 | OpenGL Shading Language Version
Function Name | 1.10 | 1.20 | 1.30 | 1.40 | 1.50 | 3.30 | 4.00 | 4.10 | 4.20 | 4.30 | 4.40 | 4.50 | 4.60
memoryBarrier | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

imageLoad,
 imageStore,
 imageAtomicAdd,
 imageAtomicMin,
 imageAtomicMax,
 imageAtomicXor,
 imageAtomicOr,
 imageAtomicAnd,
 imageAtomicExchange,
 imageAtomicCompSwap,
 groupMemoryBarrier,
 memoryBarrierImage,
 memoryBarrierBuffer,
 memoryBarrierShared

## Copyright

Copyright 2011-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [imageAtomicCompSwap](imageAtomicCompSwap.md), [imageStore](imageStore.md), [memoryBarrierBuffer](memoryBarrierBuffer.md), [memoryBarrierImage](memoryBarrierImage.md), [memoryBarrierShared](memoryBarrierShared.md).
