---
title: MDN — XRSessionEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRSessionEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 712740b645102fb61c4e490fd1ab97c43c8b153b887096f386d1a8c0548aa049
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 186
---

# MDN — XRSessionEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [XRSession](Web-API-XRSession--dbffcc4638.md) · [XRSession: end event](Web-API-XRSession-end_event--8e06b87252.md) · [XRSession: visibilitychange event](Web-API-XRSession-visibilitychange_event--8f84b0c187.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRSessionEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsessionevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsessionevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XRSessionEvent`

## Reference text

*[secure context required]*

The [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md)'s **`XRSessionEvent`** interface describes an event which indicates the change of the state of an [XRSession](Web-API-XRSession--dbffcc4638.md). These events occur, for example, when the session ends or the visibility of its context changes.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSessionEvent)

## Constructor

- [XRSessionEvent()](https://developer.mozilla.org/en-US/docs/Web/API/XRSessionEvent/XRSessionEvent)
  - : Creates and returns a new `XRSessionEvent` object.

## Instance properties

_In addition to properties inherited from its parent interface, [Event](Web-API-Event--dafe6b375e.md), `XRSessionEvent` provides the following:_

- [session](https://developer.mozilla.org/en-US/docs/Web/API/XRSessionEvent/session) *[read-only]*
  - : The [XRSession](Web-API-XRSession--dbffcc4638.md) to which the event refers.

## Instance methods

_While `XRSessionEvent` defines no methods, it inherits methods from its parent interface, [Event](Web-API-Event--dafe6b375e.md)._

## Session event types

_The following events are represented using the `XRSessionEvent` interface, and are permitted values for its `type` property._

- [end](Web-API-XRSession-end_event--8e06b87252.md)
  - : Fired at the session when it has ended, after being terminated by the application or the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent).
- [visibilitychange](Web-API-XRSession-visibilitychange_event--8f84b0c187.md)
  - : Fired at the session whenever its visibility state changes.

## Examples

This example creates a listener that watches for the visibility state of the session to change. It reacts by calling a function `mySessionVisible()` with a Boolean indicating whether or not the session is visible; this function might, for instance, spin up or reconfigure a worker that handles rendering the scene.

```js
xrSession.addEventListener("visibilitychange", (e) => {
  switch (e.session.visibilityState) {
    case "visible":
    case "visible-blurred":
      mySessionVisible(true);
      break;
    case "hidden":
      mySessionVisible(false);
      break;
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSessionEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSessionEvent)
