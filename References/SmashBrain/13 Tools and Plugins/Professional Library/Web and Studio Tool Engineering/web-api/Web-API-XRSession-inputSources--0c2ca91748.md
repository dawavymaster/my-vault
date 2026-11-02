---
title: 'MDN — XRSession: inputSources property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRSession/inputSources
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 99bec72c97e23caef5571cb21e4687592fca128abac52d6e0e6ad1420f2e44e2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 189
upstream_status:
- experimental
---

# MDN — XRSession: inputSources property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Gamepad API](Web-API-Gamepad_API--abac16851f.md) · [XRInputSource](Web-API-XRInputSource--1995d92932.md) · [XRInputSourceArray](Web-API-XRInputSourceArray--f89e0de2fc.md) · [XRSession](Web-API-XRSession--dbffcc4638.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/inputSources) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsession/inputsources/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsession/inputsources/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.XRSession.inputSources`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/inputSources)*[secure context required]*

The read-only **`inputSources`** property of the
[XRSession](Web-API-XRSession--dbffcc4638.md) interface returns an [XRInputSourceArray](Web-API-XRInputSourceArray--f89e0de2fc.md) object
which lists all controllers and input devices which are expressly associated with the
XR device and are currently available. These controllers may include handheld
controllers, XR-equipped gloves, optically tracked hands, and gaze-based input methods.
Keyboards, gamepads, and mice are _not_ considered WebXR input sources.

> [!NOTE]
> Traditional gamepad controllers are supported using the [Gamepad API](Web-API-Gamepad_API--abac16851f.md).

## Value

An [XRInputSourceArray](Web-API-XRInputSourceArray--f89e0de2fc.md) object listing all of the currently-connected
input controllers which are linked specifically to the XR device currently in use. The
returned object is **live**; as devices are connected to and removed from
the user's system, the list's contents update to reflect the changes.

## Usage notes

You can add a handler for the `XRSession` event
[inputsourceschange](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/inputsourceschange_event) to be advised
when the contents of the session's connected devices list changes. You can then either
get the value of `inputSources` to examine the list, or you can refer to a
reference to the list that you've previously saved.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/inputSources)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/inputSources)

## See also

- [XRInputSource](Web-API-XRInputSource--1995d92932.md)
- The [inputsourceschange](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/inputsourceschange_event) event
- [Gamepad API](Web-API-Gamepad_API--abac16851f.md)
