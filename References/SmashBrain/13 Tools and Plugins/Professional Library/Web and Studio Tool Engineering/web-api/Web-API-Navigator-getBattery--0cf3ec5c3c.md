---
title: 'MDN — Navigator: getBattery() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Navigator/getBattery
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: edbd221bd6cb9c7c24b4c1f0673c80cd7204981ac7d1ffb2eb454f0e4e80624b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 184
---

# MDN — Navigator: getBattery() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BatteryManager](Web-API-BatteryManager--238797d3d7.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) · [Permissions-Policy header](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/getBattery) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/getbattery/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/getbattery/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Navigator.getBattery`

## Reference text

*[secure context required]*

The **`getBattery()`** method provides information about the system's battery.
It returns a battery promise, which resolves with a [BatteryManager](Web-API-BatteryManager--238797d3d7.md) object providing some properties to get the battery status also some events you can handle to monitor the battery status.
This implements the [Battery Status API](https://developer.mozilla.org/en-US/docs/Web/API/Battery%20Status%20API); see that documentation for additional details, a guide to using the API, and sample code.

Since Chrome 103, the `Navigator.getBattery()` method of [Battery Status API](https://developer.mozilla.org/en-US/docs/Web/API/Battery%20Status%20API) only expose to secure context.

> [!NOTE]
> Access to this feature may be controlled by the [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) directive [battery](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/battery).

## Syntax

```js-nolint
getBattery()
```

### Parameters

None.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a [BatteryManager](Web-API-BatteryManager--238797d3d7.md) object which you can use to get information about the battery's state.

### Exceptions

- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Use of this feature was blocked by a [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md).

- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The User Agent does not expose battery information to insecure contexts and this method was called from an insecure context.

## Examples

This example fetches the current charging state of the battery and establishes a handler for the [chargingchange](https://developer.mozilla.org/en-US/docs/Web/API/BatteryManager/chargingchange_event) event, so that the charging state is recorded whenever it changes.

```js
let batteryIsCharging = false;

navigator.getBattery().then((battery) => {
  batteryIsCharging = battery.charging;

  battery.addEventListener("chargingchange", () => {
    batteryIsCharging = battery.charging;
  });
});
```

For more examples and details, see [Battery Status API](https://developer.mozilla.org/en-US/docs/Web/API/Battery%20Status%20API).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/getBattery)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/getBattery)

## See also

- [Battery Status API](https://developer.mozilla.org/en-US/docs/Web/API/Battery%20Status%20API)
- [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) [battery](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Permissions-Policy/battery) directive
