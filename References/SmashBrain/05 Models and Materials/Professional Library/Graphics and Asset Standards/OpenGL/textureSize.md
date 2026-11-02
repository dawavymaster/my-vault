---
title: "textureSize"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/textureSize.xml"
license: "OPUBL-1.0"
---

# textureSize

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/es3/textureSize.xml). Copyright Copyright 2011-2015 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

textureSize — 
 retrieve the dimensions of a level of a texture

## Declaration

```c
ivec2 textureSize(gsampler2D sampler, int lod);
```

```c
ivec3 textureSize(gsampler3D sampler, int lod);
```

```c
ivec2 textureSize(gsamplerCube sampler, int lod);
```

```c
ivec2 textureSize(sampler2DShadow sampler, int lod);
```

```c
ivec2 textureSize(samplerCubeShadow sampler, int lod);
```

```c
ivec3 textureSize(gsampler2DArray sampler, int lod);
```

```c
ivec3 textureSize(sampler2DArrayShadow sampler, int lod);
```

```c
ivec3 textureSize(gsamplerCubeArray sampler, int lod);
```

```c
ivec3 textureSize(samplerCubeArrayShadow sampler, int lod);
```

```c
ivec2 textureSize(sampler2DMS sampler);
```

```c
ivec3 textureSize(sampler2DMSArray sampler);
```

```c
int textureSize(gsamplerBuffer sampler);
```

## Parameters

**sampler**

Specifies the sampler to which the texture whose dimensions to retrieve is bound.

**lod**

Specifies the level of the texture for which to retrieve the dimensions.

## Description

`textureSize` returns the dimensions of level `lod` (if present)
 of the texture bound to `sampler`. The components in the return value are filled in,
 in order, with the width, height and depth of the texture. For the array forms, the last component of the
 return value is the number of layers in the texture array. The return values are returned as highp ints.

## Version Support

```text
 | OpenGL ES Shading Language Version
Function Name | 1.00 | 3.00 | 3.10 | 3.20
textureSize | - | ✔ | ✔ | ✔
textureSize (gsampler2DMS) | - | - | ✔ | ✔
textureSize (gsampler2DMSArray, gsamplerCubeArray, samplerCubeArrayShadow, gsamplerBuffer) | - | - | - | ✔
```

## See Also

texelFetch,
 texelFetchOffset,
 texture,
 textureGrad,
 textureGradOffset,
 textureLod,
 textureLodOffset,
 textureOffset,
 textureProj,
 textureProjGrad,
 textureProjGradOffset,
 textureProjLod,
 textureProjLodOffset,
 textureProjOffset,

## Copyright

Copyright 2011-2015 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [texelFetch](texelFetch.md), [texelFetchOffset](texelFetchOffset.md), [texture](texture.md), [textureGrad](textureGrad.md), [textureLod](textureLod.md), [textureOffset](textureOffset.md), [textureProj](textureProj.md), [textureProjGrad](textureProjGrad.md), [textureProjGradOffset](textureProjGradOffset.md), [textureProjLod](textureProjLod.md), [textureProjLodOffset](textureProjLodOffset.md), [textureProjOffset](textureProjOffset.md).
