---
title: MDN — XRReferenceSpaceEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRReferenceSpaceEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 183cd82d4d1138c6056e431f8af2feded86504de1df256e1d8704715bf177c07
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 180
---

# MDN — XRReferenceSpaceEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md) · [XRReferenceSpace: reset event](Web-API-XRReferenceSpace-reset_event--4673b7a3d8.md) · [XRReferenceSpaceEvent: transform property](Web-API-XRReferenceSpaceEvent-transform--f556b1e252.md) · [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRReferenceSpaceEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrreferencespaceevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrreferencespaceevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XRReferenceSpaceEvent`

## Reference text

*[secure context required]*

The [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) interface **`XRReferenceSpaceEvent`** represents an event sent to an [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md). Currently, the only event that uses this type is the [reset](Web-API-XRReferenceSpace-reset_event--4673b7a3d8.md) event.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRReferenceSpaceEvent)

## Constructor

- [XRReferenceSpaceEvent()](https://developer.mozilla.org/en-US/docs/Web/API/XRReferenceSpaceEvent/XRReferenceSpaceEvent)
  - : Returns a new `XRReferenceSpaceEvent` with the specified type and configuration.

## Instance properties

_In addition to inheriting the properties available on the parent interface, [Event](Web-API-Event--dafe6b375e.md), `XRReferenceSpaceEvent` objects include the following properties:_

- [referenceSpace](https://developer.mozilla.org/en-US/docs/Web/API/XRReferenceSpaceEvent/referenceSpace) *[read-only]*
  - : An [XRReferenceSpace](Web-API-XRReferenceSpace--b08a6e7174.md) indicating the reference space that generated the event.
- [transform](Web-API-XRReferenceSpaceEvent-transform--f556b1e252.md) *[read-only]*
  - : An [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md) object indicating the position and orientation of the specified `referenceSpace`'s native origin after the event, defined relative to the coordinate system before the event.

## Instance methods

_While `XRReferenceSpaceEvent` does not define any methods, it inherits the methods of its parent interface, [Event](Web-API-Event--dafe6b375e.md)._

## Event types

- [reset](Web-API-XRReferenceSpace-reset_event--4673b7a3d8.md)
  - : The `reset` event is sent to a reference space when its native origin is changed due to a discontinuity, recalibration, or device reset. This is an opportunity for your app to update any stored transforms, position/orientation information, or the like—or to dump any cached values based on the reference's space's origin so you can recompute them as needed.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRReferenceSpaceEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRReferenceSpaceEvent)
