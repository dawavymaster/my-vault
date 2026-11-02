---
title: 'MDN — Element: securitypolicyviolation event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/securitypolicyviolation_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 975e892d270a732a0ddc415c81140e2fd9ae9e1d0c04e77125e63594f3378f09
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 205
---

# MDN — Element: securitypolicyviolation event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event bubbling](../learn_web_development/Learn_web_development-Core-Scripting-Event_bubbling--b1228c72ad.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: securitypolicyviolation event](Web-API-Document-securitypolicyviolation_event--91f538e2aa.md) · [Event](Web-API-Event--dafe6b375e.md) · [Event: composed property](Web-API-Event-composed--ccdec89d25.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/securitypolicyviolation_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/securitypolicyviolation_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/securitypolicyviolation_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Element.securitypolicyviolation_event`

## Reference text

The **`securitypolicyviolation`** event is fired when a [Content Security Policy](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) is violated.

The event is fired on the element when there is a violation of the CSP policy.

This event [bubbles](../learn_web_development/Learn_web_development-Core-Scripting-Event_bubbling--b1228c72ad.md) to the [Window](Web-API-Window--0813be973f.md) object, and is [composed](Web-API-Event-composed--ccdec89d25.md).

> [!NOTE]
> You should generally add the handler for this event to a top-level object (i.e., [Window](Web-API-Window--0813be973f.md) or [Document](Web-API-Document--50ea3a2869.md)).
> While HTML elements can technically be the target of the `securitypolicyviolation` event, in reality this event does not fire on them—for example, a blocked `<img>` source directly triggers this event on `document` as the target, instead of bubbling from the `<img>` element.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("securitypolicyviolation", (event) => { })

onsecuritypolicyviolation = (event) => { }
```

## Event type

A [SecurityPolicyViolationEvent](Web-API-SecurityPolicyViolationEvent--c28da44321.md). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/securitypolicyviolation_event)

## Examples

### Listening for securitypolicyviolation on Window

The code below shows how you might add an event handler function using the `onsecuritypolicyviolation` global event handler property or `addEventListener()` on the top level `Window` (you could use exactly the same approach on `Document`).

```js
window.onsecuritypolicyviolation = (e) => {
  // Handle SecurityPolicyViolationEvent e here
};

window.addEventListener("securitypolicyviolation", (e) => {
  // Handle SecurityPolicyViolationEvent e here
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/securitypolicyviolation_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/securitypolicyviolation_event)

## See also

- The [securitypolicyviolation](Web-API-Document-securitypolicyviolation_event--91f538e2aa.md) event of the [Document](Web-API-Document--50ea3a2869.md) interface
- The [securitypolicyviolation](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/securitypolicyviolation_event) event of the [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md) interface
- [HTTP > Content Security Policy](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md)
