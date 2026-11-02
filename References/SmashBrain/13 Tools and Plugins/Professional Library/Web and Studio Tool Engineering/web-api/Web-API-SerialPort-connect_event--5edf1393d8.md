---
title: 'MDN — SerialPort: connect event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/connect_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 75806c63eb29cf5f5a2156b30fa4592510f53bbaf3f87df8841b4e54fc55dd03
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 211
---

# MDN — SerialPort: connect event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event bubbling](../learn_web_development/Learn_web_development-Core-Scripting-Event_bubbling--b1228c72ad.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [Serial](Web-API-Serial--c3d77c545f.md) · [Serial: requestPort() method](Web-API-Serial-requestPort--f82969eee9.md) · [SerialPort](Web-API-SerialPort--8ef5cd31c6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/connect_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serialport/connect_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serialport/connect_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.SerialPort.connect_event`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`connect`** event of the [SerialPort](Web-API-SerialPort--8ef5cd31c6.md) interface is fired when the port connects to the device.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("connect", (event) => { })

onconnect = (event) => { }
```

## Event type

A generic [Event](Web-API-Event--dafe6b375e.md).

## Description

More specifically, the `connect` event fires when the port becomes **logically connected** to the device.
This happens after a user grants permission for a site to access the port that the device is attached to, following a [Serial.requestPort()](Web-API-Serial-requestPort--f82969eee9.md) call:

- In the case of a wired serial port, this occurs when the port is physically connected to the device, for example via USB.
- In the case of a wireless serial port (for example, Bluetooth RFCOMM), this occurs when the port makes one or more active connections to the device (for example via Bluetooth L2CAP channels).

### Bubbling

This event bubbles up to the [Serial](Web-API-Serial--c3d77c545f.md) instance that returned this interface.
The `event.target` property refers to the [SerialPort](Web-API-SerialPort--8ef5cd31c6.md) object that bubbles up.

For more information, see [Event bubbling](../learn_web_development/Learn_web_development-Core-Scripting-Event_bubbling--b1228c72ad.md).

## Examples

### Notify when a specific port connects

The [Serial.requestPort()](Web-API-Serial-requestPort--f82969eee9.md) method returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a [SerialPort](Web-API-SerialPort--8ef5cd31c6.md) chosen by the user.

```js
// Prompt user to choose a serial port
const port = await navigator.serial.requestPort();

port.addEventListener("connect", (event) => {
  // notify that the chosen port is connected
});
```

### Listening for any newly-connected ports

The `connect` event bubbles up to the [Serial](Web-API-Serial--c3d77c545f.md) object where you can listen for any newly-connected ports.

```js
navigator.serial.addEventListener("connect", (event) => {
  // notify that a new port is available
  // use `event.target` to refer to the newly-added port
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/connect_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/connect_event)

## See also

- [disconnect](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/disconnect_event) event
