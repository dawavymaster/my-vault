---
title: "textureProjGradOffset"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/textureProjGradOffset.xml"
license: "OPUBL-1.0"
---

# textureProjGradOffset

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/textureProjGradOffset.xml). Copyright Copyright 2011-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

textureProjGradOffset — 
 perform a texture lookup with projection, explicit gradients and offset

## Declaration

```c
gvec4 textureProjGradOffset(gsampler1D sampler, vec2 P, float dPdx, float dPdy, int offset);
```

```c
gvec4 textureProjGradOffset(gsampler1D sampler, vec4 P, float dPdx, float dPdy, int offset);
```

```c
gvec4 textureProjGradOffset(gsampler2D sampler, vec3 P, vec2 dPdx, vec2 dPdy, ivec2 offset);
```

```c
gvec4 textureProjGradOffset(gsampler2D sampler, vec4 P, vec2 dPdx, vec2 dPdy, ivec2 offset);
```

```c
gvec4 textureProjGradOffset(gsampler3D sampler, vec4 P, vec3 dPdx, vec3 dPdy, ivec3 offset);
```

```c
float textureProjGradOffset(sampler1DShadow sampler, vec4 P, float dPdx, float dPdy, int offset);
```

```c
float textureProjGradOffset(sampler2DShadow sampler, vec4 P, vec2 dPdx, vec2 dPdy, ivec2 offset);
```

```c
gvec4 textureProjGradOffset(gsampler2DRect sampler, vec3 P, vec2 dPdx, vec2 dPdy, ivec2 offset);
```

```c
gvec4 textureProjGradOffset(gsampler2DRect sampler, vec4 P, vec2 dPdx, vec2 dPdy, ivec2 offset);
```

```c
float textureProjGradOffset(sampler2DRectShadow sampler, vec4 P, vec2 dPdx, vec2 dPdy, ivec2 offset);
```

## Parameters

**sampler**

Specifies the sampler to which the texture from which texels will be retrieved is bound.

**P**

Specifies the texture coordinates at which texture will be sampled.

**dPdx**

Specifies the partial derivative of `P` with respect to window x.

**dPdy**

Specifies the partial derivative of `P` with respect to window y.

**offset**

Specifies the offsets, in texels at which the texture will be sampled relative to the projection of `P`.

## Description

`textureProjGradOffset` performs a texture lookup with projection and explicit gradients and offsets. The texture coordinates
 consumed from `P`, not including the last component of `P`,
 are divided by the last component of `P`. The resulting 
$3^{rd}$

 component of `P` in the shadow forms is used as

$D_{ref}$
.
 After these values are computed, the texture lookup proceeds as in textureGradOffset,
 passing `dPdx` and `dPdy` as gradients, and `offset` as the offset.

## Version Support

```text
 | OpenGL Shading Language Version
Function Name | 1.10 | 1.20 | 1.30 | 1.40 | 1.50 | 3.30 | 4.00 | 4.10 | 4.20 | 4.30 | 4.40 | 4.50 | 4.60
textureProjGradOffset | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
textureProjGradOffset (gsampler2DRect{Shadow}) | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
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
 textureOffset,
 textureProj,
 textureProjGrad,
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

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [texelFetch](texelFetch.md), [texelFetchOffset](texelFetchOffset.md), [texture](texture.md), [textureGather](textureGather.md), [textureGatherOffset](textureGatherOffset.md), [textureGatherOffsets](textureGatherOffsets.md), [textureGrad](textureGrad.md), [textureLod](textureLod.md), [textureOffset](textureOffset.md), [textureProj](textureProj.md), [textureProjGrad](textureProjGrad.md), [textureProjLod](textureProjLod.md), [textureProjLodOffset](textureProjLodOffset.md), [textureProjOffset](textureProjOffset.md), [textureQueryLod](textureQueryLod.md), [textureSize](textureSize.md).
