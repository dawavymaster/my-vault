---
title: 'MDN — BackgroundFetchRegistration: match() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/match
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7a93c97de132a3a15e86f585540fdd3b1d2ef93b246b410dcd50f897a2c1bd00
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 221
upstream_status:
- experimental
---

# MDN — BackgroundFetchRegistration: match() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BackgroundFetchRegistration](Web-API-BackgroundFetchRegistration--4991c694d2.md) · [BackgroundFetchRegistration: matchAll() method](Web-API-BackgroundFetchRegistration-matchAll--4c1f932ffb.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Request](Web-API-Request--770242b0f7.md) · [Vary header](../web-http/Web-HTTP-Reference-Headers-Vary--c428ade074.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/match) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/backgroundfetchregistration/match/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/backgroundfetchregistration/match/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.BackgroundFetchRegistration.match`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/match)*[worker availability: see upstream page]*

The **`match()`** method of the [BackgroundFetchRegistration](Web-API-BackgroundFetchRegistration--4991c694d2.md) interface returns the first matching [BackgroundFetchRecord](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRecord).

## Syntax

```js-nolint
match(request)
match(request, options)
```

### Parameters

- `request`
  - : The [Request](Web-API-Request--770242b0f7.md) for which you are attempting to find records.
    This can be a [Request](Web-API-Request--770242b0f7.md) object or a URL.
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

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with the first [BackgroundFetchRecord](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRecord) that matches
the request or [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) if no match is found.

> [!NOTE]
> `BackgroundFetchRegistration.match()` is basically identical to
> [BackgroundFetchRegistration.matchAll()](Web-API-BackgroundFetchRegistration-matchAll--4c1f932ffb.md), except that rather than resolving with an array of
> all matching records, it resolves with the first matching record only.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if you call `match()` when there are no fetches in progress. This state will be reflected by [BackgroundFetchRegistration.recordsAvailable](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/recordsAvailable) being set to `false`.

## Examples

In this example we look for a record with the URL "/ep-5.mp3". If a [BackgroundFetchRecord](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRecord) is found then we can return some information about it.

```js
bgFetch.match("/ep-5.mp3").then(async (record) => {
  if (!record) {
    console.log("No record found");
    return;
  }

  console.log(`Here's the request`, record.request);
  const response = await record.responseReady;
  console.log(`And here's the response`, response);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/match)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BackgroundFetchRegistration/match)
