---
title: MDN — Battery Status API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Battery_Status_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9c385bd3604a137f7a09f9be1425e2dea21e3fd6ecfcabbbd613f69cd21dee33
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 171
---

# MDN — Battery Status API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BatteryManager](Web-API-BatteryManager--238797d3d7.md) · [Navigator: getBattery() method](Web-API-Navigator-getBattery--0cf3ec5c3c.md) · [Web Workers API](Web-API-Web_Workers_API--375311b38e.md) · [WorkerNavigator](Web-API-WorkerNavigator--25bfc519f1.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Battery_Status_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/battery_status_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/battery_status_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.BatteryManager', 'api.Navigator.getBattery']`
- spec-urls: `https://w3c.github.io/battery/`

## Reference text

[MDN DefaultAPISidebar — Battery API](https://developer.mozilla.org/en-US/docs/Web/API/Battery_Status_API)*[secure context required]*

The **Battery Status API**, more often referred to as the **Battery API**, provides information about the system's battery charge level and lets you be notified by events that are sent when the battery level or charging status change. This can be used to adjust your app's resource usage to reduce battery drain when the battery is low, or to save changes before the battery runs out in order to prevent data loss.

> [!NOTE]
> This API is _not available_ in [Web Workers](Web-API-Web_Workers_API--375311b38e.md) (not exposed via [WorkerNavigator](Web-API-WorkerNavigator--25bfc519f1.md)).

## Interfaces

- [BatteryManager](Web-API-BatteryManager--238797d3d7.md)
  - : Provides information about the system's battery charge level.

### Extensions to other interfaces

- [Navigator.getBattery()](Web-API-Navigator-getBattery--0cf3ec5c3c.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a [BatteryManager](Web-API-BatteryManager--238797d3d7.md) object.

## Example

In this example, we watch for changes both to the charging status (whether or not we're plugged in and charging) and for changes to the battery level and timing. This is done by listening for the [chargingchange](https://developer.mozilla.org/en-US/docs/Web/API/BatteryManager/chargingchange_event), [levelchange](https://developer.mozilla.org/en-US/docs/Web/API/BatteryManager/levelchange_event), [chargingtimechange](https://developer.mozilla.org/en-US/docs/Web/API/BatteryManager/chargingtimechange_event), [dischargingtimechange](https://developer.mozilla.org/en-US/docs/Web/API/BatteryManager/dischargingtimechange_event) events.

```js
navigator.getBattery().then((battery) => {
  function updateAllBatteryInfo() {
    updateChargeInfo();
    updateLevelInfo();
    updateChargingInfo();
    updateDischargingInfo();
  }
  updateAllBatteryInfo();

  battery.addEventListener("chargingchange", () => {
    updateChargeInfo();
  });
  function updateChargeInfo() {
    console.log(`Battery charging? ${battery.charging ? "Yes" : "No"}`);
  }

  battery.addEventListener("levelchange", () => {
    updateLevelInfo();
  });
  function updateLevelInfo() {
    console.log(`Battery level: ${battery.level * 100}%`);
  }

  battery.addEventListener("chargingtimechange", () => {
    updateChargingInfo();
  });
  function updateChargingInfo() {
    console.log(`Battery charging time: ${battery.chargingTime} seconds`);
  }

  battery.addEventListener("dischargingtimechange", () => {
    updateDischargingInfo();
  });
  function updateDischargingInfo() {
    console.log(`Battery discharging time: ${battery.dischargingTime} seconds`);
  }
});
```

See also [the example in the specification](https://w3c.github.io/battery/#examples).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Battery_Status_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Battery_Status_API)

## See also

- [Hacks blog post - Using the Battery API](https://hacks.mozilla.org/2012/02/using-the-battery-api-part-of-webapi/)
