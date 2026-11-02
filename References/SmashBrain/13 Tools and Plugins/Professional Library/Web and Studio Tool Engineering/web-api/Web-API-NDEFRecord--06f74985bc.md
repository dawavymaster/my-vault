---
title: MDN — NDEFRecord
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/NDEFRecord
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5b8bd90b81738da65c0ca78cac816678538b27747ee0398e0f3690fafe29b311
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 204
upstream_status:
- experimental
---

# MDN — NDEFRecord

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [NDEFRecord: NDEFRecord() constructor](Web-API-NDEFRecord-NDEFRecord--03c6317ac2.md) · [NDEFRecord: toRecords() method](Web-API-NDEFRecord-toRecords--efc9d8b519.md) · [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/NDEFRecord) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/ndefrecord/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/ndefrecord/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.NDEFRecord`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/NDEFRecord)

The **`NDEFRecord`** interface of the [Web NFC API](https://developer.mozilla.org/en-US/docs/Web/API/Web_NFC_API) provides data that can be read from, or written to, compatible NFC devices, e.g., NFC tags supporting NDEF.

## Constructor

- [NDEFRecord()](Web-API-NDEFRecord-NDEFRecord--03c6317ac2.md) *[experimental]*
  - : Returns a new `NDEFRecord`.

## Instance properties

- [NDEFRecord.recordType](https://developer.mozilla.org/en-US/docs/Web/API/NDEFRecord/recordType) *[experimental]* *[read-only]*
  - : Returns the record type of the record. Records must have either a standardized well-known type name such as `"empty"`, `"text"`, `"url"`, `"smart-poster"`, `"absolute-url"`, `"mime"`, or `"unknown"` or else an external type name, which consists of a domain name and custom type name separated by a colon (":").
- [NDEFRecord.mediaType](https://developer.mozilla.org/en-US/docs/Web/API/NDEFRecord/mediaType) *[experimental]* *[read-only]*
  - : Returns the [MIME type](https://developer.mozilla.org/en-US/docs/Glossary/MIME%20type) of the record. This value will be `null` if `recordType` is not equal to `"mime"`.
- [NDEFRecord.id](https://developer.mozilla.org/en-US/docs/Web/API/NDEFRecord/id) *[experimental]* *[read-only]*
  - : Returns the record identifier, which is an absolute or relative URL used to identify the record.
    > [!NOTE]
    > The uniqueness of the identifier is enforced only by the generator of the record.
- [NDEFRecord.data](https://developer.mozilla.org/en-US/docs/Web/API/NDEFRecord/data) *[experimental]* *[read-only]*
  - : Returns a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) containing the raw bytes of the record's payload.
- [NDEFRecord.encoding](https://developer.mozilla.org/en-US/docs/Web/API/NDEFRecord/encoding) *[experimental]* *[read-only]*
  - : Returns the encoding of a textual payload, or `null` otherwise.
- [NDEFRecord.lang](https://developer.mozilla.org/en-US/docs/Web/API/NDEFRecord/lang) *[experimental]* *[read-only]*
  - : Returns the language of a textual payload, or `null` if one was not supplied.

## Instance methods

- [NDEFRecord.toRecords()](Web-API-NDEFRecord-toRecords--efc9d8b519.md) *[experimental]*
  - : Converts [NDEFRecord.data](https://developer.mozilla.org/en-US/docs/Web/API/NDEFRecord/data) to a sequence of records. This allows parsing the payloads of record types which may contain nested records, such as smart poster and external type records.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NDEFRecord)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NDEFRecord)
