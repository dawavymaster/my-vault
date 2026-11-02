---
title: 'MDN — ExtendableCookieChangeEvent: deleted property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ExtendableCookieChangeEvent/deleted
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e2f0e01038caa79e38431469d5c78de3b3b328241bc33282d34a2f3461847cca
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 270
---

# MDN — ExtendableCookieChangeEvent: deleted property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ExtendableCookieChangeEvent](Web-API-ExtendableCookieChangeEvent--03bab6573c.md) · [Set-Cookie header](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md) · [Boolean](../web-javascript/Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) · [Cookies Having Independent Partitioned State (CHIPS)](../web-privacy/Web-Privacy-Guides-Third-party_cookies-Partitioned_cookies--e54de5d7ca.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ExtendableCookieChangeEvent/deleted) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/extendablecookiechangeevent/deleted/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/extendablecookiechangeevent/deleted/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ExtendableCookieChangeEvent.deleted`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`deleted`** read-only property of the [ExtendableCookieChangeEvent](Web-API-ExtendableCookieChangeEvent--03bab6573c.md) interface returns any cookies that have been deleted by the given `ExtendableCookieChangeEvent` instance.

## Value

An array of objects containing the deleted cookie(s). Each object contains the following properties:

- `name`
  - : A string containing the name of the cookie.
- `value`
  - : A string containing the value of the cookie.
- `domain`
  - : A string containing the domain of the cookie.
- `path`
  - : A string containing the path of the cookie.
- `expires`
  - : A timestamp, given as [Unix time](https://developer.mozilla.org/en-US/docs/Glossary/Unix_time) in milliseconds, containing the expiration date of the cookie.
- `secure`
  - : A [Boolean](../web-javascript/Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) indicating whether the cookie is used only in a secure context (HTTPS rather than HTTP).
- `sameSite`
  - : One of the following [`SameSite`](../web-http/Web-HTTP-Reference-Headers-Set-Cookie--f9fb63b10d.md) values:
    - `"strict"`
      - : Cookies will only be sent in a first-party context and not be sent with requests initiated by third-party websites.
    - `"lax"`
      - : Cookies are not sent on normal cross-site subrequests (for example to load images or frames into a third-party site), but are sent when a user is navigating within the origin site (i.e., when following a link).
    - `"none"`
      - : Cookies will be sent in all contexts.

- `partitioned`
  - : A boolean indicating whether the cookie is a partitioned cookie (`true`) or not (`false`). See [Cookies Having Independent Partitioned State (CHIPS)](../web-privacy/Web-Privacy-Guides-Third-party_cookies-Partitioned_cookies--e54de5d7ca.md) for more information.

## Examples

In this example when the cookie is deleted the event listener logs the first item in the `deleted` property to the console. It contains an object representing the cookie that has just been deleted.

```js
self.addEventListener("cookiechange", (event) => {
  console.log(event.deleted[0]);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ExtendableCookieChangeEvent/deleted)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ExtendableCookieChangeEvent/deleted)
