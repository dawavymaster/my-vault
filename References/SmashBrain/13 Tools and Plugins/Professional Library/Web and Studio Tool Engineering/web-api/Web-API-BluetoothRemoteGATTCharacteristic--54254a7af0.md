---
title: MDN — BluetoothRemoteGATTCharacteristic
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/BluetoothRemoteGATTCharacteristic
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cccb6bd654fd1c0b74f06788c79ae9fc6792f0876fbb6c03203305a7c5517317
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 250
upstream_status:
- experimental
---

# MDN — BluetoothRemoteGATTCharacteristic

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Web Bluetooth API](Web-API-Web_Bluetooth_API--c3f3d69690.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) · [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothRemoteGATTCharacteristic) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/bluetoothremotegattcharacteristic/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/bluetoothremotegattcharacteristic/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.BluetoothRemoteGATTCharacteristic`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothRemoteGATTCharacteristic)*[secure context required]*

The `BluetoothRemoteGattCharacteristic` interface of the [Web Bluetooth API](Web-API-Web_Bluetooth_API--c3f3d69690.md) represents a GATT Characteristic, which is a basic data element that provides further information about a peripheral's service.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothRemoteGATTCharacteristic)

## Instance properties

- [BluetoothRemoteGATTCharacteristic.service](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothRemoteGATTCharacteristic/service) *[read-only]* *[experimental]*
  - : Returns the [BluetoothRemoteGATTService](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothRemoteGATTService) this characteristic belongs to.
- [BluetoothRemoteGATTCharacteristic.uuid](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothRemoteGATTCharacteristic/uuid) *[read-only]* *[experimental]*
  - : Returns a string containing the UUID of the characteristic, for example `'00002a37-0000-1000-8000-00805f9b34fb'` for the Heart Rate Measurement characteristic.
- [BluetoothRemoteGATTCharacteristic.properties](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothRemoteGATTCharacteristic/properties) *[read-only]* *[experimental]*
  - : Returns the properties of this characteristic.
- [BluetoothRemoteGATTCharacteristic.value](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothRemoteGATTCharacteristic/value) *[read-only]* *[experimental]*
  - : The currently cached characteristic value. This value gets updated when the value of the characteristic is read or updated via a notification or indication.

## Instance methods

- [BluetoothRemoteGATTCharacteristic.getDescriptor()](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothRemoteGATTCharacteristic/getDescriptor) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to the first [BluetoothRemoteGATTDescriptor](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothRemoteGATTDescriptor) for a given descriptor UUID.
- [BluetoothRemoteGATTCharacteristic.getDescriptors()](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothRemoteGATTCharacteristic/getDescriptors) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of all [BluetoothRemoteGATTDescriptor](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothRemoteGATTDescriptor) objects for a given descriptor UUID.
- [BluetoothRemoteGATTCharacteristic.readValue()](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothRemoteGATTCharacteristic/readValue) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) holding a duplicate of the `value` property if it is available and supported. Otherwise it throws an error.
- [BluetoothRemoteGATTCharacteristic.writeValue()](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothRemoteGATTCharacteristic/writeValue) *[deprecated]*
  - : Sets the `value` property to the bytes contained in a given [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), [writes the characteristic value with optional response](https://webbluetoothcg.github.io/web-bluetooth/#writecharacteristicvalue), and returns the resulting [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md).
- [BluetoothRemoteGATTCharacteristic.writeValueWithResponse()](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothRemoteGATTCharacteristic/writeValueWithResponse) *[experimental]*
  - : Sets the `value` property to the bytes contained in a given [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), [writes the characteristic value with required response](https://webbluetoothcg.github.io/web-bluetooth/#writecharacteristicvalue), and returns the resulting [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md).
- [BluetoothRemoteGATTCharacteristic.writeValueWithoutResponse()](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothRemoteGATTCharacteristic/writeValueWithoutResponse) *[experimental]*
  - : Sets the `value` property to the bytes contained in a given [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), [writes the characteristic value without response](https://webbluetoothcg.github.io/web-bluetooth/#writecharacteristicvalue), and returns the resulting [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md).
- [BluetoothRemoteGATTCharacteristic.startNotifications()](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothRemoteGATTCharacteristic/startNotifications) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when `navigator.bluetooth` is added to the active notification context.
- [BluetoothRemoteGATTCharacteristic.stopNotifications()](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothRemoteGATTCharacteristic/stopNotifications) *[experimental]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when `navigator.bluetooth` is removed from the active notification context.

## Events

- [characteristicvaluechanged](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothRemoteGATTCharacteristic/characteristicvaluechanged_event) *[experimental]*
  - : Fired on a `BluetoothRemoteGATTCharacteristic` when its value changes.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothRemoteGATTCharacteristic)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothRemoteGATTCharacteristic)
