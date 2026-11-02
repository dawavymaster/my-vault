---
title: 'MDN — SerialPort: connected property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/connected
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0dd8d9148ae20f8096b2eaebfba2de80940ee98500f5175e69ccbfb0cfe5537f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 206
---

# MDN — SerialPort: connected property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Serial: requestPort() method](Web-API-Serial-requestPort--f82969eee9.md) · [SerialPort](Web-API-SerialPort--8ef5cd31c6.md) · [SerialPort: connect event](Web-API-SerialPort-connect_event--5edf1393d8.md) · [SerialPort: open() method](Web-API-SerialPort-open--047b95a893.md) · [`<button>` HTML button element](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/connected) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serialport/connected/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serialport/connected/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SerialPort.connected`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`connected`** read-only property of the [SerialPort](Web-API-SerialPort--8ef5cd31c6.md) interface returns a boolean value that indicates whether the port is [logically connected](Web-API-SerialPort-connect_event--5edf1393d8.md) to the device.

## Description

When a wireless device goes out of range of the host, any wireless serial port opened by a web app automatically closes, even though it stays logically connected. In such cases, the web app could attempt to reopen the port using [SerialPort.open()](Web-API-SerialPort-open--047b95a893.md).

However, if the wireless device was intentionally disconnected (for example, if the user chose to disconnect it using the operating system control panel), the web app should refrain from reopening the port to prevent reconnecting to the wireless device.

The following snippet shows how the `connected` property can be used to distinguish between these two cases:

```js
const ports = await navigator.serial.getPorts();
for (const port of ports) {
  if (port.connected) {
    // The port is logically connected
    // automatically try to reopen the port
    await port.open({ baudRate: 9600 });
  } else {
    // The port is not logically connected; at this point you could
    // prompt the user to make sure the Bluetooth device is available, and
    // Show a "connect" button to allow them to try opening the port if desired
  }
}
```

## Value

A boolean — `true` if the port is logically connected, and `false` if not.

## Examples

### Logging when a port is connected

The following snippet invokes [Serial.requestPort()](Web-API-Serial-requestPort--f82969eee9.md) when the user presses a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md), prompting them to choose a serial port to connect to, then logs a message to the console reporting the connection status:

```js
requestPortButton.addEventListener("click", async () => {
  const port = await navigator.serial.requestPort();
  console.log(`Requested serial port. Connected: ${port.connected}`);
});
```

### Logging connection status on connect and disconnect

You can use the following snippet to log the connection status when the [connect](Web-API-SerialPort-connect_event--5edf1393d8.md) and [disconnect](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/disconnect_event) events fire:

```js
navigator.serial.addEventListener("connect", ({ target: port }) => {
  console.log(`Connect event fired. Connected: ${port.connected}`);
});

navigator.serial.addEventListener("disconnect", ({ target: port }) => {
  console.log(`Disconnect event fired. Connected: ${port.connected}`);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/connected)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/connected)
