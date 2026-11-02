---
title: MDN — BluetoothCharacteristicProperties
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/BluetoothCharacteristicProperties
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 284c757078ac3fc7b8c90627280ac09a94bb0f2327e69eda0a727fbb349c6b0a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 193
upstream_status:
- experimental
---

# MDN — BluetoothCharacteristicProperties

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [BluetoothRemoteGATTCharacteristic](Web-API-BluetoothRemoteGATTCharacteristic--54254a7af0.md) · [Web Bluetooth API](Web-API-Web_Bluetooth_API--c3f3d69690.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothCharacteristicProperties) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/bluetoothcharacteristicproperties/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/bluetoothcharacteristicproperties/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.BluetoothCharacteristicProperties`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothCharacteristicProperties)

The **`BluetoothCharacteristicProperties`** interface of the [Web Bluetooth API](Web-API-Web_Bluetooth_API--c3f3d69690.md) provides the operations that are valid on the given [BluetoothRemoteGATTCharacteristic](Web-API-BluetoothRemoteGATTCharacteristic--54254a7af0.md).

This interface is returned by calling [BluetoothRemoteGATTCharacteristic.properties](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothRemoteGATTCharacteristic/properties).

## Instance properties

- [authenticatedSignedWrites](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothCharacteristicProperties/authenticatedSignedWrites) *[read-only]* *[experimental]*
  - : Returns a `boolean` that is `true` if signed writing to the characteristic value is permitted.
- [broadcast](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothCharacteristicProperties/broadcast) *[read-only]* *[experimental]*
  - : Returns a `boolean` that is `true` if the broadcast of the characteristic value is permitted using the Server Characteristic Configuration Descriptor.
- [indicate](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothCharacteristicProperties/indicate) *[read-only]* *[experimental]*
  - : Returns a `boolean` that is `true` if indications of the characteristic value with acknowledgement is permitted.
- [notify](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothCharacteristicProperties/notify) *[read-only]* *[experimental]*
  - : Returns a `boolean` that is `true` if notifications of the characteristic value without acknowledgement is permitted.
- [read](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothCharacteristicProperties/read) *[read-only]* *[experimental]*
  - : Returns a `boolean` that is `true` if the reading of the characteristic value is permitted.
- [reliableWrite](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothCharacteristicProperties/reliableWrite) *[read-only]* *[experimental]*
  - : Returns a `boolean` that is `true` if reliable writes to the characteristic is permitted.
- [writableAuxiliaries](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothCharacteristicProperties/writableAuxiliaries) *[read-only]* *[experimental]*
  - : Returns a `boolean` that is `true` if reliable writes to the characteristic descriptor is permitted.
- [write](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothCharacteristicProperties/write) *[read-only]* *[experimental]*
  - : Returns a `boolean` that is `true` if the writing to the characteristic with response is permitted.
- [writeWithoutResponse](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothCharacteristicProperties/writeWithoutResponse) *[read-only]* *[experimental]*
  - : Returns a `boolean` that is `true` if the writing to the characteristic without response is permitted.

## Examples

The following example shows how tell if a GATT characteristic supports value change notifications.

```js
let device = await navigator.bluetooth.requestDevice({
  filters: [{ services: ["heart_rate"] }],
});
let gatt = await device.gatt.connect();
let service = await gatt.getPrimaryService("heart_rate");
let characteristic = await service.getCharacteristic("heart_rate_measurement");
if (characteristic.properties.notify) {
  characteristic.addEventListener(
    "characteristicvaluechanged",
    async (event) => {
      console.log(`Received heart rate measurement: ${event.target.value}`);
    },
  );
  await characteristic.startNotifications();
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothCharacteristicProperties)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothCharacteristicProperties)
