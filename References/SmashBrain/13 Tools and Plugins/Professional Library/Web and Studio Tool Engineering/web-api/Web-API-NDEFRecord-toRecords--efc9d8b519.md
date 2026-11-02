---
title: 'MDN — NDEFRecord: toRecords() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/NDEFRecord/toRecords
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 28e9e7c5e19d9e9ddb63e815a4fa9580956846aca03585fc40fa5375ffe9fc35
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 194
upstream_status:
- experimental
---

# MDN — NDEFRecord: toRecords() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [NDEFMessage: NDEFMessage() constructor](Web-API-NDEFMessage-NDEFMessage--8190390090.md) · [NDEFRecord](Web-API-NDEFRecord--06f74985bc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/NDEFRecord/toRecords) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/ndefrecord/torecords/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/ndefrecord/torecords/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.NDEFRecord.toRecords`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/NDEFRecord/toRecords)

The **`toRecords()`**
method of the [NDEFRecord](Web-API-NDEFRecord--06f74985bc.md) interface converts
[NDEFRecord.data](https://developer.mozilla.org/en-US/docs/Web/API/NDEFRecord/data) to a sequence of records based on
[NDEFRecord.recordType](https://developer.mozilla.org/en-US/docs/Web/API/NDEFRecord/recordType), and returns the result. This allows
parsing the payloads of record types which may contain nested records, such
as smart poster and external type records.

## Syntax

```js-nolint
toRecords()
```

### Parameters

None.

### Return value

A list of [NDEFRecord](Web-API-NDEFRecord--06f74985bc.md)s.

### Exceptions

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Indicates that the [User Agent](https://developer.mozilla.org/en-US/docs/Glossary/User%20Agent) does not know how to parse this combination of
    [NDEFRecord.data](https://developer.mozilla.org/en-US/docs/Web/API/NDEFRecord/data) and [NDEFRecord.recordType](https://developer.mozilla.org/en-US/docs/Web/API/NDEFRecord/recordType).

## Examples

Read an external record with an NDEF message as payload

The example uses external type records to create application-defined records.
These records may contain an [NDEFMessage](Web-API-NDEFMessage-NDEFMessage--8190390090.md) as payload, with its own
[NDEFRecord](Web-API-NDEFRecord--06f74985bc.md) objects, including local types that are used in the
context of the application. Notice that the smart poster record type also
contains an NDEF message as payload.

Because NDEF gives no guarantee on the ordering of records, using an external
type record with an NDEF message as payload can be useful for encapsulating
related data.

This example shows how to read an external record for social posts, which
contains an [NDEFMessage](Web-API-NDEFMessage-NDEFMessage--8190390090.md), containing a text record and a record
with the local type "act" (action), with a definition borrowed from smart
poster, but used in local application context.

```js
const ndefReader = new NDEFReader();
await ndefReader.scan();
ndefReader.onreading = (event) => {
  const externalRecord = event.message.records.find(
    (record) => record.type === "example.com:smart-poster",
  );

  let action, text;

  for (const record of externalRecord.toRecords()) {
    if (record.recordType === "text") {
      const decoder = new TextDecoder(record.encoding);
      text = decoder.decode(record.data);
    } else if (record.recordType === ":act") {
      action = record.data.getUint8(0);
    }
  }

  switch (action) {
    case 0: // do the action
      console.log(`Post "${text}" to timeline`);
      break;
    case 1: // save for later
      console.log(`Save "${text}" as a draft`);
      break;
    case 2: // open for editing
      console.log(`Show editable post with "${text}"`);
      break;
  }
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NDEFRecord/toRecords)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NDEFRecord/toRecords)
