---
title: 'MDN — Document: hasStorageAccess() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/hasStorageAccess
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 930feb5e19855a74e3079c699b5b1e2f0d3c8198537adf67d5b21beca67fac69
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 344
---

# MDN — Document: hasStorageAccess() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: cookie property](Web-API-Document-cookie--d7837dab31.md) · [Document: requestStorageAccess() method](Web-API-Document-requestStorageAccess--6d3e6d7b2d.md) · [Storage Access API](Web-API-Storage_Access_API--f0efcb2aca.md) · [Using the Storage Access API](Web-API-Storage_Access_API-Using--207b45cee0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/hasStorageAccess) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/hasstorageaccess/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/hasstorageaccess/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Document.hasStorageAccess`

## Reference text

The **`hasStorageAccess()`** method of the [Document](Web-API-Document--50ea3a2869.md) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a boolean value indicating whether the document has access to [third-party](../web-privacy/Web-Privacy-Guides-Third-party_cookies--7440c9be01.md), [unpartitioned](Web-API-Storage_Access_API--f0efcb2aca.md) cookies.

This method is part of the [Storage Access API](Web-API-Storage_Access_API--f0efcb2aca.md).

> [!NOTE]
> This method is another name for [Document.hasUnpartitionedCookieAccess()](https://developer.mozilla.org/en-US/docs/Web/API/Document/hasUnpartitionedCookieAccess). There are no current plans to remove this method in favor of [Document.hasUnpartitionedCookieAccess()](https://developer.mozilla.org/en-US/docs/Web/API/Document/hasUnpartitionedCookieAccess).

## Syntax

```js-nolint
hasStorageAccess()
```

### Parameters

None.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a boolean value indicating whether the document has access to third-party cookies — `true` if it does, and `false` if not.

The result returned by this method can be inaccurate in a couple of circumstances:

1. The user may have active browser settings that block third-party cookies; in this case, `true` may be returned even though third-party cookies are still inaccessible. To handle such a situation, you should gracefully handle any errors resulting in cookie values being unretrievable; for example, inform the user that access to their personalized settings is blocked and invite them to sign in again to use them.
2. The browser might not block third-party cookie access by default; in this case, `false` may be returned even though third-party cookies are accessible, and storage access wouldn't need to be requested (i.e., via [Document.requestStorageAccess()](Web-API-Document-requestStorageAccess--6d3e6d7b2d.md)). To get around this issue, you could query [Document.cookie](Web-API-Document-cookie--d7837dab31.md) to find out whether your cookies are accessible, and call [Document.requestStorageAccess()](Web-API-Document-requestStorageAccess--6d3e6d7b2d.md) if they are not.

> [!NOTE]
> If the promise gets resolved and a user gesture event was being processed when the function was originally called, the resolve handler will run as if a user gesture was being processed, so it will be able to call APIs that require user activation.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the current [Document](Web-API-Document--50ea3a2869.md) is not yet active.

## Examples

```js
document.hasStorageAccess().then((hasAccess) => {
  if (hasAccess) {
    // storage access has been granted already.
    console.log("cookie access granted");
  } else {
    // storage access hasn't been granted already;
    // you may want to call requestStorageAccess().
    console.log("cookie access denied");
  }
});
```

> [!NOTE]
> See [Using the Storage Access API](Web-API-Storage_Access_API-Using--207b45cee0.md) for a more complete example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/hasStorageAccess)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/hasStorageAccess)

## See also

- [Document.hasUnpartitionedCookieAccess()](https://developer.mozilla.org/en-US/docs/Web/API/Document/hasUnpartitionedCookieAccess), [Document.requestStorageAccess()](Web-API-Document-requestStorageAccess--6d3e6d7b2d.md), [Document.requestStorageAccessFor()](https://developer.mozilla.org/en-US/docs/Web/API/Document/requestStorageAccessFor)
- [Using the Storage Access API](Web-API-Storage_Access_API-Using--207b45cee0.md)
- [Introducing Storage Access API](https://webkit.org/blog/8124/introducing-storage-access-api/) (WebKit blog)
