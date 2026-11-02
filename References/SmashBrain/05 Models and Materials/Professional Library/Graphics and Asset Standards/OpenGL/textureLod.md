---
title: "textureLod"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/textureLod.xml"
license: "OPUBL-1.0"
---

# textureLod

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/textureLod.xml). Copyright Copyright 2011-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

textureLod — 
 perform a texture lookup with explicit level-of-detail

## Declaration

```c
gvec4 textureLod(gsampler1D sampler, float P, float lod);
```

```c
gvec4 textureLod(gsampler2D sampler, vec2 P, float lod);
```

```c
gvec4 textureLod(gsampler3D sampler, vec3 P, float lod);
```

```c
gvec4 textureLod(gsamplerCube sampler, vec3 P, float lod);
```

```c
float textureLod(sampler1DShadow sampler, vec3 P, float lod);
```

```c
float textureLod(sampler2DShadow sampler, vec3 P, float lod);
```

```c
gvec4 textureLod(gsampler1DArray sampler, vec2 P, float lod);
```

```c
gvec4 textureLod(gsampler2DArray sampler, vec3 P, float lod);
```

```c
float textureLod(sampler1DArrayShadow sampler, vec3 P, float lod);
```

```c
gvec4 textureLod(gsamplerCubeArray sampler, vec4 P, float lod);
```

## Parameters

**sampler**

Specifies the sampler to which the texture from which texels will be retrieved is bound.

**P**

Specifies the texture coordinates at which texture will be sampled.

**lod**

Specifies the explicit level-of-detail

## Description

`textureLod` performs a texture lookup at coordinate `P` from the
 texture bound to `sampler` with an explicit level-of-detail as specified in `lod`.
 `lod` specifies

$λ_{base}$

 and sets the partial derivatives as follows:

$\begin{matrix}\frac{δu}{δx}=0, & \frac{δv}{δx}=0, & \frac{δw}{δx}=0 \\ \frac{δu}{δy}=0, & \frac{δv}{δy}=0, & \frac{δw}{δy}=0 \\ \end{matrix}$

## Version Support

```text
 | OpenGL Shading Language Version
Function Name | 1.10 | 1.20 | 1.30 | 1.40 | 1.50 | 3.30 | 4.00 | 4.10 | 4.20 | 4.30 | 4.40 | 4.50 | 4.60
textureLod | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
textureLod (gsampler2DRect{Shadow}) | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
textureLod (gsamplerCubeArray) | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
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

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [texelFetch](texelFetch.md), [texelFetchOffset](texelFetchOffset.md), [texture](texture.md), [textureGather](textureGather.md), [textureGatherOffset](textureGatherOffset.md), [textureGatherOffsets](textureGatherOffsets.md), [textureGrad](textureGrad.md), [textureOffset](textureOffset.md), [textureProj](textureProj.md), [textureProjGrad](textureProjGrad.md), [textureProjGradOffset](textureProjGradOffset.md), [textureProjLod](textureProjLod.md), [textureProjLodOffset](textureProjLodOffset.md), [textureProjOffset](textureProjOffset.md), [textureQueryLod](textureQueryLod.md), [textureSize](textureSize.md).
