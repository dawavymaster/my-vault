---
title: 'MDN — HTMLMediaElement: setMediaKeys() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/setMediaKeys
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 23d1088e3c8cb0cf29cd4a6906e88c7f983883bb5024e90d3e0967ca1595883e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 153
---

# MDN — HTMLMediaElement: setMediaKeys() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [MediaKeys](Web-API-MediaKeys--5f869065bd.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/setMediaKeys) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/setmediakeys/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/setmediakeys/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLMediaElement.setMediaKeys`

## Reference text

*[secure context required]*

The **`setMediaKeys()`** method of the [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) interface sets the [MediaKeys](Web-API-MediaKeys--5f869065bd.md) that will be used to decrypt media during playback.

It returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills if the new keys are successfully set, or rejects if keys cannot be set.

## Syntax

```js-nolint
setMediaKeys(mediaKeys)
```

### Parameters

- `mediaKeys`
  - : A [MediaKeys](Web-API-MediaKeys--5f869065bd.md) object that the [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) can use for decryption of media data during playback.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md).

### Exceptions

The returned promise may reject an error:

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Media keys are already in the process of being attached, or the previous keys cannot be removed at the current time (for example, because the particular implementation does not allow removal during playback).
- [QuotaExceededError](https://developer.mozilla.org/en-US/docs/Web/API/QuotaExceededError)
  - : The passed keys are already in use by another element, or the browser is unable to use it with this element for other reasons.
- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The media keys that are currently associated with the media cannot be disassociated, because this is not supported by either the CDM or the browser.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/setMediaKeys)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/setMediaKeys)
