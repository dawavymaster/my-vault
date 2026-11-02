---
title: "textureOffset"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/textureOffset.xml"
license: "OPUBL-1.0"
---

# textureOffset

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/textureOffset.xml). Copyright Copyright 2011-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

textureOffset — 
 perform a texture lookup with offset

## Declaration

```c
gvec4 textureOffset(gsampler1D sampler, float P, int offset, [float bias]);
```

```c
gvec4 textureOffset(gsampler2D sampler, vec2 P, ivec2 offset, [float bias]);
```

```c
gvec4 textureOffset(gsampler3D sampler, vec3 P, ivec3 offset, [float bias]);
```

```c
gvec4 textureOffset(gsampler2DRect sampler, vec2 P, ivec2 offset);
```

```c
float textureOffset(sampler2DRectShadow sampler, vec3 P, ivec2 offset);
```

```c
float textureOffset(sampler1DShadow sampler, vec3 P, int offset, [float bias]);
```

```c
float textureOffset(sampler2DShadow sampler, vec4 P, ivec2 offset, [float bias]);
```

```c
gvec4 textureOffset(gsampler1DArray sampler, vec2 P, int offset, [float bias]);
```

```c
gvec4 textureOffset(gsampler2DArray sampler, vec3 P, ivec2 offset, [float bias]);
```

```c
float textureOffset(sampler1DArrayShadow sampler, vec3 P, int offset);
```

```c
float textureOffset(sampler2DArrayShadow sampler, vec4 P, vec2 offset);
```

## Parameters

**sampler**

Specifies the sampler to which the texture from which texels will be retrieved is bound.

**P**

Specifies the texture coordinates at which texture will be sampled.

**offset**

Specifies offset, in texels that will be applied to `P` before looking up the texel.

## Description

`textureOffset` performs a texture lookup at coordinate `P` from the
 texture bound to `sampler` with an additional offset, specified in texels in `offset`
 that will be applied to the (u, v, w) texture coordinates before looking up each texel.
 The offset value must be a constant expression. A limited range of offset values are supported;
 the minimum and maximum offset values are implementation-dependent and may be determined
 by querying `GL_MIN_PROGRAM_TEXEL_OFFSET` and `GL_MAX_PROGRAM_TEXEL_OFFSET`,
 respectively.

Note that `offset` does not apply to the layer coordinate for texture arrays. Also note
 that offsets are not supported for cube maps.

## Version Support

```text
 | OpenGL Shading Language Version
Function Name | 1.10 | 1.20 | 1.30 | 1.40 | 1.50 | 3.30 | 4.00 | 4.10 | 4.20 | 4.30 | 4.40 | 4.50 | 4.60
textureOffset | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
textureOffset (gsampler2DRect{Shadow}) | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

texelFetch,
 texelFetchOffset,
 texture,
 textureGather,
 textureGatherOffset,
 textureGatherOffsets,
 textureGrad,
 textureGradOffset,
 textureLod,
 textureLodOffset,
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

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [texelFetch](texelFetch.md), [texelFetchOffset](texelFetchOffset.md), [texture](texture.md), [textureGather](textureGather.md), [textureGatherOffset](textureGatherOffset.md), [textureGatherOffsets](textureGatherOffsets.md), [textureGrad](textureGrad.md), [textureLod](textureLod.md), [textureProj](textureProj.md), [textureProjGrad](textureProjGrad.md), [textureProjGradOffset](textureProjGradOffset.md), [textureProjLod](textureProjLod.md), [textureProjLodOffset](textureProjLodOffset.md), [textureProjOffset](textureProjOffset.md), [textureQueryLod](textureQueryLod.md), [textureSize](textureSize.md).
