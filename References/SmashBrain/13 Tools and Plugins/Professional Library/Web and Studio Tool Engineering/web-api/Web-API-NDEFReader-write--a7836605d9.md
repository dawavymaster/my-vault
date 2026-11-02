---
title: 'MDN — NDEFReader: write() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/NDEFReader/write
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 16fce7aef993facabc006f90efc727d925a87f8a486bf1f52180d3497486278f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 477
upstream_status:
- experimental
---

# MDN — NDEFReader: write() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [NDEFReader](Web-API-NDEFReader--438981bdff.md) · [NDEFRecord](Web-API-NDEFRecord--06f74985bc.md) · [Media types (MIME types)](../web-http/Web-HTTP-Guides-MIME_types--58888ec1a1.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/NDEFReader/write) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/ndefreader/write/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/ndefreader/write/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.NDEFReader.write`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/NDEFReader/write)

The `write()` method of the [NDEFReader](Web-API-NDEFReader--438981bdff.md) interface attempts to write an NDEF message to a tag and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that either resolves when a message has been written to the tag or rejects if a hardware or permission error is encountered. This method triggers a permission prompt if the "nfc" permission has not been previously granted.

## Syntax

```js-nolint
write(message)
write(message, options)
```

### Parameters

- `message`
  - : The message to be written, either a string, an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), a [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md),
    a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md), or an array of records. A record has the following members:
    - `data` *[optional]*
      - : Contains the data to be transmitted, a string, an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), a [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md),
        a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md), or an array of nested records
    - `encoding` *[optional]*
      - : A string specifying the record's encoding.
    - `id` *[optional]*
      - : A developer-defined identifier for the record.
    - `lang` *[optional]*
      - : A valid [BCP 47 language tag](https://developer.mozilla.org/en-US/docs/Glossary/BCP%2047%20language%20tag).
    - `mediaType` *[optional]*
      - : A valid [MIME type](../web-http/Web-HTTP-Guides-MIME_types--58888ec1a1.md).
    - `recordType`
      - : A string indicating the type of data stored in `data`. It must be one of the following values:
        - `"absolute-url"`
          - : An absolute URL to the data.
        - `"empty"`
          - : An empty [NDEFRecord](Web-API-NDEFRecord--06f74985bc.md).
        - `"mime"`
          - : A valid [MIME type](../web-http/Web-HTTP-Guides-MIME_types--58888ec1a1.md).
        - `"smart-poster"`
          - : A smart poster as defined by the [NDEF-SMARTPOSTER](https://w3c.github.io/web-nfc/#bib-ndef-smartposter) specification.
        - `"text"`
          - : Text as defined by the [NDEF-TEXT](https://w3c.github.io/web-nfc/#bib-ndef-text) specification.
        - `"unknown"`
          - : The record type is not known.
        - `"URL"`
          - : A URL as defined by the [NDEF-URI](https://w3c.github.io/web-nfc/#bib-ndef-uri) specification.

- `options` *[optional]*
  - : An object with the following properties:
    - `overwrite`
      - : A boolean value specifying whether or not existing records should be overwritten, if such exists.
    - `signal` *[optional]*
      - : An [AbortSignal](Web-API-AbortSignal--c81bb27051.md) that allows the current write operation to be canceled.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that either resolves when a message has been written to the tag or rejects if a hardware or permission error is encountered.

### Exceptions

This method doesn't throw exceptions; instead, it rejects the returned promise,
passing a [DOMException](Web-API-DOMException--e2b088cb9e.md) whose `name` is one of the
following:

- `AbortError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The scan operation was aborted with the [AbortSignal](Web-API-AbortSignal--c81bb27051.md) passed in the `options` argument.
- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The permission for this operation was rejected or `overwrite` is
    `false` and there are already records on the tag.
- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : There is no NFC adapter compatible with Web NFC, or the available NFC adapter does
    not support pushing messages, or connection cannot be established.
- `NotReadableError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The UA is not allowed to access underlying NFC adapter (e.g., due to user
    preference).
- `NetworkError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Transfer failed after it already started (e.g., the tag was removed from the
    reader).

## Examples

### Write a text string

The following example shows how to write a string to an NFC tag and process any errors that occur.

```js
const ndef = new NDEFReader();
ndef
  .write("Hello World")
  .then(() => {
    console.log("Message written.");
  })
  .catch((error) => {
    console.log(`Write failed :-( try again: ${error}.`);
  });
```

### Write a URL

The following example shows how to write a record object (described above) to an NFC tag and process any errors that occur.

```js
const ndef = new NDEFReader();
try {
  await ndef.write({
    records: [{ recordType: "url", data: "http://example.com/" }],
  });
} catch {
  console.log("Write failed :-( try again.");
}
```

### Scheduling a write with a timeout

It's sometimes useful to set a time limit on a write operation. For example, you ask the user to touch a tag, but no tag is found within a certain amount of time, then you time out.

```js
const ndef = new NDEFReader();
ndef.onreading = (event) => console.log("We read a tag!");

function write(data, { timeout } = {}) {
  return new Promise((resolve, reject) => {
    const controller = new AbortController();
    controller.signal.onabort = () =>
      reject(new Error("Time is up, bailing out!"));
    setTimeout(() => controller.abort(), timeout);

    ndef.addEventListener(
      "reading",
      (event) => {
        ndef.write(data, { signal: controller.signal }).then(resolve, reject);
      },
      { once: true },
    );
  });
}

await ndef.scan();
try {
  // Let's wait for 5 seconds only.
  await write("Hello World", { timeout: 5_000 });
} catch (err) {
  console.error("Something went wrong", err);
} finally {
  console.log("We wrote to a tag!");
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NDEFReader/write)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NDEFReader/write)
