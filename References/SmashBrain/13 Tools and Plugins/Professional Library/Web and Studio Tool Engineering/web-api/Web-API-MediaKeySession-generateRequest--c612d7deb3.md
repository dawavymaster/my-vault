---
title: 'MDN — MediaKeySession: generateRequest() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaKeySession/generateRequest
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 02fe4d8b25d2df4b5b0988fd74eaa8f5c003656cfaaf77502ca630ddaf555605
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 194
---

# MDN — MediaKeySession: generateRequest() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [MediaKeySession](Web-API-MediaKeySession--9148eb06a1.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) · [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaKeySession/generateRequest) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediakeysession/generaterequest/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediakeysession/generaterequest/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.MediaKeySession.generateRequest`

## Reference text

*[secure context required]*

The `generateRequest()` method of the [MediaKeySession](Web-API-MediaKeySession--9148eb06a1.md) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) after generating a license request based on initialization data.

## Syntax

```js-nolint
generateRequest(initDataType, initData)
```

### Parameters

- `initDataType`
  - : A string that specifies the format of the `initData` parameter. This must be one of the following values:
    - `"cenc"`: The `initData` parameter uses the [`"cenc"`](https://w3c.github.io/encrypted-media/format-registry/initdata/cenc.html) format.
    - `"keyids"`: The `initData` parameter uses the [`"keyids"`](https://w3c.github.io/encrypted-media/format-registry/initdata/keyids.html) format.
    - `"webm"`: The `initData` parameter uses the [`"webm"`](https://w3c.github.io/encrypted-media/format-registry/initdata/webm.html) format.
- `initData`
  - : Initialization data for the request, in the format specified by `initDataType`. It is an instance of any of the following types:
    - [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)
    - [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md)
    - [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md)

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md).

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Raised if `initDataType` is an empty string, if `initData` is an empty array, or if the provided `initData` is not valid according to the specified `initDataType`.
- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Raised if the Key System implementation associated with the `MediaKeySession` object does not support the provided `initDataType`, if the sanitized initialization data is empty, or if the sanitized initialization data is not supported by the content decryption module (CDM).
- [QuotaExceededError](https://developer.mozilla.org/en-US/docs/Web/API/QuotaExceededError)
  - : Raised if the operation fails due to a lack of resources on the user agent or CDM.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Raised if the `MediaKeySession` object is in a `closing` or `closed` state, or if it has already been initialized.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaKeySession/generateRequest)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaKeySession/generateRequest)
