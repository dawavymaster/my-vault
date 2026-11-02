---
title: 'MDN — SerialPort: setSignals() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/setSignals
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 91d936e2d22a7b222d5a8a166d3dac7794488510a904867f5587fafa79078593
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 185
---

# MDN — SerialPort: setSignals() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [SerialPort](Web-API-SerialPort--8ef5cd31c6.md) · [SerialPort: open() method](Web-API-SerialPort-open--047b95a893.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/setSignals) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serialport/setsignals/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serialport/setsignals/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.SerialPort.setSignals`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`setSignals()`** method of the [SerialPort](Web-API-SerialPort--8ef5cd31c6.md) interface sets control signals on the port and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when they are set.

## Syntax

```js-nolint
setSignals()
setSignals(options)
```

### Parameters

- `options` *[optional]*
  - : An object with any of the following values:
    - `dataTerminalReady`
      - : A boolean indicating whether to invoke the operating system to either assert (if true) or de-assert (if false) the "data terminal ready" or "DTR" signal on the serial port.
    - `requestToSend`
      - : A boolean indicating whether to invoke the operating system to either assert (if true) or de-assert (if false) the "request to send" or "RTS" signal on the serial port.
    - `break`
      - : A boolean indicating whether to invoke the operating system to either assert (if true) or de-assert (if false) the "break" signal on the serial port.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md).

### Exceptions

The returned `Promise` rejects with one of the following exceptions:

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : If `setSignals()` is called when the port is not open. Call [SerialPort.open()](Web-API-SerialPort-open--047b95a893.md) to open the port first.
- `NetworkError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : If the signals on the device could not be set.

## Examples

### Assert the data terminal ready signal

The following example asserts the DTR signal when a connection is established.

```js
await port.open({ baudRate: 9600 });
await port.setSignals({ dataTerminalReady: true });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/setSignals)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/setSignals)
