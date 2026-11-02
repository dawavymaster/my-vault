---
title: MDN — XRBoundedReferenceSpace
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRBoundedReferenceSpace
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cc1a8e87a5362fb29e3a4b53513a84bd8903ec84647d9e161909e1f40fd6eced
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 295
upstream_status:
- experimental
---

# MDN — XRBoundedReferenceSpace

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [Using bounded reference spaces](Web-API-WebXR_Device_API-Bounded_reference_spaces--e76f6301ad.md) · [Viewpoints and viewers: Simulating cameras in WebXR](Web-API-WebXR_Device_API-Cameras--ea9512c91b.md) · [Geometry and reference spaces in WebXR](Web-API-WebXR_Device_API-Geometry--7de202314d.md) · [XRBoundedReferenceSpace: boundsGeometry property](Web-API-XRBoundedReferenceSpace-boundsGeometry--9f3717c165.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRBoundedReferenceSpace) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrboundedreferencespace/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrboundedreferencespace/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XRBoundedReferenceSpace`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRBoundedReferenceSpace)

The [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md)'s **`XRBoundedReferenceSpace`** interface describes a virtual world [reference space](Web-API-WebXR_Device_API-Geometry--7de202314d.md) which has preset boundaries. This extends [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md), which describes an essentially unrestricted space around the viewer's position. These bounds are defined using an array of points, each of which defines a vertex in a polygon inside which the user is allowed to move.

This is typically used when the XR system is capable of tracking the user's physical movement within a limited distance of their starting position. The specified bounds may, in fact, describe the shape and size of the room the user is located in, in order to let the WebXR site or application prevent the user from colliding with the walls or other obstacles in the real world. At a minimum, the boundaries indicate the area in which the XR device is capable of tracking the user's movement. See the article [Using bounded reference spaces](Web-API-WebXR_Device_API-Bounded_reference_spaces--e76f6301ad.md) for details on how bounded spaces work and why they're useful.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRBoundedReferenceSpace)

## Instance properties

_In addition to the properties of [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md), `XRBoundedReferenceSpace` includes the following:_

- [boundsGeometry](Web-API-XRBoundedReferenceSpace-boundsGeometry--9f3717c165.md) *[read-only]* *[experimental]*
  - : An array of [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md) objects, each of which defines a vertex in the polygon defining the boundaries within which the user will be required to remain. These vertices _must_ be sorted such that they move _clockwise_ around the viewer's position.

## Instance methods

_`XRBoundedReferenceSpace` inherits the methods of its parent interface, [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md). It has no further methods._

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRBoundedReferenceSpace)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRBoundedReferenceSpace)

## See also

- [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md)
- [Geometry and reference spaces in WebXR](Web-API-WebXR_Device_API-Geometry--7de202314d.md)
- [Viewpoints and viewers: simulating cameras in WebXR](Web-API-WebXR_Device_API-Cameras--ea9512c91b.md)
