---
title: 'MDN — UIEvent: sourceCapabilities property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/UIEvent/sourceCapabilities
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 72fc3e255e22408d316eb5dc77e154c0c46dbc5e3b0b2c2dcb0c07561e66aebf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 176
upstream_status:
- experimental
---

# MDN — UIEvent: sourceCapabilities property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [UIEvent](Web-API-UIEvent--e4c2b9104f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/UIEvent/sourceCapabilities) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/uievent/sourcecapabilities/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/uievent/sourcecapabilities/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.UIEvent.sourceCapabilities`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/UIEvent/sourceCapabilities)

The **`sourceCapabilities`** read-only property of the [UIEvent](Web-API-UIEvent--e4c2b9104f.md) interface returns
an instance of the [InputDeviceCapabilities](https://developer.mozilla.org/en-US/docs/Web/API/InputDeviceCapabilities) interface which provides
information about the physical device responsible for generating a touch event. If no
input device was responsible for the event, it returns `null`.

When a single user interaction with an input device generates a series of different
input events, the `sourceCapabilities` property for all of them will point to
the same instance of `InputDeviceCapabilities`. For example, when a user
lifts their finger off of a touchscreen, several UIEvents may be generated including
`touchend`, `mousedown`, `click`, and
`focus`. All of these events must have the same
`sourceCapabilities` representing the touchscreen.

A device is considered "responsible" for an event only when that interaction is part of
the abstraction provided by the web platform. For example, many user agents allow a
window to be resized with a mouse or a keyboard, but this detail is not exposed to the
web platform in any way, and so the sourceCapabilities of a resize event will typically
be null.

## Value

An instance of [InputDeviceCapabilities](https://developer.mozilla.org/en-US/docs/Web/API/InputDeviceCapabilities).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/UIEvent/sourceCapabilities)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/UIEvent/sourceCapabilities)
