---
title: MDN — Web Serial API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Web_Serial_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: de7bb5738a52a00cdb60ee8b18bfd2f7a7d1d7cc2b88c2164a9213ecbf25e330
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 455
---

# MDN — Web Serial API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: click event](Web-API-Element-click_event--d744aafd10.md) · [Serial](Web-API-Serial--c3d77c545f.md) · [Serial: requestPort() method](Web-API-Serial-requestPort--f82969eee9.md) · [SerialPort](Web-API-SerialPort--8ef5cd31c6.md) · [WebHID API](Web-API-WebHID_API--dea2b0d770.md) · [WebUSB API](Web-API-WebUSB_API--430c33e656.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Web_Serial_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_serial_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_serial_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.Serial`

## Reference text

[MDN DefaultAPISidebar — Web Serial API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Serial_API)*[secure context required]**[worker availability: see upstream page]*

The **Web Serial API** provides a way for websites to read from and write to serial devices. These devices may be connected via a serial port, or be USB or Bluetooth devices that emulate a serial port.

## Concepts and Usage

The Web Serial API provides the ability to connect to devices that communicate via a serial protocol.
This includes USB and Bluetooth devices that connect over USB or Bluetooth but expose a virtual serial port to the operating system (via USB CDC-ACM or Bluetooth SPP).

Note that these are distinct from devices accessed via the [WebUSB API](Web-API-WebUSB_API--430c33e656.md), — which provides raw access to USB devices that have not been claimed by an OS driver — or input devices that use the USB HID class, which are accessible via the [WebHID API](Web-API-WebHID_API--dea2b0d770.md).

Examples of serial devices include 3D printers, ESP32 devices, and microcontrollers such as the [BBC micro:bit board](https://microbit.org/).

## Interfaces

- [Serial](Web-API-Serial--c3d77c545f.md) *[experimental]*
  - : Provides attributes and methods for finding and connecting to serial ports from a web page.
- [SerialPort](Web-API-SerialPort--8ef5cd31c6.md) *[experimental]*
  - : Provides access to a serial port on the host device.

## Extensions to other interfaces

- [Navigator.serial](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/serial) *[read-only]* *[experimental]*
  - : Returns a [Serial](Web-API-Serial--c3d77c545f.md) object, which represents the main thread entry point into the Web Serial API.
- [WorkerNavigator.serial](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/serial) *[read-only]* *[experimental]*
  - : Returns a [Serial](Web-API-Serial--c3d77c545f.md) object, which represents the worker entry point into the Web Serial API.

## HTTP headers

- [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) [serial](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/serial) directive
  - : Controls whether the current document is allowed to use the Web Serial API to communicate with serial devices, either directly connected via a serial port, or via USB or Bluetooth devices emulating a serial port.

## Examples

The following examples demonstrate some of the functionality provided by the Web Serial API.

### Checking for available ports

The following example shows how to check for available ports and allows the user to grant it permission to access additional ports.

The `connect` and `disconnect` events let sites react when a device is connected or disconnected from the system. The [getPorts()](https://developer.mozilla.org/en-US/docs/Web/API/Serial/getPorts) method is then called to see connected ports that the site already has access to.

If the site doesn't have access to any connected ports it has to wait until it has user activation to proceed.
In this example, we use a [click](Web-API-Element-click_event--d744aafd10.md) event handler on a button for this task.
A filter is passed to [requestPort()](Web-API-Serial-requestPort--f82969eee9.md) with a USB vendor ID in order to limit the set of devices shown to the user to only USB devices built by a particular manufacturer.

```js
navigator.serial.addEventListener("connect", (e) => {
  // Connect to `e.target` or add it to a list of available ports.
});

navigator.serial.addEventListener("disconnect", (e) => {
  // Remove `e.target` from the list of available ports.
});

navigator.serial.getPorts().then((ports) => {
  // Initialize the list of available ports with `ports` on page load.
});

button.addEventListener("click", () => {
  const usbVendorId = 0xabcd;
  navigator.serial
    .requestPort({ filters: [{ usbVendorId }] })
    .then((port) => {
      // Connect to `port` or add it to the list of available ports.
    })
    .catch((e) => {
      // The user didn't select a port.
    });
});
```

### Reading data from a port

The following example shows how to read data from a port.
The outer loop handles non-fatal errors, creating a new reader until a fatal error is encountered and [SerialPort.readable](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/readable) becomes `null`.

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
      // Do something with |value|...
    }
  } catch (error) {
    // Handle |error|...
  } finally {
    reader.releaseLock();
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_Serial_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_Serial_API)

## See also

- [Read from and write to a serial port](https://developer.chrome.com/docs/capabilities/serial)
- [Getting started with the Web Serial API](https://codelabs.developers.google.com/codelabs/web-serial#0)
