---
title: MDN — NDEFReader
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/NDEFReader
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f68edd30722b2d7ec117f0fa10bbabe531df273f6cb959ea21f6cbb04385e28c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 261
upstream_status:
- experimental
---

# MDN — NDEFReader

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [NDEFReader: scan() method](Web-API-NDEFReader-scan--4f81ed1b92.md) · [NDEFReader: write() method](Web-API-NDEFReader-write--a7836605d9.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/NDEFReader) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/ndefreader/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/ndefreader/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.NDEFReader`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/NDEFReader)

The **`NDEFReader`** interface of the [Web NFC API](https://developer.mozilla.org/en-US/docs/Web/API/Web_NFC_API) is used to read from and write data to compatible NFC devices, e.g., NFC tags supporting NDEF, when these devices are within the reader's magnetic induction field.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NDEFReader)

## Constructor

- [NDEFReader()](https://developer.mozilla.org/en-US/docs/Web/API/NDEFReader/NDEFReader) *[experimental]*
  - : Returns a new `NDEFReader` object.

## Instance methods

_The `NDEFReader` interface inherits the methods of [EventTarget](Web-API-EventTarget--2559768534.md), its parent interface._

- [NDEFReader.scan()](Web-API-NDEFReader-scan--4f81ed1b92.md) *[experimental]*
  - : Activates a reading device and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that either resolves when an NFC tag read operation is scheduled or rejects if a hardware or permission error is encountered. This method triggers a permission prompt if the "nfc" permission has not been previously granted.
- [NDEFReader.write()](Web-API-NDEFReader-write--a7836605d9.md) *[experimental]*
  - : Attempts to write an NDEF message to a tag and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that either resolves when a message has been written to the tag or rejects if a hardware or permission error is encountered. This method triggers a permission prompt if the "nfc" permission has not been previously granted.

## Events

_Inherits events from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [reading](https://developer.mozilla.org/en-US/docs/Web/API/NDEFReader/reading_event) *[experimental]*
  - : Fires when a new reading is available from compatible NFC devices.
- [readingerror](https://developer.mozilla.org/en-US/docs/Web/API/NDEFReader/readingerror_event) *[experimental]*
  - : Fires when a tag is in proximity of a reading device, but cannot be read.

## Examples

### Handling initial reads while writing

The example below shows how to coordinate between a common reading handler and one used specifically for a single write. In order to write, a tag needs to be found and read. This gives you the ability to check whether it is actually a tag that you want to write to. That's why it's recommended that you call `write()` from a reading event.

```js
const ndef = new NDEFReader();
let ignoreRead = false;

ndef.onreading = (event) => {
  if (ignoreRead) {
    return; // write pending, ignore read.
  }

  console.log("We read a tag, but not during pending write!");
};

function write(data) {
  ignoreRead = true;
  return new Promise((resolve, reject) => {
    ndef.addEventListener(
      "reading",
      (event) => {
        // Check if we want to write to this tag, or reject.
        ndef
          .write(data)
          .then(resolve, reject)
          .finally(() => (ignoreRead = false));
      },
      { once: true },
    );
  });
}

await ndef.scan();
try {
  await write("Hello World");
  console.log("We wrote to a tag!");
} catch (err) {
  console.error("Something went wrong", err);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NDEFReader)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NDEFReader)
