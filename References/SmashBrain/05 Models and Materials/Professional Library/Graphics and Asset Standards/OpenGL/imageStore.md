---
title: "imageStore"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/imageStore.xml"
license: "OPUBL-1.0"
---

# imageStore

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/imageStore.xml). Copyright Copyright 2011-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

imageStore — 
 write a single texel into an image

## Declaration

```c
void imageStore(gimage1D image, int P, gvec4 data);
```

```c
void imageStore(gimage2D image, ivec2 P, gvec4 data);
```

```c
void imageStore(gimage3D image, ivec3 P, gvec4 data);
```

```c
void imageStore(gimage2DRect image, ivec2 P, gvec4 data);
```

```c
void imageStore(gimageCube image, ivec3 P, gvec4 data);
```

```c
void imageStore(gbufferImage image, int P, gvec4 data);
```

```c
void imageStore(gimage1DArray image, ivec2 P, gvec4 data);
```

```c
void imageStore(gimage2DArray image, ivec3 P, gvec4 data);
```

```c
void imageStore(gimageCubeArray image, ivec3 P, gvec4 data);
```

```c
void imageStore(gimage2DMS image, ivec2 P, int sample, gvec4 data);
```

```c
void imageStore(gimage2DMSArray image, ivec3 P, int sample, gvec4 data);
```

## Parameters

**image**

Specify the image unit into which to store a texel.

**P**

Specify the coordinate at which to store the texel.

**sample**

When present, specifies the sample within the image to store into.

**data**

Specifies the data to store into the image.

## Description

`imageStore` stores `data` into the texel at the coordinate `P` from
 the image specified by `image`. For multi-sample stores, the sample number is given by `sample`. When
 `image`, `P`, and `sample` identify a valid texel, the bits
 used to represent data are converted to the format of the image unit in the manner described in of the OpenGL Specification and stored to
 the specified texel.

## Version Support

```text
 | OpenGL Shading Language Version
Function Name | 1.10 | 1.20 | 1.30 | 1.40 | 1.50 | 3.30 | 4.00 | 4.10 | 4.20 | 4.30 | 4.40 | 4.50 | 4.60
imageStore | - | - | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

imageLoad,
 imageAtomicAdd,
 imageAtomicMin,
 imageAtomicMax,
 imageAtomicAnd,
 imageAtomicOr,
 imageAtomicXor,
 imageAtomicExchange,
 imageAtomicCompSwap

## Copyright

Copyright 2011-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [imageAtomicCompSwap](imageAtomicCompSwap.md).
