---
title: MDN — XRInputSourcesChangeEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourcesChangeEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cca2ab69d97d61242b6c77d89966a7f70d276f7dae7fc437f23fc76d001581e9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 186
---

# MDN — XRInputSourcesChangeEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [XRInputSource](Web-API-XRInputSource--1995d92932.md) · [XRInputSourcesChangeEvent: XRInputSourcesChangeEvent() constructor](Web-API-XRInputSourcesChangeEvent-XRInputSourcesChangeEvent--55f3258962.md) · [XRSession](Web-API-XRSession--dbffcc4638.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourcesChangeEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrinputsourceschangeevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrinputsourceschangeevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XRInputSourcesChangeEvent`

## Reference text

*[secure context required]*

The WebXR Device API interface **`XRInputSourcesChangeEvent`** is used to represent the [inputsourceschange](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/inputsourceschange_event) event sent to an [XRSession](Web-API-XRSession--dbffcc4638.md) when the set of available WebXR input controllers changes.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourcesChangeEvent)

## Constructor

- [XRInputSourcesChangeEvent()](Web-API-XRInputSourcesChangeEvent-XRInputSourcesChangeEvent--55f3258962.md)
  - : Creates and returns a new `XRInputSourcesChangeEvent` object. The specified type must be `inputsourceschange`, which is the only event that uses this interface.

## Instance properties

- [added](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourcesChangeEvent/added) *[read-only]*
  - : An array of zero or more [XRInputSource](Web-API-XRInputSource--1995d92932.md) objects, each representing an input device which has been newly connected or enabled for use.
- [removed](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourcesChangeEvent/removed) *[read-only]*
  - : An array of zero or more [XRInputSource](Web-API-XRInputSource--1995d92932.md) objects representing the input devices newly connected or enabled for use.
- [session](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourcesChangeEvent/session) *[read-only]*
  - : The [XRSession](Web-API-XRSession--dbffcc4638.md) to which this input source change event is being directed.

## Instance methods

_While `XRInputSourcesChangeEvent` defines no methods of its own, it inherits methods from its parent interface, [Event](Web-API-Event--dafe6b375e.md)._

## Event types

- [inputsourceschange](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/inputsourceschange_event)
  - : Delivered to the [XRSession](Web-API-XRSession--dbffcc4638.md) when the set of input devices available to it changes.

## Examples

The following example shows how to set up an event handler which uses `inputsourceschange` events to detect newly-available pointing devices and to load their models in preparation to display them in the next animation frame.

```js
xrSession.addEventListener("inputsourceschange", onInputSourcesChange);

function onInputSourcesChange(event) {
  for (const input of event.added) {
    if (input.targetRayMode === "tracked-pointer") {
      loadControllerMesh(input);
    }
  }
}
```

You can also add a handler for `inputsourceschange` events by setting the `oninputsourceschange` event handler:

```js
xrSession.oninputsourceschange = onInputSourcesChange;
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourcesChangeEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRInputSourcesChangeEvent)
