---
title: 'MDN — SerialPort: getSignals() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/getSignals
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b0913b9da107367bd7a0c712e60644ebaa4d3106a40bca96d5d359ec3d3014a5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 181
---

# MDN — SerialPort: getSignals() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [SerialPort](Web-API-SerialPort--8ef5cd31c6.md) · [SerialPort: open() method](Web-API-SerialPort-open--047b95a893.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/getSignals) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serialport/getsignals/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serialport/getsignals/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.SerialPort.getSignals`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`getSignals()`** method of the [SerialPort](Web-API-SerialPort--8ef5cd31c6.md) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an object containing the current state of the port's control signals.

## Syntax

```js-nolint
getSignals()
```

### Parameters

None.

### Return value

Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an object containing the following members:

- `clearToSend`
  - : A boolean indicating to the other end of a serial connection that is clear to send data.
- `dataCarrierDetect`
  - : A boolean that toggles the control signal needed to communicate over a serial connection.
- `dataSetReady`
  - : A boolean indicating whether the device is ready to send and receive data.
- `ringIndicator`
  - : A boolean indicating whether a ring signal should be sent down the serial connection.

### Exceptions

The returned `Promise` rejects with one of the following exceptions:

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : If `getSignals()` is called when the port is not open. Call [SerialPort.open()](Web-API-SerialPort-open--047b95a893.md) to open the port first.
- `NetworkError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : If the signals on the device could not be read.

## Examples

### Check whether the device is ready to send and receive data

The following example reads the control signals from an open port and checks the `dataSetReady` property to determine whether the connected device is ready to communicate.

```js
const signals = await port.getSignals();
console.log(`Device ready: ${signals.dataSetReady}`);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/getSignals)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/getSignals)
