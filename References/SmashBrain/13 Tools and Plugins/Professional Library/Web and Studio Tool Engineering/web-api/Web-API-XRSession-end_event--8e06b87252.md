---
title: 'MDN — XRSession: end event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRSession/end_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 89abc40eef1bd259edd21ed3c30cbfdc6e6970e7d0993780e9b116d8520b2a42
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 162
upstream_status:
- experimental
---

# MDN — XRSession: end event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [XRSession](Web-API-XRSession--dbffcc4638.md) · [XRSessionEvent](Web-API-XRSessionEvent--818ce6ddaf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/end_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsession/end_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsession/end_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.XRSession.end_event`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/end_event)*[secure context required]*

An `end` event is fired at an [XRSession](Web-API-XRSession--dbffcc4638.md) object when the WebXR session has ended, either because the web application has chosen to stop the session, or because the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) terminated the session.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("end", (event) => { })

onend = (event) => { }
```

## Event type

An [XRSessionEvent](Web-API-XRSessionEvent--818ce6ddaf.md). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/end_event)

## Description

### Trigger

Triggered when the WebXR session has ended, either because the web application has chosen to stop the session, or because the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) terminated the session.

This event is not cancelable and does not bubble.

### Use cases

You can use this event to react to the ending of a WebXR session. You may want to display a UI element informing about the termination of the session, for example.

## Examples

To be informed when a WebXR session comes to an end, you can add a handler to your [XRSession](Web-API-XRSession--dbffcc4638.md) instance using [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), like this:

```js
XRSession.addEventListener("end", (event) => {
  /* the session has shut down */
});
```

Alternatively, you can use the `XRSession.onend` event handler property to establish a handler for the `end` event:

```js
XRSession.onend = (event) => {
  /* the session has shut down */
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/end_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSession/end_event)
