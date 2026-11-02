---
title: MDN — SerialPort
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SerialPort
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 75d883cb5f7af4e70705bd48ffebc6114231bc5ea940f0f03107df8e2365b6a4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 364
---

# MDN — SerialPort

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) · [Serial](Web-API-Serial--c3d77c545f.md) · [SerialPort: close() method](Web-API-SerialPort-close--2fbd661666.md) · [SerialPort: connect event](Web-API-SerialPort-connect_event--5edf1393d8.md) · [SerialPort: connected property](Web-API-SerialPort-connected--c0107d59c1.md) · [SerialPort: getInfo() method](Web-API-SerialPort-getInfo--0013b42d49.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serialport/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serialport/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SerialPort`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The `SerialPort` interface of the [Web Serial API](Web-API-Web_Serial_API--ac6cb980c8.md) provides access to a serial port on the host device.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort)

## Constructor

Instances of this interface may be obtained by calling methods of the [Serial](Web-API-Serial--c3d77c545f.md) interface, therefore it has no constructor of its own.

## Instance properties

- [SerialPort.connected](Web-API-SerialPort-connected--c0107d59c1.md) *[read-only]*
  - : Returns a boolean value that indicates whether the port is logically connected to the device.
- [SerialPort.readable](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/readable) *[read-only]*
  - : Returns a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) for receiving data from the device connected to the port.
- [SerialPort.writable](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/writable) *[read-only]*
  - : Returns a [WritableStream](Web-API-WritableStream--fdacad6a88.md) for sending data to the device connected to the port.

## Instance methods

- [SerialPort.forget()](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/forget)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when access to the serial port is revoked. Calling this "forgets" the device, resetting any previously-set permissions so the calling site can no longer communicate with the port.
- [SerialPort.getInfo()](Web-API-SerialPort-getInfo--0013b42d49.md)
  - : Returns an object containing identifying information for the device available via the port.
- [SerialPort.open()](Web-API-SerialPort-open--047b95a893.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when the port is opened. By default the port is opened with 8 data bits, 1 stop bit and no parity checking.
- [SerialPort.setSignals()](Web-API-SerialPort-setSignals--fe509c8dab.md)
  - : Sets control signals on the port and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when they are set.
- [SerialPort.getSignals()](Web-API-SerialPort-getSignals--027071dff9.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an object containing the current state of the port's control signals.
- [SerialPort.close()](Web-API-SerialPort-close--2fbd661666.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when the port closes.

## Events

- [connect](Web-API-SerialPort-connect_event--5edf1393d8.md)
  - : Fired when the port connects to the device.
- [disconnect](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/disconnect_event)
  - : Fired when the port disconnects from the device.

## Examples

### Opening a port

Before communicating on a serial port it must be opened. Opening the port allows the site to specify the necessary parameters that control how data is transmitted and received. Developers should check the documentation for the device they are connecting to for the appropriate parameters.

```js
await port.open({ baudRate: 9600 /* pick your baud rate */ });
```

Once the `Promise` returned by `open()` resolves the `readable` and `writable` attributes can be accessed to get the [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) and [WritableStream](Web-API-WritableStream--fdacad6a88.md) instances for receiving data from and sending data to the connected device.

### Reading data from a port

The following example shows how to read data from a port. The outer loop handles non-fatal errors, creating a new reader until a fatal error is encountered and `readable` becomes `null`.

```js
while (port.readable) {
  const reader = port.readable.getReader();
  try {
    while (true) {
      const { value, done } = await reader.read();
      if (done) {
        // |reader| has been canceled.
        break;
      }
      // Do something with |value|…
    }
  } catch (error) {
    // Handle |error|…
  } finally {
    reader.releaseLock();
  }
}
```

### Writing data to a port

The following example shows how to write a string to a port. A [TextEncoder](https://developer.mozilla.org/en-US/docs/Web/API/TextEncoder) converts the string to a `Uint8Array` before transmission.

```js
const encoder = new TextEncoder();
const writer = port.writable.getWriter();
await writer.write(encoder.encode("PING"));
writer.releaseLock();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort)
