---
title: 'MDN — XRCompositionLayer: layout property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRCompositionLayer/layout
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4b1cd45f5784bc468ffac098c08b79431b7c68707735a8f1d8c6535e33de2ec4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 226
upstream_status:
- experimental
---

# MDN — XRCompositionLayer: layout property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [XRWebGLBinding: createCubeLayer() method](Web-API-XRWebGLBinding-createCubeLayer--d7783f538b.md) · [XRWebGLBinding: createCylinderLayer() method](Web-API-XRWebGLBinding-createCylinderLayer--a561aa85fa.md) · [XRWebGLBinding: createEquirectLayer() method](Web-API-XRWebGLBinding-createEquirectLayer--3154e63557.md) · [XRWebGLBinding: createQuadLayer() method](Web-API-XRWebGLBinding-createQuadLayer--1baf07f991.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRCompositionLayer/layout) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrcompositionlayer/layout/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrcompositionlayer/layout/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.XRCompositionLayer.layout`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRCompositionLayer/layout)

The read-only **`layout`** property of the [XRCompositionLayer](https://developer.mozilla.org/en-US/docs/Web/API/XRCompositionLayer) interface is the layout type of the layer.

To specify the layout type of a layer, use one of the layer creation methods and their `layout` option:

- [XRWebGLBinding.createQuadLayer()](Web-API-XRWebGLBinding-createQuadLayer--1baf07f991.md)
- [XRWebGLBinding.createCylinderLayer()](Web-API-XRWebGLBinding-createCylinderLayer--a561aa85fa.md)
- [XRWebGLBinding.createEquirectLayer()](Web-API-XRWebGLBinding-createEquirectLayer--3154e63557.md)
- [XRWebGLBinding.createCubeLayer()](Web-API-XRWebGLBinding-createCubeLayer--d7783f538b.md)

## Value

A string. Possible values:

- `default`
  - : The layer accommodates all views of the session. It is recommended to use the `texture-array` texture type for `default` layouts.
- `mono`
  - : A single [XRSubImage](https://developer.mozilla.org/en-US/docs/Web/API/XRSubImage) is allocated and presented to both eyes.
- `stereo`
  - : The user agent decides how it allocates the [XRSubImage](https://developer.mozilla.org/en-US/docs/Web/API/XRSubImage) (one or two) and the layout (top/bottom or left/right). It is recommended to use the `texture-array` texture type for `stereo` layouts.
- `stereo-left-right`
  - : A single [XRSubImage](https://developer.mozilla.org/en-US/docs/Web/API/XRSubImage) is allocated. Left eye gets the left area of the texture, right eye the right. This layout is designed to minimize draw calls for content that is already in stereo (for example stereo videos or images).
- `stereo-top-bottom`
  - : A single [XRSubImage](https://developer.mozilla.org/en-US/docs/Web/API/XRSubImage) is allocated. Left eye gets the top area of the texture, right eye the bottom. This layout is designed to minimize draw calls for content that is already in stereo (for example stereo videos or images).

## Examples

### Setting and getting a layer's layout

To specify a layer's layout, use a layer creation method (like [XRWebGLBinding.createQuadLayer()](Web-API-XRWebGLBinding-createQuadLayer--1baf07f991.md)) and its `layout` option. To retrieve the type of layer layout, use the `layout` property:

```js
const layer = xrGlBinding.createQuadLayer({
  pixelWidth: 1024,
  pixelHeight: 768,
  layout: "stereo",
});

layer.layout; // "stereo"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRCompositionLayer/layout)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRCompositionLayer/layout)

## See also

- [XRSubImage](https://developer.mozilla.org/en-US/docs/Web/API/XRSubImage)
- [XRWebGLBinding.createQuadLayer()](Web-API-XRWebGLBinding-createQuadLayer--1baf07f991.md)
- [XRWebGLBinding.createCylinderLayer()](Web-API-XRWebGLBinding-createCylinderLayer--a561aa85fa.md)
- [XRWebGLBinding.createEquirectLayer()](Web-API-XRWebGLBinding-createEquirectLayer--3154e63557.md)
- [XRWebGLBinding.createCubeLayer()](Web-API-XRWebGLBinding-createCubeLayer--d7783f538b.md)
