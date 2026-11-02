---
title: MDN — Serial
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Serial
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0334752abc2d386a06d4e316dda2a028e05ce487f7e55e91061fc7d619cddac4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 263
---

# MDN — Serial

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Transient activation](../glossary/Glossary-Transient_activation--246fe34a03.md) · [Element: click event](Web-API-Element-click_event--d744aafd10.md) · [Serial: requestPort() method](Web-API-Serial-requestPort--f82969eee9.md) · [SerialPort](Web-API-SerialPort--8ef5cd31c6.md) · [SerialPort: connect event](Web-API-SerialPort-connect_event--5edf1393d8.md) · [Web Serial API](Web-API-Web_Serial_API--ac6cb980c8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Serial) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serial/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serial/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Serial`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The `Serial` interface of the [Web Serial API](Web-API-Web_Serial_API--ac6cb980c8.md) provides attributes and methods for finding and connecting to serial ports from a web page.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Serial)

## Instance methods

- [Serial.requestPort()](Web-API-Serial-requestPort--f82969eee9.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an instance of [SerialPort](Web-API-SerialPort--8ef5cd31c6.md) representing the device chosen by the user.
    This method must be called via [transient activation](../glossary/Glossary-Transient_activation--246fe34a03.md).

- [Serial.getPorts()](https://developer.mozilla.org/en-US/docs/Web/API/Serial/getPorts)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an array of [SerialPort](Web-API-SerialPort--8ef5cd31c6.md) objects representing serial ports connected to the host that the origin has permission to access.

## Events

The following events are available to `Serial` via event bubbling from [SerialPort](Web-API-SerialPort--8ef5cd31c6.md):

- `SerialPort` [connect](Web-API-SerialPort-connect_event--5edf1393d8.md) event
  - : An event fired when a port has been connected to the device.
- `SerialPort` [disconnect](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/disconnect_event) event
  - : An event fired when a port has been disconnected from the device.

## Examples

### Basic usage

The following example shows how a site can check for available ports and allow the user to grant it permission to access additional ports.

On load event listeners are added for the [connect](Web-API-SerialPort-connect_event--5edf1393d8.md) and [disconnect](https://developer.mozilla.org/en-US/docs/Web/API/SerialPort/disconnect_event) events so that the site can react when a device is connected or disconnected from the system. The [getPorts()](https://developer.mozilla.org/en-US/docs/Web/API/Serial/getPorts) method is then called to see which ports are connected that the site already has access to.

If the site doesn't have access to any connected ports it has to wait until it has user activation to proceed.
In this example we use a [click](Web-API-Element-click_event--d744aafd10.md) event handler on a button for this task.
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

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Serial)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Serial)
