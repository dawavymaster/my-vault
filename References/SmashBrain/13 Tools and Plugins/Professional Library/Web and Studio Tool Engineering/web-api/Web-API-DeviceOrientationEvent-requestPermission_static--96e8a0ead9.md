---
title: 'MDN — DeviceOrientationEvent: requestPermission() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent/requestPermission_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 43d14872949859101899de2abb90579326e757472b8550a11b1f5b72efb7d0c6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 191
---

# MDN — DeviceOrientationEvent: requestPermission() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [DeviceOrientationEvent](Web-API-DeviceOrientationEvent--13cfc2f980.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [User activation](../web-security/Web-Security-Defenses-User_activation--971dd5fee9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent/requestPermission_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/deviceorientationevent/requestpermission_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/deviceorientationevent/requestpermission_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.DeviceOrientationEvent.requestPermission_static`

## Reference text

*[secure context required]*

The **`requestPermission()`** static method of the [DeviceOrientationEvent](Web-API-DeviceOrientationEvent--13cfc2f980.md) interface requests the user's permission to access device orientation data from the accelerometer and gyroscope sensors. It can also request permission to access magnetometer data when absolute orientation is needed. This method requires [transient activation](https://developer.mozilla.org/en-US/docs/Glossary/transient%20activation), meaning that it must be triggered by a UI event such as a button click.

## Syntax

```js-nolint
DeviceOrientationEvent.requestPermission()
DeviceOrientationEvent.requestPermission(absolute)
```

### Parameters

- `absolute` *[optional]*
  - : A boolean indicating whether absolute orientation data is needed. When `true`, the permission request also includes the magnetometer sensor. Defaults to `false`.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a string which is either `"granted"` or `"denied"`.

### Exceptions

The returned promise rejects with the following exceptions:

- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The permission state is `"prompt"` and the calling function does not have [transient activation](https://developer.mozilla.org/en-US/docs/Glossary/transient%20activation).

## Security

[Transient user activation](../web-security/Web-Security-Defenses-User_activation--971dd5fee9.md) is required. The user has to interact with the page or a UI element in order for this feature to work.

## Examples

### Requesting device orientation permission on click

```js
document.querySelector("button").addEventListener("click", async () => {
  if (typeof DeviceOrientationEvent.requestPermission !== "function") {
    // The feature is not available, or does not need permission.
    return;
  }

  const permission = await DeviceOrientationEvent.requestPermission();
  if (permission === "granted") {
    window.addEventListener("deviceorientation", (event) => {
      console.log(`Alpha: ${event.alpha}`);
      console.log(`Beta: ${event.beta}`);
      console.log(`Gamma: ${event.gamma}`);
    });
  }
});
```

### Requesting absolute orientation permission

When absolute orientation data is needed (e.g., for compass-based applications), pass `true` as the `absolute` parameter. This additionally requests access to the magnetometer.

```js
document.querySelector("button").addEventListener("click", async () => {
  if (typeof DeviceOrientationEvent.requestPermission !== "function") {
    return;
  }

  const permission = await DeviceOrientationEvent.requestPermission(true);
  if (permission === "granted") {
    window.addEventListener("deviceorientationabsolute", (event) => {
      console.log(`Absolute alpha: ${event.alpha}`);
    });
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent/requestPermission_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DeviceOrientationEvent/requestPermission_static)

## See also

- [DeviceOrientationEvent](Web-API-DeviceOrientationEvent--13cfc2f980.md)
- [DeviceMotionEvent.requestPermission()](https://developer.mozilla.org/en-US/docs/Web/API/DeviceMotionEvent/requestPermission_static)
- [deviceorientation](https://developer.mozilla.org/en-US/docs/Web/API/Window/deviceorientation_event) event
- [deviceorientationabsolute](https://developer.mozilla.org/en-US/docs/Web/API/Window/deviceorientationabsolute_event) event
- [Detecting device orientation](https://developer.mozilla.org/en-US/docs/Web/API/Device%20orientation%20events/Detecting%20device%20orientation)
