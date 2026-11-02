---
title: 'MDN — SecurityPolicyViolationEvent: SecurityPolicyViolationEvent() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/SecurityPolicyViolationEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cb7b286f09113ebe133fa229e23a651393d3551cde8472bd38213fa792c30026
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 173
---

# MDN — SecurityPolicyViolationEvent: SecurityPolicyViolationEvent() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SecurityPolicyViolationEvent](Web-API-SecurityPolicyViolationEvent--c28da44321.md) · [SecurityPolicyViolationEvent: sample property](Web-API-SecurityPolicyViolationEvent-sample--8aea2dc74c.md) · [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/SecurityPolicyViolationEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/securitypolicyviolationevent/securitypolicyviolationevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/securitypolicyviolationevent/securitypolicyviolationevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.SecurityPolicyViolationEvent.SecurityPolicyViolationEvent`

## Reference text

*[worker availability: see upstream page]*

The **`SecurityPolicyViolationEvent()`** constructor creates a new [SecurityPolicyViolationEvent](Web-API-SecurityPolicyViolationEvent--c28da44321.md) object.

## Syntax

```js-nolint
new SecurityPolicyViolationEvent(type)
new SecurityPolicyViolationEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers always set it to `securitypolicyviolation`.
- `options` *[optional]*
  - : An object that, _in addition of the properties defined in [Event()](https://developer.mozilla.org/en-US/docs/Web/API/Event/Event)_, can have the following properties:
    - `blockedURI` *[optional]*
      - : The [blockedURI](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/blockedURI) of the `SecurityPolicyViolationEvent`.
        If not included, the default value is `""`.
    - `columnNumber` *[optional]*
      - : The [columnNumber](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/columnNumber) of the `SecurityPolicyViolationEvent`.
        If not included, the default value is `0`.
    - `disposition`
      - : The [disposition](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/disposition) of the `SecurityPolicyViolationEvent`.
    - `documentURI`
      - : The [documentURI](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/documentURI) of the `SecurityPolicyViolationEvent`.
    - `effectiveDirective`
      - : The [effectiveDirective](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/effectiveDirective) of the `SecurityPolicyViolationEvent`.
    - `lineNumber` *[optional]*
      - : The [lineNumber](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/lineNumber) of the `SecurityPolicyViolationEvent`.
        If not included, the default value is `0`.
    - `originalPolicy`
      - : The [originalPolicy](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/originalPolicy) of the `SecurityPolicyViolationEvent`.
    - `referrer` *[optional]*
      - : The [referrer](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/referrer) of the `SecurityPolicyViolationEvent`.
        If not included, the default value is `""`.
    - `sample` *[optional]*
      - : The [sample](Web-API-SecurityPolicyViolationEvent-sample--8aea2dc74c.md) of the `SecurityPolicyViolationEvent`.
        If not included, the default value is `""`.
    - `sourceFile` *[optional]*
      - : The [sourceFile](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/sourceFile) of the `SecurityPolicyViolationEvent`.
        If not included, the default value is `""`.
    - `statusCode`
      - : The [statusCode](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/statusCode) of the `SecurityPolicyViolationEvent`.
    - `violatedDirective`
      - : The [violatedDirective](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/violatedDirective) of the `SecurityPolicyViolationEvent`.

### Return value

A new `SecurityPolicyViolationEvent` object.

## Examples

```js
let SPVEvt = new SecurityPolicyViolationEvent("foo", {/* ... */});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/SecurityPolicyViolationEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SecurityPolicyViolationEvent/SecurityPolicyViolationEvent)

## See also

- [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md)
