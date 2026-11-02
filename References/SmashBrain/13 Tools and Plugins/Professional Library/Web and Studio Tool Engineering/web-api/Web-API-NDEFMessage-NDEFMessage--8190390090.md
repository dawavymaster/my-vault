---
title: 'MDN — NDEFMessage: NDEFMessage() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/NDEFMessage/NDEFMessage
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a2b021b51d4d9330752d7d2573ebc6347b8d601a70038b27d648bbc918502f84
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 158
upstream_status:
- experimental
---

# MDN — NDEFMessage: NDEFMessage() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [NDEFRecord](Web-API-NDEFRecord--06f74985bc.md) · [Media types (MIME types)](../web-http/Web-HTTP-Guides-MIME_types--58888ec1a1.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) · [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) · [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/NDEFMessage/NDEFMessage) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/ndefmessage/ndefmessage/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/ndefmessage/ndefmessage/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.NDEFMessage.NDEFMessage`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/NDEFMessage/NDEFMessage)

The **`NDEFMessage()`** constructor creates a new [NDEFMessage](Web-API-NDEFMessage-NDEFMessage--8190390090.md) object, initialized with the given NDEF records.

## Syntax

```js-nolint
new NDEFMessage(records)
```

### Parameters

- `records`
  - : An array of objects with the following members:
    - `data` *[optional]*
      - : Contains the data to be transmitted; one of a string, an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), a [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md), a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md), or an array of nested records.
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

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NDEFMessage/NDEFMessage)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NDEFMessage/NDEFMessage)
