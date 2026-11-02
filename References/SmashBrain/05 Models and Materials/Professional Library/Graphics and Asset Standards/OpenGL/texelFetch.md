---
title: "texelFetch"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/texelFetch.xml"
license: "OPUBL-1.0"
---

# texelFetch

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/texelFetch.xml). Copyright Copyright 2011-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

texelFetch — 
 perform a lookup of a single texel within a texture

## Declaration

```c
gvec4 texelFetch(gsampler1D sampler, int P, int lod);
```

```c
gvec4 texelFetch(gsampler2D sampler, ivec2 P, int lod);
```

```c
gvec4 texelFetch(gsampler3D sampler, ivec3 P, int lod);
```

```c
gvec4 texelFetch(gsampler2DRect sampler, ivec2 P);
```

```c
gvec4 texelFetch(gsampler1DArray sampler, ivec2 P, int lod);
```

```c
gvec4 texelFetch(gsampler2DArray sampler, ivec3 P, int lod);
```

```c
gvec4 texelFetch(gsamplerBuffer sampler, int P);
```

```c
gvec4 texelFetch(gsampler2DMS sampler, ivec2 P, int sample);
```

```c
gvec4 texelFetch(gsampler2DMSArray sampler, ivec3 P, int sample);
```

## Parameters

**sampler**

Specifies the sampler to which the texture from which texels will be retrieved is bound.

**P**

Specifies the texture coordinates at which texture will be sampled.

**lod**

If present, specifies the level-of-detail within the texture from which the texel will be fetched.

**sample**

For multisampled fetches, specifies which sample within the texel from which will be returned.

## Description

`texelFetch` performs a lookup of a single texel from texture coordinate `P`
 in the texture bound to `sampler`. The array layer is specified in the last component of
 `P` for array forms. The `lod` parameter (if present) specifies the level-of-detail
 from which the texel will be fetched. The `sample` specifies which sample within the texel will be
 returned when reading from a multi-sample texure.

## Version Support

```text
 | OpenGL Shading Language Version
Function Name | 1.10 | 1.20 | 1.30 | 1.40 | 1.50 | 3.30 | 4.00 | 4.10 | 4.20 | 4.30 | 4.40 | 4.50 | 4.60
texelFetch | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
texelFetch (gsampler2DRect, gsamplerBuffer) | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
texelFetch (gsampler2DMS, gsampler2DMSArray) | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

texelFetch,
 texture,
 textureGather,
 textureGatherOffset,
 textureGatherOffsets,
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
 textureQueryLod,
 textureSize

## Copyright

Copyright 2011-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [texture](texture.md), [textureGather](textureGather.md), [textureGatherOffset](textureGatherOffset.md), [textureGatherOffsets](textureGatherOffsets.md), [textureGrad](textureGrad.md), [textureLod](textureLod.md), [textureOffset](textureOffset.md), [textureProj](textureProj.md), [textureProjGrad](textureProjGrad.md), [textureProjGradOffset](textureProjGradOffset.md), [textureProjLod](textureProjLod.md), [textureProjLodOffset](textureProjLodOffset.md), [textureProjOffset](textureProjOffset.md), [textureQueryLod](textureQueryLod.md), [textureSize](textureSize.md).
