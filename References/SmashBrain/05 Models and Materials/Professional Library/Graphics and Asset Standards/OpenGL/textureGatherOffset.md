---
title: "textureGatherOffset"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/textureGatherOffset.xml"
license: "OPUBL-1.0"
---

# textureGatherOffset

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/textureGatherOffset.xml). Copyright Copyright 2011-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

textureGatherOffset — 
 gathers four texels from a texture with offset

## Declaration

```c
gvec4 textureGatherOffset(gsampler2D sampler, vec2 P, ivec2 offset, [int comp]);
```

```c
gvec4 textureGatherOffset(gsampler2DArray sampler, vec3 P, ivec2 offset, [int comp]);
```

```c
gvec4 textureGatherOffset(gsampler2DRect sampler, vec3 P, ivec2 offset, [int comp]);
```

```c
vec4 textureGatherOffset(sampler2DShadow sampler, vec2 P, float refZ, ivec2 offset);
```

```c
vec4 textureGatherOffset(sampler2DArrayShadow sampler, vec3 P, float refZ, ivec2 offset);
```

```c
vec4 textureGatherOffset(sampler2DRectShadow sampler, vec2 P, float refZ, ivec2 offset);
```

## Parameters

**sampler**

Specifies the sampler to which the texture from which texels will be retrieved is bound.

**P**

Specifies the texture coordinates at which texture will be sampled.

**comp**

Specifies the component of the source texture that will be used to generate the resulting vector.

**refZ**

Specifies the reference Z value used in the comparison for shadow forms.

**offset**

Specifies the offset from the specified texture coordinate `P` from which the texels will be gathered.

## Description

`textureGatherOffset` returns the value:

```text
vec4(Sample_i0_j1(P + offset, base).comp,
 Sample_i1_j1(P + offset, base).comp,
 Sample_i1_j0(P + offset, base).comp,
 Sample_i0_j0(P + offset, base).comp);
```

It perfoms as textureGather but with `offset`
 applied as described in textureOffset, except that the
 implementation-dependent minimum and maximum offset values are given by `GL_MIN_PROGRRAM_TEXTURE_GATHER_OFFSET`
 and `GL_MAX_PROGRAM_TEXTURE_GATHER_OFFSET`, respectively.

If specified, the value of `comp` must be a constant integer expression with a value
 of 0, 1, 2, or 3, identifying the x, y, z or w component of the four-component vector lookup result for each
 texel, respectively. If `comp` is not specified, it is treated as 0, selecting the x
 component of each texel to generate the result.

## Version Support

```text
 | OpenGL Shading Language Version
Function Name | 1.10 | 1.20 | 1.30 | 1.40 | 1.50 | 3.30 | 4.00 | 4.10 | 4.20 | 4.30 | 4.40 | 4.50 | 4.60
textureGatherOffset | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

texelFetch,
 texelFetchOffset,
 texture,
 textureGather,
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

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [texelFetch](texelFetch.md), [texelFetchOffset](texelFetchOffset.md), [texture](texture.md), [textureGather](textureGather.md), [textureGatherOffsets](textureGatherOffsets.md), [textureGrad](textureGrad.md), [textureLod](textureLod.md), [textureOffset](textureOffset.md), [textureProj](textureProj.md), [textureProjGrad](textureProjGrad.md), [textureProjGradOffset](textureProjGradOffset.md), [textureProjLod](textureProjLod.md), [textureProjLodOffset](textureProjLodOffset.md), [textureProjOffset](textureProjOffset.md), [textureQueryLod](textureQueryLod.md), [textureSize](textureSize.md).
