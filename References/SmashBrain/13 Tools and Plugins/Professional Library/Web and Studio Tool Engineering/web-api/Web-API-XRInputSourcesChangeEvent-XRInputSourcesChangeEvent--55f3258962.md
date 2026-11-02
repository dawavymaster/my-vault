---
title: 'MDN — XRInputSourcesChangeEvent: XRInputSourcesChangeEvent() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourcesChangeEvent/XRInputSourcesChangeEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4e6e7f30e983724bd82aad76571380ae7208f72cb4f8dd2b77f6206fe04a38e2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 174
---

# MDN — XRInputSourcesChangeEvent: XRInputSourcesChangeEvent() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [XRInputSource](Web-API-XRInputSource--1995d92932.md) · [XRInputSourcesChangeEvent](Web-API-XRInputSourcesChangeEvent--d00925aa7f.md) · [XRSession](Web-API-XRSession--dbffcc4638.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourcesChangeEvent/XRInputSourcesChangeEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrinputsourceschangeevent/xrinputsourceschangeevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrinputsourceschangeevent/xrinputsourceschangeevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.XRInputSourcesChangeEvent.XRInputSourcesChangeEvent`

## Reference text

*[secure context required]*

The **`XRInputSourcesChangeEvent()`**
constructor creates and returns a new [XRInputSourcesChangeEvent](Web-API-XRInputSourcesChangeEvent--d00925aa7f.md) object,
representing an update to the list of available [WebXR](Web-API-WebXR_Device_API--c6e2cceb99.md) input devices. You
won't typically call this constructor yourself, as these events are created and sent to
you by the WebXR system.

## Syntax

```js-nolint
new XRInputSourcesChangeEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers always set it to `inputsourceschange`.
- `options`
  - : An object that, _in addition of the properties defined in [Event()](https://developer.mozilla.org/en-US/docs/Web/API/Event/Event)_, can have the following properties:
    - `added`
      - : An array of zero or more [XRInputSource](Web-API-XRInputSource--1995d92932.md) objects, each representing one input device which is newly available to use.
    - `removed`
      - : An array of zero or more [XRInputSource](Web-API-XRInputSource--1995d92932.md) objects representing the input devices which are no longer available.
    - `session`
      - : The [XRSession](Web-API-XRSession--dbffcc4638.md) to which the event applies.

### Return value

A new [XRInputSourcesChangeEvent](Web-API-XRInputSourcesChangeEvent--d00925aa7f.md) object configured based upon
the input parameters provided.

## Examples

The following snippet of code creates a new `XRInputSourcesChangeEvent`
object indicating that a single new input source, described by an
[XRInputSource](Web-API-XRInputSource--1995d92932.md) object named `newInputSource`, has been added to
the system.

```js
let iscEvent = new XRInputSourcesChangeEvent("inputsourceschange", {
  session: xrSession,
  added: [newInputSource],
  removed: [],
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourcesChangeEvent/XRInputSourcesChangeEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourcesChangeEvent/XRInputSourcesChangeEvent)
