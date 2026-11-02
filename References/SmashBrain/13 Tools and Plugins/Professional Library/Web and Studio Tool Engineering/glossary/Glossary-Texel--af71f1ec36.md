---
title: MDN — Texel
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Texel
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7d7b91d2a34c934f46deb62a01f55c6b8eed3b9f65a595575ca6fbf15802d7ee
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 221
---

# MDN — Texel

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Animating textures in WebGL](../web-api/Web-API-WebGL_API-Tutorial-Animating_textures_in_WebGL--dedbb4cb13.md) · [Lighting in WebGL](../web-api/Web-API-WebGL_API-Tutorial-Lighting_in_WebGL--0d97b7c2b5.md) · [Using textures in WebGL](../web-api/Web-API-WebGL_API-Tutorial-Using_textures_in_WebGL--a6f8bdd733.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Texel) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/texel/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/texel/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

In 3D graphics, a **texel** (short for "texture pixel") is an individual element of a texture. A texture consists of a grid of texels, much as a raster image consists of a grid of [pixels](https://developer.mozilla.org/en-US/docs/Glossary/Pixel). Textures are rendered onto 3D surfaces to convey qualities such as color, depth, and reflectivity. Multiple textures may be layered to create complex surface overlays.

**Texture mapping** associates points on a model's surface with positions in a texture, commonly through texture coordinates (a.k.a. UV coordinates) assigned to polygon vertices. During rendering, these coordinates are interpolated across the polygon and used to sample the texture. A fragment's sampling location may fall between texel centers, or its footprint in texture space may cover multiple texels. **Texture filtering** determines how texel values are selected or combined during texture _magnification_ or _minification_.

In programmable graphics APIs such as [WebGL](https://developer.mozilla.org/en-US/docs/Glossary/WebGL), texture sampling and lighting calculations are controlled by shaders and may be performed together in the same shader.

## See also

- [Texel (graphics)](https://en.wikipedia.org/wiki/Texel_(graphics)) on Wikipedia
- [Texture mapping](https://en.wikipedia.org/wiki/Texture_mapping) on Wikipedia
- [Texture filtering](https://en.wikipedia.org/wiki/Texture_filtering) on Wikipedia
- [Using textures in WebGL](../web-api/Web-API-WebGL_API-Tutorial-Using_textures_in_WebGL--a6f8bdd733.md)
- [Lighting in WebGL](../web-api/Web-API-WebGL_API-Tutorial-Lighting_in_WebGL--0d97b7c2b5.md)
- [Animating textures in WebGL](../web-api/Web-API-WebGL_API-Tutorial-Animating_textures_in_WebGL--dedbb4cb13.md)
