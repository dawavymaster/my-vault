---
title: 'MDN — Document: securitypolicyviolation event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/securitypolicyviolation_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b0e1774cbd962b761275e56c02717e6e52432f0aa09b700f7b54075d3af6a176
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 198
---

# MDN — Document: securitypolicyviolation event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event bubbling](../learn_web_development/Learn_web_development-Core-Scripting-Event_bubbling--b1228c72ad.md) · [Document](Web-API-Document--50ea3a2869.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: securitypolicyviolation event](Web-API-Element-securitypolicyviolation_event--03997ae713.md) · [Event](Web-API-Event--dafe6b375e.md) · [Event: composed property](Web-API-Event-composed--ccdec89d25.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/securitypolicyviolation_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/securitypolicyviolation_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/securitypolicyviolation_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Document.securitypolicyviolation_event`

## Reference text

The **`securitypolicyviolation`** event is fired when a [Content Security Policy](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) is violated.

The event is fired on the document when there is a violation of the document CSP policy (and may also bubble from elements in the document).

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

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/securitypolicyviolation_event)

## Examples

The code below shows how you might add an event handler function using the `onsecuritypolicyviolation` event handler property or `addEventListener()` on the `Document`.

```js
document.onsecuritypolicyviolation = (e) => {
  // Handle SecurityPolicyViolationEvent e here
};

document.addEventListener("securitypolicyviolation", (e) => {
  // Handle SecurityPolicyViolationEvent e here
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/securitypolicyviolation_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/securitypolicyviolation_event)

## See also

- The [securitypolicyviolation](Web-API-Element-securitypolicyviolation_event--03997ae713.md) event of the [Element](Web-API-Element--269bf6482f.md) interface
- The [securitypolicyviolation](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/securitypolicyviolation_event) event of the [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md) interface
- [HTTP > Content Security Policy](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md)
