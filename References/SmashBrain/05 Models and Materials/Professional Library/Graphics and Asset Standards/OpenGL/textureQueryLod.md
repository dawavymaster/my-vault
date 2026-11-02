---
title: "textureQueryLod"
tags: ["graphics-reference", "opengl", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/textureQueryLod.xml"
license: "OPUBL-1.0"
---

# textureQueryLod

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/OpenGL-Refpages/blob/4bdf67a73d040f79bd7b087f5c1e588809e1f329/gl4/textureQueryLod.xml). Copyright Copyright 2011-2014 Khronos Group. This material may be distributed subject to the terms and conditions set forth in the Open Publication License, v 1.0, 8 June 1999. https://opencontent.org/openpub/ .

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

textureQueryLod — 
 compute the level-of-detail that would be used to sample from a texture

## Declaration

```c
vec2 textureQueryLod(gsampler1D sampler, float P);
```

```c
vec2 textureQueryLod(gsampler2D sampler, vec2 P);
```

```c
vec2 textureQueryLod(gsampler3D sampler, vec3 P);
```

```c
vec2 textureQueryLod(gsamplerCube sampler, vec3 P);
```

```c
vec2 textureQueryLod(gsampler1DArray sampler, float P);
```

```c
vec2 textureQueryLod(gsampler2DArray sampler, vec2 P);
```

```c
vec2 textureQueryLod(gsamplerCubeArray sampler, vec3 P);
```

```c
vec2 textureQueryLod(sampler1DShadow sampler, float P);
```

```c
vec2 textureQueryLod(sampler2DShadow sampler, vec2 P);
```

```c
vec2 textureQueryLod(samplerCubeShadow sampler, vec3 P);
```

```c
vec2 textureQueryLod(sampler1DArrayShadow sampler, float P);
```

```c
vec2 textureQueryLod(sampler2DArrayShadow sampler, vec2 P);
```

```c
vec2 textureQueryLod(samplerCubeArrayShadow sampler, vec3 P);
```

## Parameters

**sampler**

Specifies the sampler to which the texture whose level-of-detail will be queried is bound.

**P**

Specifies the texture coordinates at which the level-of-detail will be queried.

## Description

Available only in the fragment shader,
 `textureQueryLod` computes the level-of-detail that would be used to sample from
 a texture. The mipmap array(s) that would be accessed is returned in the x component
 of the return value. The computed level-of-detail relative to the base level is returned in the
 y component of the return value.

If called on an incomplete texture, the result of the operation is undefined.

## Version Support

```text
 | OpenGL Shading Language Version
Function Name | 1.10 | 1.20 | 1.30 | 1.40 | 1.50 | 3.30 | 4.00 | 4.10 | 4.20 | 4.30 | 4.40 | 4.50 | 4.60
textureQueryLod | - | - | - | - | - | - | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔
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
 textureProjGradOffset,
 textureProjLod,
 textureProjLodOffset,
 textureProjOffset,
 textureSize

## Copyright

Copyright 2011-2014 Khronos Group.
 This material may be distributed subject to the terms and conditions set forth in
 the Open Publication License, v 1.0, 8 June 1999.
 https://opencontent.org/openpub/.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [texelFetch](texelFetch.md), [texelFetchOffset](texelFetchOffset.md), [texture](texture.md), [textureGather](textureGather.md), [textureGatherOffset](textureGatherOffset.md), [textureGatherOffsets](textureGatherOffsets.md), [textureGrad](textureGrad.md), [textureLod](textureLod.md), [textureOffset](textureOffset.md), [textureProj](textureProj.md), [textureProjGrad](textureProjGrad.md), [textureProjGradOffset](textureProjGradOffset.md), [textureProjLod](textureProjLod.md), [textureProjLodOffset](textureProjLodOffset.md), [textureProjOffset](textureProjOffset.md), [textureSize](textureSize.md).
