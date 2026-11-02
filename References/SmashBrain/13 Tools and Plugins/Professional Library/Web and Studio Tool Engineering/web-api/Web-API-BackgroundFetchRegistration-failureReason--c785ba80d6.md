---
title: 'MDN — BackgroundFetchRegistration: failureReason property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/failureReason
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 43fbb06d911d89d15c38c8a2405090e02f744762bd5dd257cd0d35993f554409
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 159
upstream_status:
- experimental
---

# MDN — BackgroundFetchRegistration: failureReason property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BackgroundFetchRegistration](Web-API-BackgroundFetchRegistration--4991c694d2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/failureReason) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/backgroundfetchregistration/failurereason/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/backgroundfetchregistration/failurereason/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.BackgroundFetchRegistration.failureReason`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/failureReason)*[worker availability: see upstream page]*

The **`failureReason`** read-only property of the [BackgroundFetchRegistration](Web-API-BackgroundFetchRegistration--4991c694d2.md) interface returns a string with a value that indicates a reason for a background fetch failure.

If the value of this property changes, the [progress](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/progress_event) event is fired at the associated [BackgroundFetchRegistration](Web-API-BackgroundFetchRegistration--4991c694d2.md) object.

## Value

One of the following strings:

- `""`
  - : The background fetch has not completed, or was successful.
- `"aborted"`
  - : The operation was canceled by the user, or [abort()](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/abort) was called.
- `"bad-status"`
  - : A response had a not-ok status (a status outside the range 200-299).
- `"fetch-error"`
  - : A fetch failed for other reasons, for example CORS, or a network failure.
- `"quota-exceeded"`
  - : Storage quota was reached during the operation.
- `"download-total-exceeded"`
  - : The provided `downloadTotal` was exceeded. This value was set when the background fetch was registered.

## Examples

Logging this property to the console prints the reason the fetch failed, or an empty string if it was successful or has not yet completed.

```js
console.log(bgFetch.failureReason);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/failureReason)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/failureReason)
