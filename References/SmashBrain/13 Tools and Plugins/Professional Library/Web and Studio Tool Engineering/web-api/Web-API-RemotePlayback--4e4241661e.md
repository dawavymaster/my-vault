---
title: MDN — RemotePlayback
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RemotePlayback
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 739ff49b94cd366dd963ee83b7738a505cb6309d6629850c7ddbf45e348ab82f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 238
---

# MDN — RemotePlayback

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [RemotePlayback: prompt() method](Web-API-RemotePlayback-prompt--096115b0fe.md) · [RemotePlayback: watchAvailability() method](Web-API-RemotePlayback-watchAvailability--b5da6ceae5.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RemotePlayback) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/remoteplayback/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/remoteplayback/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RemotePlayback`

## Reference text

The **`RemotePlayback`** interface of the [Remote Playback API](https://developer.mozilla.org/en-US/docs/Web/API/Remote%20Playback%20API) allows the page to detect availability of remote playback devices, then connect to and control playing on these devices.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RemotePlayback)

## Instance properties

_Also inherits properties from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [RemotePlayback.state](https://developer.mozilla.org/en-US/docs/Web/API/RemotePlayback/state) *[read-only]*
  - : Represents the `RemotePlayback` connection's state. One of:
    - `"connecting"`
      - : The user agent is attempting to initiate remote playback with the selected device.
    - `"connected"`
      - : The transition from local to remote playback has happened, all commands will now take place on the remote device.
    - `"disconnected"`
      - : The remote playback has not been initiated, has failed to initiate, or has been stopped.

## Instance methods

_Also inherits methods from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [RemotePlayback.watchAvailability()](Web-API-RemotePlayback-watchAvailability--b5da6ceae5.md)
  - : Watches the list of available remote playback devices and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a `callbackId` of an available remote playback device.
- [RemotePlayback.cancelWatchAvailability()](https://developer.mozilla.org/en-US/docs/Web/API/RemotePlayback/cancelWatchAvailability)
  - : Cancels the request to monitor the availability of remote playback devices.
- [RemotePlayback.prompt()](Web-API-RemotePlayback-prompt--096115b0fe.md)
  - : Prompts the user to select and give permission to connect to a remote playback device.

## Events

_Also inherits events from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [connecting](https://developer.mozilla.org/en-US/docs/Web/API/RemotePlayback/connecting_event)
  - : Fired when the user agent initiates remote playback.
- [connect](https://developer.mozilla.org/en-US/docs/Web/API/RemotePlayback/connect_event)
  - : Fired when the user agent successfully connects to the remote device.
- [disconnect](https://developer.mozilla.org/en-US/docs/Web/API/RemotePlayback/disconnect_event)
  - : Fired when the user agent disconnects from the remote device.

## Examples

The following example demonstrates a player with custom controls that support remote playback. Initially the button used to select a device is hidden:

```html
<video id="videoElement" src="https://example.org/media.ext">
  <button id="deviceBtn" class="hidden">Pick device</button>
</video>
```

```css
.hidden {
  display: none;
}
```

The [RemotePlayback.watchAvailability()](Web-API-RemotePlayback-watchAvailability--b5da6ceae5.md) method is used to watch for available remote playback devices. If a device is available, use the callback to show the button.

```js
const deviceBtn = document.getElementById("deviceBtn");
const videoElem = document.getElementById("videoElement");

function availabilityCallback(available) {
  // Show or hide the device picker button depending on device availability.
  if (available) {
    deviceBtn.classList.remove("hidden");
  } else {
    deviceBtn.classList.add("hidden");
  }
}

videoElem.remote.watchAvailability(availabilityCallback).catch(() => {
  // If the device cannot continuously watch available,
  // show the button to allow the user to try to prompt for a connection.
  deviceBtn.classList.remove("hidden");
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RemotePlayback)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RemotePlayback)
