---
title: MDN — XRSpace
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRSpace
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6cb42a221c3a8de1baa25d415b20b6d9c7f0001b8e8fbe6bcf98f82703e69f5f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 309
---

# MDN — XRSpace

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [XRBoundedReferenceSpace](Web-API-XRBoundedReferenceSpace--cc88c5c419.md) · [XRFrame](Web-API-XRFrame--5189242084.md) · [XRHand](Web-API-XRHand--e58bc36363.md) · [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRSpace) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrspace/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrspace/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XRSpace`

## Reference text

*[secure context required]*

The **`XRSpace`** interface of the [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) is an abstract interface providing a common basis for every class which represents a virtual coordinate system within the virtual world, in which its origin corresponds to a physical location. Spatial data in WebXR is always expressed relative to an object based upon one of the descendant interfaces of `XRSpace`, at the time at which a given [XRFrame](Web-API-XRFrame--5189242084.md) takes place.

Numeric values such as pose positions are thus coordinates in the corresponding `XRSpace`, relative to that space's origin.

> [!NOTE]
> The `XRSpace` interface is never used directly; instead, all spaces are created using one of the interfaces based on `XRSpace`. At this time, those are [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md), [XRBoundedReferenceSpace](Web-API-XRBoundedReferenceSpace--cc88c5c419.md), and [XRJointSpace](https://developer.mozilla.org/en-US/docs/Web/API/XRJointSpace).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSpace)

## Interfaces based on XRSpace

Below is a list of interfaces based on the `XRSpace` interface.

- [XRBoundedReferenceSpace](Web-API-XRBoundedReferenceSpace--cc88c5c419.md)
  - : Represents a reference space which may move within a region of space whose borders are defined by an array of points laid out in clockwise order along the floor to define the passable region of the space. The origin of an `XRBoundedReferenceSpace` is always at floor level, with its X and Z coordinates typically defaulting to a location near the room's center.
- [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md)
  - : Represents a reference space which is typically expected to remain static for the duration of the [XRSession](Web-API-XRSession--dbffcc4638.md). While objects may move within the space, the space itself remains fixed in place. There are exceptions to this static nature; most commonly, an `XRReferenceSpace` may move in order to adjust based on reconfiguration of the user's headset or other motion-sensitive device.
- [XRJointSpace](https://developer.mozilla.org/en-US/docs/Web/API/XRJointSpace)
  - : Represents the space of an [XRHand](Web-API-XRHand--e58bc36363.md) joint.

## Instance properties

_The `XRSpace` interface defines no properties of its own; however, it does inherit the properties of its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

## Instance methods

_The `XRSpace` interface provides no methods of its own. However, it inherits the methods of [EventTarget](Web-API-EventTarget--2559768534.md), its parent interface._

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSpace)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSpace)
