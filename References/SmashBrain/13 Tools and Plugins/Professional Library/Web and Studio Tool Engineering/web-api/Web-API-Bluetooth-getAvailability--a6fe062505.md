---
title: 'MDN — Bluetooth: getAvailability() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Bluetooth/getAvailability
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: eadd2afc7f45ef18f0540688561117d368abbf2d4ae19ddd2bc5bce2341be31e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 237
upstream_status:
- experimental
---

# MDN — Bluetooth: getAvailability() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Bluetooth: requestDevice() method](Web-API-Bluetooth-requestDevice--349315cb0e.md) · [Permissions-Policy: bluetooth directive](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-bluetooth--bb4a6df77b.md) · [Boolean](../web-javascript/Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Bluetooth/getAvailability) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/bluetooth/getavailability/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/bluetooth/getavailability/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Bluetooth.getAvailability`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Bluetooth/getAvailability)*[secure context required]*

The **`getAvailability()`** method of the [Bluetooth](https://developer.mozilla.org/en-US/docs/Web/API/Bluetooth) interface _nominally_ returns `true` if the user agent can support Bluetooth (because the device has a Bluetooth adapter), and `false` otherwise.

The word "nominally" is used because if permission to use the Web Bluetooth API is disallowed by the [`Permissions-Policy: bluetooth`](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-bluetooth--bb4a6df77b.md) permission, the method will always return `false`.
In addition, a user can configure their browser to return `false` from a `getAvailability()` call even if the browser does have an operational Bluetooth adapter, and vice versa. This setting value is ignored if access is blocked by the permission.

Even if `getAvailability()` returns `true` and the device actually has a Bluetooth adaptor, this does not necessarily mean that calling [navigator.bluetooth.requestDevice()](Web-API-Bluetooth-requestDevice--349315cb0e.md) will resolve with a [BluetoothDevice](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothDevice).
The Bluetooth adapter may not be powered, and a user might deny permission to use the API when prompted.

## Syntax

```js-nolint
getAvailability()
```

### Parameters

None.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a [Boolean](../web-javascript/Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md).

The [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) will resolve with a value of `false` if access is disallowed by [`Permissions-Policy: bluetooth`](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-bluetooth--bb4a6df77b.md), if the user has configured the browser to always resolve with `false`, or if the device does not have a Bluetooth adapter.
Otherwise it will resolve with `true`.

### Exceptions

None.

## Examples

The following snippet prints out a message in the console specifying whether or not Bluetooth is supported by the device:

```js
navigator.bluetooth.getAvailability().then((available) => {
  if (available) {
    console.log("This device supports Bluetooth!");
  } else {
    console.log("Doh! Bluetooth is not supported");
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Bluetooth/getAvailability)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Bluetooth/getAvailability)
