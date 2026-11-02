---
title: MDN — CookieChangeEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CookieChangeEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0a8bdac7feaf36d4d0fae6f081d8f9b33fb142d5441cd346165f26146c927c1b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 177
---

# MDN — CookieChangeEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CookieChangeEvent: changed property](Web-API-CookieChangeEvent-changed--641a7a65f5.md) · [CookieChangeEvent: deleted property](Web-API-CookieChangeEvent-deleted--4208338ab4.md) · [CookieStore](Web-API-CookieStore--82757145a6.md) · [Event](Web-API-Event--dafe6b375e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CookieChangeEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cookiechangeevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cookiechangeevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CookieChangeEvent`

## Reference text

*[secure context required]*

The **`CookieChangeEvent`** interface of the [Cookie Store API](https://developer.mozilla.org/en-US/docs/Web/API/Cookie%20Store%20API) is the event type of the [change](https://developer.mozilla.org/en-US/docs/Web/API/CookieStore/change_event) event fired at a [CookieStore](Web-API-CookieStore--82757145a6.md) when any cookies are created or deleted.

> [!NOTE]
> A cookie that is replaced due to the insertion of another cookie with the same name, domain, and path, is ignored and does not trigger a change event.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CookieChangeEvent)

## Constructor

- [CookieChangeEvent()](https://developer.mozilla.org/en-US/docs/Web/API/CookieChangeEvent/CookieChangeEvent)
  - : Creates a new `CookieChangeEvent`.

## Instance properties

_This interface also inherits properties from [Event](Web-API-Event--dafe6b375e.md)._

- [CookieChangeEvent.changed](Web-API-CookieChangeEvent-changed--641a7a65f5.md) *[read-only]*
  - : An array listing all newly-created cookies. Note that this will exclude cookies which were created with an expiry date in the past, as these cookies are immediately deleted.
- [CookieChangeEvent.deleted](Web-API-CookieChangeEvent-deleted--4208338ab4.md) *[read-only]*
  - : An array listing all cookies which were removed, either because they expired or because they were explicitly deleted. Note that this will include cookies which were created with an expiry date in the past.

## Instance methods

_This interface also inherits methods from [Event](Web-API-Event--dafe6b375e.md)._

## Examples

In this example when the cookie is set, the event listener logs the event to the console. This is a `CookieChangeEvent` object with the [changed](Web-API-CookieChangeEvent-changed--641a7a65f5.md) property containing an object representing the cookie that has just been set.

```js
cookieStore.addEventListener("change", (event) => {
  console.log(event);
});

const oneDay = 24 * 60 * 60 * 1000;
cookieStore.set({
  name: "cookie1",
  value: "cookie1-value",
  expires: Date.now() + oneDay,
  domain: "example.com",
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CookieChangeEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CookieChangeEvent)
