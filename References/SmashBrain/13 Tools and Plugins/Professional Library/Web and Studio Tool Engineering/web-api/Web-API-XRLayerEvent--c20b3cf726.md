---
title: MDN — XRLayerEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRLayerEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 85d3a555307e930ec3cafdadde57f2bbaa6e7d52f1cc1d4d9d79d943bdaeeaf0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 168
upstream_status:
- experimental
---

# MDN — XRLayerEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [XRCompositionLayer: needsRedraw property](Web-API-XRCompositionLayer-needsRedraw--3f73aa4f41.md) · [XRCubeLayer](Web-API-XRCubeLayer--e95a82b55f.md) · [XRCylinderLayer](Web-API-XRCylinderLayer--b491a546b6.md) · [XREquirectLayer](Web-API-XREquirectLayer--504c9c262b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRLayerEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrlayerevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrlayerevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XRLayerEvent`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRLayerEvent)

The **`XRLayerEvent`** interface of the [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) is the event type for events related to a change of state of an [XRLayer](https://developer.mozilla.org/en-US/docs/Web/API/XRLayer) object. These events occur, for example, when the layer needs to be redrawn.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRLayerEvent)

## Constructor

- [XRLayerEvent()](https://developer.mozilla.org/en-US/docs/Web/API/XRLayerEvent/XRLayerEvent) *[experimental]*
  - : Creates and returns a new `XRLayerEvent` object.

## Instance properties

_In addition to properties inherited from its parent interface, [Event](Web-API-Event--dafe6b375e.md), `XRLayerEvent` provides the following:_

- [layer](https://developer.mozilla.org/en-US/docs/Web/API/XRLayerEvent/layer) *[read-only]* *[experimental]*
  - : The [XRLayer](https://developer.mozilla.org/en-US/docs/Web/API/XRLayer) which generated the event.

## Instance methods

_While `XRSessionEvent` defines no methods, it inherits methods from its parent interface, [Event](Web-API-Event--dafe6b375e.md)._

## Event types

_The following events are represented using the `XRLayerEvent` interface, and are permitted values for its `type` parameter._

### `redraw` event

The `redraw` event is tent to the layer object when the underlying resources of the layer are lost or when the XR Compositor can no longer reproject the layer. If this event is sent, authors should redraw the content of the layer in the next XR animation frame. It is available on the following layer objects:

- [XRQuadLayer](Web-API-XRQuadLayer--0469aefcb3.md): [redraw](https://developer.mozilla.org/en-US/docs/Web/API/XRQuadLayer/redraw_event)
- [XRCylinderLayer](Web-API-XRCylinderLayer--b491a546b6.md): [redraw](https://developer.mozilla.org/en-US/docs/Web/API/XRCylinderLayer/redraw_event)
- [XREquirectLayer](Web-API-XREquirectLayer--504c9c262b.md): [redraw](https://developer.mozilla.org/en-US/docs/Web/API/XREquirectLayer/redraw_event)
- [XRCubeLayer](Web-API-XRCubeLayer--e95a82b55f.md): [redraw](https://developer.mozilla.org/en-US/docs/Web/API/XRCubeLayer/redraw_event)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRLayerEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRLayerEvent)

## See also

- [XRCompositionLayer.needsRedraw](Web-API-XRCompositionLayer-needsRedraw--3f73aa4f41.md)
