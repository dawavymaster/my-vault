---
title: 'MDN — BackgroundFetchRegistration: matchAll() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/matchAll
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9c37a80816d869dc8d8a6ae2a1c082b183a0dd21344f49620182bbbbc717c2ba
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 183
upstream_status:
- experimental
---

# MDN — BackgroundFetchRegistration: matchAll() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BackgroundFetchRegistration](Web-API-BackgroundFetchRegistration--4991c694d2.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Request](Web-API-Request--770242b0f7.md) · [Vary header](../web-http/Web-HTTP-Reference-Headers-Vary--c428ade074.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/matchAll) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/backgroundfetchregistration/matchall/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/backgroundfetchregistration/matchall/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.BackgroundFetchRegistration.matchAll`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/matchAll)*[worker availability: see upstream page]*

The **`matchAll()`** method of the [BackgroundFetchRegistration](Web-API-BackgroundFetchRegistration--4991c694d2.md) interface returns an array of matching [BackgroundFetchRecord](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRecord) objects.

## Syntax

```js-nolint
matchAll()
matchAll(request)
matchAll(request,options)
```

### Parameters

- `request` *[optional]*
  - : The [Request](Web-API-Request--770242b0f7.md) for which you are attempting to find records.
    This can be a [Request](Web-API-Request--770242b0f7.md) object or a URL. If this parameter is omitted, all records are included in the result.
- `options` *[optional]*
  - : An object that sets options for the `match` operation. The available
    options are:
    - `ignoreSearch` *[optional]*
      - : A boolean value that specifies whether to
        ignore the query string in the URL. For example, if set to
        `true` the `?value=bar` part of
        `https://example.com/?value=bar` would be ignored when performing a match.
        It defaults to `false`.
    - `ignoreMethod` *[optional]*
      - : A boolean value. When `true`,
        prevents matching operations from validating the [Request](Web-API-Request--770242b0f7.md) `http` method.
        If `false` (the default) only `GET` and `HEAD` are allowed.
    - `ignoreVary` *[optional]*
      - : A boolean value. When `true` indicates that the [Vary](../web-http/Web-HTTP-Reference-Headers-Vary--c428ade074.md) header should be ignored.
        It defaults to `false`.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an array of all matching [BackgroundFetchRecord](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRecord) objects.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if the [recordsAvailable](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/recordsAvailable) flag is `false`, indicating that there is no fetch in progress.

## Examples

Use `matchAll()` with no parameters to return all of the records in a background fetch.

```js
const records = await bgFetch.matchAll();
console.log(records); // an array of BackgroundFetchRecord objects
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/matchAll)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/matchAll)
