---
title: 'MDN — XRWebGLLayer: fixedFoveation property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/fixedFoveation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: db15aed8f7e927fe8afe6218a4e3c2adf5de8a490ab82292e475afe44574ec05
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 264
upstream_status:
- experimental
---

# MDN — XRWebGLLayer: fixedFoveation property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [XRFrame](Web-API-XRFrame--5189242084.md) · [XRWebGLLayer](Web-API-XRWebGLLayer--c38ddd4e9c.md) · [null](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/fixedFoveation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrwebgllayer/fixedfoveation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrwebgllayer/fixedfoveation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.XRWebGLLayer.fixedFoveation`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/fixedFoveation)*[secure context required]*

The **`fixedFoveation`** property of the [XRWebGLLayer](Web-API-XRWebGLLayer--c38ddd4e9c.md) interface is a number indicating the amount of foveation used by the XR compositor. Fixed Foveated Rendering (FFR) renders the edges of the eye textures at a lower resolution than the center and reduces the GPU load.

It is most useful for low contrast textures, such as background images but less for high contrast ones such as text or detailed images. Authors can adjust the level on a per frame basis to achieve the best tradeoff between performance and visual quality.

## Value

A number between 0 and 1.

- The minimum amount of foveation is indicated by 0 (full resolution).
- The maximum amount of foveation is indicated by 1 (the edges render at lower resolution).

It's up to the user agent how to interpret the numbers in this range. When changing the foveation level, the effect will visible in the next [XRFrame](Web-API-XRFrame--5189242084.md).

Note that some user agents might implement certain levels of foveation, so you might need to adjust the foveation level in large increments to see an effect. Example levels:

- `0`: no foveation
- `1/3`: low foveation
- `2/3`: medium foveation
- `1.0`: maximum foveation

Some devices don't support foveated rendering. In that case `fixedFoveation` is [`null`](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md) and setting it will not do anything.

## Examples

### Dynamically setting the level of fixed foveation rendering

The `fixedFoveation` property allows you to set the level of foveation at runtime and for each frame. To set the maximum foveation for a given [XRWebGLLayer](Web-API-XRWebGLLayer--c38ddd4e9c.md), use a value of `1`.

```js
let glLayer = xrSession.renderState.baseLayer;
glLayer.fixedFoveation = 1; // maximum foveation
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/fixedFoveation)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/fixedFoveation)

## See also

- [Foveated rendering](https://en.wikipedia.org/wiki/Foveated_rendering)
