---
title: 'MDN — XRSystem: devicechange event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRSystem/devicechange_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 60fee6e7fa17161783ad11c486ffb80d35086e676e35af1fbde8b67ecc8e87f7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 259
upstream_status:
- experimental
---

# MDN — XRSystem: devicechange event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [MediaDevices](Web-API-MediaDevices--b5cbc18a23.md) · [MediaDevices: devicechange event](Web-API-MediaDevices-devicechange_event--a845aa76bc.md) · [XRSystem](Web-API-XRSystem--a9c08ad487.md) · [XRSystem: isSessionSupported() method](Web-API-XRSystem-isSessionSupported--8ea84d3e26.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRSystem/devicechange_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsystem/devicechange_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrsystem/devicechange_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.XRSystem.devicechange_event`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRSystem/devicechange_event)*[secure context required]*

A **`devicechange`** event is fired on an [XRSystem](Web-API-XRSystem--a9c08ad487.md) object whenever the availability of immersive XR devices has changed; for example, a VR headset or AR goggles have been connected or disconnected. It's a generic [Event](Web-API-Event--dafe6b375e.md) with no added properties.

> [!NOTE]
> Not to be confused with the [MediaDevices](Web-API-MediaDevices--b5cbc18a23.md) [devicechange](Web-API-MediaDevices-devicechange_event--a845aa76bc.md) event.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("devicechange", (event) => { })

ondevicechange = (event) => { }
```

If the use of WebXR has been blocked by an `xr-spatial-tracking` [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md), `devicechange` events will not fire.

## Event type

A generic [Event](Web-API-Event--dafe6b375e.md) with no added properties.

## Description

### Trigger

Triggered whenever the availability of immersive XR devices has changed. For example, when a VR headset or AR goggles have been connected or disconnected.

### Use cases

You can use this event to, for example, monitor for the availability of a WebXR-compatible device so that you can enable a UI element which the user can use to activate immersive mode. This is shown in the [example](#examples) below.

## Examples

The example shown here handles the `devicechange` event by toggling the availability of the "Enter XR" button based on whether or not any immersive devices are currently available.

```js
if (navigator.xr) {
  navigator.xr.addEventListener("devicechange", (event) => {
    navigator.xr.isSessionSupported("immersive-vr").then((immersiveOK) => {
      enableXRButton.disabled = !immersiveOK;
    });
  });
}
```

When `devicechange` is received, the handler set up in this code calls the `XR` method [isSessionSupported()](Web-API-XRSystem-isSessionSupported--8ea84d3e26.md) to find out if there's a device available that can handle immersive VR presentations. If there is, the button to enter XR mode is enabled; otherwise it's disabled.

You can also use the `ondevicechange` event handler property to set a single handler for `devicechange` events:

```js
if (navigator.xr) {
  navigator.xr.ondevicechange = (event) => {
    // …
  };
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSystem/devicechange_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRSystem/devicechange_event)
