---
title: 'MDN — XRCompositionLayer: needsRedraw property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRCompositionLayer/needsRedraw
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0adaf9788ddcc432792503e8c8cd47348967e814afadeb0da38a7e94e4472b36
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 195
upstream_status:
- experimental
---

# MDN — XRCompositionLayer: needsRedraw property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [XRCubeLayer](Web-API-XRCubeLayer--e95a82b55f.md) · [XRCylinderLayer](Web-API-XRCylinderLayer--b491a546b6.md) · [XREquirectLayer](Web-API-XREquirectLayer--504c9c262b.md) · [XRQuadLayer](Web-API-XRQuadLayer--0469aefcb3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRCompositionLayer/needsRedraw) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrcompositionlayer/needsredraw/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrcompositionlayer/needsredraw/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.XRCompositionLayer.needsRedraw`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRCompositionLayer/needsRedraw)

The read-only **`needsRedraw`** property of the [XRCompositionLayer](https://developer.mozilla.org/en-US/docs/Web/API/XRCompositionLayer) interface is a boolean signaling that the layer should be re-rendered in the next frame.

The need for redrawing can occur when the underlying resources of a layer are lost due to textures that might have been freed by the compositor under the hood. This might happen when the device falls asleep or when the browser switches context (to an operating system dialog or similar) and then comes back.

Redrawing is not a problem for layers which are updated with every frame. However, for layers updated infrequently, or for static layers (where you can only draw once after creation or after a `redraw` event), the layer's content might be lost and need to be redrawn. If the layer's resources are lost, the `needsRedraw` property will be `true` and a `redraw` event is fired on the layer.

## Value

A boolean. `true` indicates a rerendering is needed in the next frame, `false` indicates no re-rendering is needed.

## Examples

### Redrawing layers

Use the `needsRedraw` property to check if a layer needs to be redrawn and then redraw it.

```js
function onXRFrame(time, frame) {
  // …

  if (quadLayer.needsRedraw) {
    // redraw the layer
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRCompositionLayer/needsRedraw)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRCompositionLayer/needsRedraw)

## See also

- [XREquirectLayer](Web-API-XREquirectLayer--504c9c262b.md): [redraw](https://developer.mozilla.org/en-US/docs/Web/API/XREquirectLayer/redraw_event) event
- [XRCubeLayer](Web-API-XRCubeLayer--e95a82b55f.md): [redraw](https://developer.mozilla.org/en-US/docs/Web/API/XRCubeLayer/redraw_event) event
- [XRCylinderLayer](Web-API-XRCylinderLayer--b491a546b6.md): [redraw](https://developer.mozilla.org/en-US/docs/Web/API/XRCylinderLayer/redraw_event) event
- [XRQuadLayer](Web-API-XRQuadLayer--0469aefcb3.md): [redraw](https://developer.mozilla.org/en-US/docs/Web/API/XRQuadLayer/redraw_event) event
