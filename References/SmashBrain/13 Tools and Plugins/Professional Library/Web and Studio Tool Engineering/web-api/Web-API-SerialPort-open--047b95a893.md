---
title: 'MDN — SerialPort: open() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/open
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6029a97dd97ddaf87bacc1ac00b1e7a0f541cbf02af551ec19e23fd35dedff72
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 249
---

# MDN — SerialPort: open() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [SerialPort](Web-API-SerialPort--8ef5cd31c6.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/open) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serialport/open/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serialport/open/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.SerialPort.open`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`open()`** method of the [SerialPort](Web-API-SerialPort--8ef5cd31c6.md) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when the port is opened. By default the port is opened with 8 data bits, 1 stop bit and no parity checking. The `baudRate` parameter is required.

## Syntax

```js-nolint
open(options)
```

### Parameters

- `options`
  - : An object with any of the following values:
    - `baudRate`
      - : A positive, non-zero value indicating the baud rate at which serial communication should be established.
    - `bufferSize` *[optional]*
      - : An unsigned long integer indicating the size of the read and write buffers that are to be established. If not passed, defaults to 255.
    - `dataBits` *[optional]*
      - : An integer value of 7 or 8 indicating the number of data bits per frame. If not passed, defaults to 8.
    - `flowControl` *[optional]*
      - : The flow control type, either `"none"` or `"hardware"`. The default value is `"none"`.
    - `parity` *[optional]*
      - : The parity mode, either `"none"`, `"even"`, or `"odd"`. The default value is `"none"`.
    - `stopBits` *[optional]*
      - : An integer value of 1 or 2 indicating the number of stop bits at the end of the frame. If not passed, defaults to 1.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md).

### Exceptions

The returned `Promise` rejects with one of the following exceptions:

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : If `open()` is called when the port is already open.
- `NetworkError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : If the attempt to open the port failed.

## Examples

Before communicating on a serial port it must be opened. Opening the port allows the site to specify the necessary parameters that control how data is transmitted and received. Developers should check the documentation for the device they are connecting to for the appropriate parameters.

```js
await port.open({ baudRate: 9600 /* pick your baud rate */ });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/open)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/open)
