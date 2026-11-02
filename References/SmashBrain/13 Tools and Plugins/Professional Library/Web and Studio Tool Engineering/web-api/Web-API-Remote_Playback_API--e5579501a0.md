---
title: MDN — Remote Playback API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Remote_Playback_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4362ca62788d1813bce2cdfe93a3866e1df866ca1ae6c3f749359f5823d73122
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 250
---

# MDN — Remote Playback API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [RemotePlayback](Web-API-RemotePlayback--4e4241661e.md) · [RemotePlayback: watchAvailability() method](Web-API-RemotePlayback-watchAvailability--b5da6ceae5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Remote_Playback_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/remote_playback_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/remote_playback_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.RemotePlayback`
- spec-urls: `https://w3c.github.io/remote-playback/`

## Reference text

[MDN DefaultAPISidebar — Remote Playback API](https://developer.mozilla.org/en-US/docs/Web/API/Remote_Playback_API)

The **Remote Playback API** extends the [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) to enable the control of media played on a remote device.

## Concepts and Usage

Remote playback devices are connected devices such as TVs, projectors, or speakers. The API takes into account wired devices connected via HDMI or DVI, and wireless devices, for example Chromecast or AirPlay.

The API enables a page, which has a media element such as a video or audio file, to initiate and control playback of that media on a connected remote device. For example, playing a video on a connected TV.

> [!NOTE]
> Safari for iOS has some APIs which enable remote playback on AirPlay. Details of these can be found in [the Safari 9.0 release notes](https://developer.apple.com/library/archive/releasenotes/General/WhatsNewInSafari/Articles/Safari_9_0.html#//apple_ref/doc/uid/TP40014305-CH9-SW16).
>
> Android versions of Firefox and Chrome also contain some remote playback features. These devices will show a Cast button if there is a Cast device available in the local network.

## Interfaces

- [RemotePlayback](Web-API-RemotePlayback--4e4241661e.md)
  - : Allows the page to detect availability of remote playback devices, then connect to and control playing on these devices.

### Extensions to other interfaces

- [HTMLMediaElement.disableRemotePlayback](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/disableRemotePlayback)
  - : A boolean that sets or returns the remote playback state, indicating whether the media element is allowed to have a remote playback UI.
- [HTMLMediaElement.remote](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/remote) *[read-only]*
  - : Return a [RemotePlayback](Web-API-RemotePlayback--4e4241661e.md) object instance associated with the media element.

## Examples

The following example demonstrates a player with custom controls that supports remote playback. Initially the button used to select a device is hidden.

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

The [RemotePlayback.watchAvailability()](Web-API-RemotePlayback-watchAvailability--b5da6ceae5.md) method watches for available remote playback devices. If a device is available, use the callback to show the button.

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
  deviceBtn.style.display = "inline";
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Remote_Playback_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Remote_Playback_API)
