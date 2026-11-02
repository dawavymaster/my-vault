---
title: 'MDN — SerialPort: close() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/close
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 035d2c7288159a68f0017efbdede59565fd830ede6f707c4950c5ee85b7bc244
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 226
---

# MDN — SerialPort: close() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) · [ReadableStreamDefaultReader](Web-API-ReadableStreamDefaultReader--4c24c78c2b.md) · [ReadableStreamDefaultReader: cancel() method](Web-API-ReadableStreamDefaultReader-cancel--4706b39fcf.md) · [ReadableStreamDefaultReader: read() method](Web-API-ReadableStreamDefaultReader-read--3d3dd8da97.md) · [SerialPort](Web-API-SerialPort--8ef5cd31c6.md) · [TransformStream](Web-API-TransformStream--11290d7e0d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/close) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serialport/close/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serialport/close/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.SerialPort.close`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`close()`** method of the [SerialPort](Web-API-SerialPort--8ef5cd31c6.md) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when the port closes.

## Syntax

```js-nolint
close()
```

### Parameters

None.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md).

## Description

`close()` closes the serial port if previously-locked [SerialPort.readable](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/readable) and [SerialPort.writable](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/writable) members are unlocked, meaning the `releaseLock()` methods have been called for their respective reader and writer.

However, when continuously reading data from a serial device using a loop, the associated [readable stream](Web-API-ReadableStream--7dbce3b88a.md) will always be locked until the [reader](Web-API-ReadableStreamDefaultReader--4c24c78c2b.md) encounters an error. In this case, calling [`reader.cancel()`](Web-API-ReadableStreamDefaultReader-cancel--4706b39fcf.md) will force [`reader.read()`](Web-API-ReadableStreamDefaultReader-read--3d3dd8da97.md) to resolve immediately with `{ value: undefined, done: true }` allowing the loop to call [`reader.releaseLock()`](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamDefaultReader/releaseLock).

Closing a serial port is more complicated when using [transform streams](Web-API-TransformStream--11290d7e0d.md). See [Close a serial port](https://developer.chrome.com/docs/capabilities/serial#close-port) for guidance.

## Examples

### Closing a port after reading once the stream is done

The following example shows how to close a port after continuously reading data from it, once the stream is done.
A `keepReading` flag controls when to stop reading.
A button click sets `keepReading` to `false` and cancels the reader, which causes `reader.read()` to resolve immediately so the loop can release the lock and `close()` can be called.

```js
// Without transform streams.

let keepReading = true;
let reader;

async function readUntilClosed() {
  while (port.readable && keepReading) {
    reader = port.readable.getReader();
    try {
      while (true) {
        const { value, done } = await reader.read();
        if (done) {
          // reader.cancel() has been called.
          break;
        }
        // value is a Uint8Array.
        console.log(value);
      }
    } catch (error) {
      // Handle error...
    } finally {
      // Allow the serial port to be closed later.
      reader.releaseLock();
    }
  }

  await port.close();
}

const closedPromise = readUntilClosed();

document.querySelector("button").addEventListener("click", async () => {
  // User clicked a button to close the serial port.
  keepReading = false;
  // Force reader.read() to resolve immediately and subsequently
  // call reader.releaseLock() in the loop example above.
  reader.cancel();
  await closedPromise;
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/close)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/close)
