---
title: 'MDN — NDEFReader: scan() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/NDEFReader/scan
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ac9978fbda7bbfbbd0b2a13a10d9ce4271469d36191bb358dd69ec54c10b8a95
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 175
upstream_status:
- experimental
---

# MDN — NDEFReader: scan() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [NDEFReader](Web-API-NDEFReader--438981bdff.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/NDEFReader/scan) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/ndefreader/scan/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/ndefreader/scan/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.NDEFReader.scan`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/NDEFReader/scan)

The `scan()` method of the [NDEFReader](Web-API-NDEFReader--438981bdff.md) interface activates a reading device and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that either resolves when an NFC tag read operation is scheduled or rejects if a hardware or permission error is encountered. This method triggers a permission prompt if the "nfc" permission has not been previously granted.

## Syntax

```js-nolint
scan(options)
```

### Parameters

- `options` *[optional]*
  - : An object with the following properties:
    - `signal`
      - : An [AbortSignal](Web-API-AbortSignal--c81bb27051.md) that allows canceling this `scan()` operation.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves immediately after
scheduling read operations for the NFC adapter.

### Exceptions

This method doesn't throw exceptions; instead, it rejects the returned promise,
passing a [DOMException](Web-API-DOMException--e2b088cb9e.md) whose `name` is one of the
following:

- `AbortError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if the scan operation was aborted with the [AbortSignal](Web-API-AbortSignal--c81bb27051.md) passed in the `options` argument.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if there's already an ongoing scan.
- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if the permission for this operation was rejected.
- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if there is no NFC adapter compatible with Web NFC or a connection cannot be established.

## Examples

### Handle scanning errors

This example shows what happens when a scan promise rejects and `readingerror` is thrown.

```js
const ndef = new NDEFReader();
ndef
  .scan()
  .then(() => {
    console.log("Scan started successfully.");
    ndef.onreadingerror = (event) => {
      console.log(
        "Error! Cannot read data from the NFC tag. Try a different one?",
      );
    };
    ndef.onreading = (event) => {
      console.log("NDEF message read.");
    };
  })
  .catch((error) => {
    console.log(`Error! Scan failed to start: ${error}.`);
  });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NDEFReader/scan)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NDEFReader/scan)
