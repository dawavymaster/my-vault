---
title: "textureGrad"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/textureGrad.xml"
license: "OPUBL-1.0"
---

# textureGrad

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/textureGrad.xml). Copyright Copyright 2011-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

textureGrad — 
 perform a texture lookup with explicit gradients

## Declaration

```c
gvec4 textureGrad(gsampler1D sampler, float P, float dPdx, float dPdy);
```

```c
gvec4 textureGrad(gsampler2D sampler, vec2 P, vec2 dPdx, vec2 dPdy);
```

```c
gvec4 textureGrad(gsampler3D sampler, vec3 P, vec3 dPdx, vec3 dPdy);
```

```c
gvec4 textureGrad(gsamplerCube sampler, vec3 P, vec3 dPdx, vec3 dPdy);
```

```c
gvec4 textureGrad(gsampler2DRect sampler, vec2 P, vec2 dPdx, vec2 dPdy);
```

```c
float textureGrad(sampler2DRectShadow sampler, vec3 P, vec2 dPdx, vec2 dPdy);
```

```c
float textureGrad(sampler1DShadow sampler, vec3 P, float dPdx, float dPdy);
```

```c
gvec4 textureGrad(gsampler1DArray sampler, vec2 P, float dPdx, float dPdy);
```

```c
gvec4 textureGrad(gsampler2DArray sampler, vec3 P, vec2 dPdx, vec2 dPdy);
```

```c
float textureGrad(sampler1DArrayShadow sampler, vec3 P, float dPdx, float dPdy);
```

```c
float textureGrad(sampler2DShadow sampler, vec3 P, vec2 dPdx, vec2 dPdy);
```

```c
float textureGrad(samplerCubeShadow sampler, vec4 P, vec3 dPdx, vec3 dPdy);
```

```c
float textureGrad(sampler2DArrayShadow sampler, vec4 P, vec2 dPdx, vec2 dPdy);
```

```c
gvec4 textureGrad(gsamplerCubeArray sampler, vec4 P, vec3 dPdx, vec3 dPdy);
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

## Description

`textureGrad` performs a texture lookup at coordinate `P` from the
 texture bound to `sampler` with explicit texture coordinate gradiends as specified in
 `dPdx` and `dPdy`. Set:

$\frac{δs}{δx}=\frac{δP}{δx}for a 1D texture,\frac{δP.s}{δx}otherwise$

$\frac{δs}{δy}=\frac{δP}{δy}for a 1D texture,\frac{δP.s}{δy}otherwise$

$\frac{δt}{δx}=0.0for a 1D texture,\frac{δP.t}{δx}otherwise$

$\frac{δt}{δy}=0.0for a 1D texture,\frac{δP.t}{δy}otherwise$

$\frac{δr}{δx}=0.0for a 1D or 2D texture,\frac{δP.p}{δx}otherwise$

$\frac{δr}{δy}=0.0for a 1D or 2D texture,\frac{δP.p}{δy}otherwise$

For the cube version, the partial derivatives of `P` are assumed to be
 in the coordinate system used before texture coordinates are projected onto the appropriate
 cube face.

## Version Support

```text
 | OpenGL Shading Language Version
Function Name | 1.10 | 1.20 | 1.30 | 1.40 | 1.50 | 3.30 | 4.00 | 4.10 | 4.20 | 4.30 | 4.40 | 4.50 | 4.60
textureGrad | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
textureGrad (gsampler2DRect{Shadow}) | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
textureGrad (gsamplerCubeArray) | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
```

## See Also

texelFetch,
 texelFetchOffset,
 texture,
 textureGather,
 textureGatherOffset,
 textureGatherOffsets,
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

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [texelFetch](texelFetch.md), [texelFetchOffset](texelFetchOffset.md), [texture](texture.md), [textureGather](textureGather.md), [textureGatherOffset](textureGatherOffset.md), [textureGatherOffsets](textureGatherOffsets.md), [textureLod](textureLod.md), [textureOffset](textureOffset.md), [textureProj](textureProj.md), [textureProjGrad](textureProjGrad.md), [textureProjGradOffset](textureProjGradOffset.md), [textureProjLod](textureProjLod.md), [textureProjLodOffset](textureProjLodOffset.md), [textureProjOffset](textureProjOffset.md), [textureQueryLod](textureQueryLod.md), [textureSize](textureSize.md).
