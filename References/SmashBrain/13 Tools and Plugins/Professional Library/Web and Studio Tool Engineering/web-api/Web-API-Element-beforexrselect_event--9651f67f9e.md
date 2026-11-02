---
title: 'MDN — Element: beforexrselect event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/beforexrselect_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c1a0c2e1642223caa8bd512eef340650329a47f986b8f57eef8773b91cb461c4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 154
upstream_status:
- experimental
---

# MDN — Element: beforexrselect event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event bubbling](../learn_web_development/Learn_web_development-Core-Scripting-Event_bubbling--b1228c72ad.md) · [Document](Web-API-Document--50ea3a2869.md) · [Event](Web-API-Event--dafe6b375e.md) · [Event: cancelable property](Web-API-Event-cancelable--d4f5d465e5.md) · [Event: composed property](Web-API-Event-composed--ccdec89d25.md) · [Event: preventDefault() method](Web-API-Event-preventDefault--09dc14c50e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/beforexrselect_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/beforexrselect_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/beforexrselect_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Element.beforexrselect_event`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Element/beforexrselect_event)

The **`beforexrselect`** event is fired before WebXR select events ([select](Web-API-XRSession-select_event--601893eda2.md), [selectstart](Web-API-XRSession-selectstart_event--ea90295e16.md), [selectend](Web-API-XRSession-selectend_event--c77c22d051.md)) are dispatched. It can be used to suppress XR world input events while the user is interacting with a DOM overlay UI.

This event [bubbles](../learn_web_development/Learn_web_development-Core-Scripting-Event_bubbling--b1228c72ad.md), is [cancelable](Web-API-Event-cancelable--d4f5d465e5.md) and is [composed](Web-API-Event-composed--ccdec89d25.md).

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("beforexrselect", (event) => { })

onbeforexrselect = (event) => { }
```

## Event type

An [XRSessionEvent](Web-API-XRSessionEvent--818ce6ddaf.md). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/beforexrselect_event)

## Event availability

The **`beforexrselect`** event is a global event and available to the following interfaces:

- [Window](Web-API-Window--0813be973f.md)
- [Document](Web-API-Document--50ea3a2869.md)
- [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)
- [SVGElement](Web-API-SVGElement--3f498e5b8b.md)
- [MathMLElement](Web-API-MathMLElement--ec053b97fe.md)

## Examples

To suppress WebXR select events ([select](Web-API-XRSession-select_event--601893eda2.md), [selectstart](Web-API-XRSession-selectstart_event--ea90295e16.md), [selectend](Web-API-XRSession-selectend_event--c77c22d051.md)), an application can listen for the `beforexrselect` event. The event bubbles, so a call to [preventDefault()](Web-API-Event-preventDefault--09dc14c50e.md) on the DOM overlay element will prevent any WebXR select events within this container allowing interaction with the DOM element and avoiding duplicate event input to the XR world.

```js
document
  .getElementById("xr-overlay")
  .addEventListener("beforexrselect", (ev) => ev.preventDefault());
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/beforexrselect_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/beforexrselect_event)

## See also

- [select](Web-API-XRSession-select_event--601893eda2.md) event
- [selectstart](Web-API-XRSession-selectstart_event--ea90295e16.md) event
- [selectend](Web-API-XRSession-selectend_event--c77c22d051.md) event
- [:xr-overlay](../web-css/Web-CSS-Reference-Selectors--xr-overlay--f7384f314c.md) pseudo-class
