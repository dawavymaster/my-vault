---
title: MDN — BatteryManager
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/BatteryManager
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 43aff21db361f401fb5d35d58d7756b166f533a09fed2d27bf0f9c9eaaa53d49
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 182
---

# MDN — BatteryManager

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [Navigator: getBattery() method](Web-API-Navigator-getBattery--0cf3ec5c3c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/BatteryManager) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/batterymanager/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/batterymanager/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.BatteryManager`

## Reference text

*[secure context required]*

The **`BatteryManager`** interface of the [Battery Status API](https://developer.mozilla.org/en-US/docs/Web/API/Battery%20Status%20API) provides information about the system's battery charge level. The [navigator.getBattery()](Web-API-Navigator-getBattery--0cf3ec5c3c.md) method returns a promise that resolves with a `BatteryManager` interface.

Since Chrome 103, the `BatteryManager` interface of [Battery Status API](https://developer.mozilla.org/en-US/docs/Web/API/Battery%20Status%20API) only expose to secure context.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BatteryManager)

## Instance properties

_Also inherits properties from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [BatteryManager.charging](https://developer.mozilla.org/en-US/docs/Web/API/BatteryManager/charging) *[read-only]*
  - : A Boolean value indicating whether the battery is currently being charged.
- [BatteryManager.chargingTime](https://developer.mozilla.org/en-US/docs/Web/API/BatteryManager/chargingTime) *[read-only]*
  - : A number representing the remaining time in seconds until the battery is fully charged, or 0 if the battery is already fully charged.
- [BatteryManager.dischargingTime](https://developer.mozilla.org/en-US/docs/Web/API/BatteryManager/dischargingTime) *[read-only]*
  - : A number representing the remaining time in seconds until the battery is completely discharged and the system suspends.
- [BatteryManager.level](https://developer.mozilla.org/en-US/docs/Web/API/BatteryManager/level) *[read-only]*
  - : A number representing the system's battery charge level scaled to a value between 0.0 and 1.0.

## Instance methods

_Also inherits methods from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

## Events

_Also inherits events from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [chargingchange](https://developer.mozilla.org/en-US/docs/Web/API/BatteryManager/chargingchange_event)
  - : Fired when the battery charging state (the [charging](https://developer.mozilla.org/en-US/docs/Web/API/BatteryManager/charging) property) is updated.
- [chargingtimechange](https://developer.mozilla.org/en-US/docs/Web/API/BatteryManager/chargingtimechange_event)
  - : Fired when the battery charging time (the [chargingTime](https://developer.mozilla.org/en-US/docs/Web/API/BatteryManager/chargingTime) property) is updated.
- [dischargingtimechange](https://developer.mozilla.org/en-US/docs/Web/API/BatteryManager/dischargingtimechange_event)
  - : Fired when the battery discharging time (the [dischargingTime](https://developer.mozilla.org/en-US/docs/Web/API/BatteryManager/dischargingTime) property) is updated.
- [levelchange](https://developer.mozilla.org/en-US/docs/Web/API/BatteryManager/levelchange_event)
  - : Fired when the battery level (the [level](https://developer.mozilla.org/en-US/docs/Web/API/BatteryManager/level) property) is updated.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BatteryManager)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BatteryManager)

## See also

- The [Battery Status API](https://developer.mozilla.org/en-US/docs/Web/API/Battery%20Status%20API)
- [Navigator.getBattery()](Web-API-Navigator-getBattery--0cf3ec5c3c.md)
