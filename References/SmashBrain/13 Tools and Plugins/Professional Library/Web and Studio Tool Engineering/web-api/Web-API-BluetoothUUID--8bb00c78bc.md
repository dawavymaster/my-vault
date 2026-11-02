---
title: MDN — BluetoothUUID
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/BluetoothUUID
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b2523fab0e6b6bc93efe7d12ba6d837dac73acec4fb3b574174d258fff77b37b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 221
---

# MDN — BluetoothUUID

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Web Bluetooth API](Web-API-Web_Bluetooth_API--c3f3d69690.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothUUID) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/bluetoothuuid/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/bluetoothuuid/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.BluetoothUUID`

## Reference text

The **`BluetoothUUID`** interface of the [Web Bluetooth API](Web-API-Web_Bluetooth_API--c3f3d69690.md) provides a way to look up Universally Unique Identifier (UUID) values by name in the
[registry](https://www.bluetooth.com/specifications/assigned-numbers/) maintained by the Bluetooth SIG.

## Description

A UUID string is a 128-bit UUID, for example `00001818-0000-1000-8000-00805f9b34fb`.
The Bluetooth registry contains lists of descriptors, services, and characteristics identified by these UUIDs in addition to a 16- or 32- bit alias, and a name.

The `BluetoothUUID` interface provides methods to retrieve these 128-bit UUIDs.

## Static methods

- [`BluetoothUUID.canonicalUUID()`](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothUUID/canonicalUUID_static) *[experimental]*
  - : Returns the 128-bit UUID when passed the 16- or 32-bit UUID alias.
- [`BluetoothUUID.getCharacteristic()`](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothUUID/getCharacteristic_static) *[experimental]*
  - : Returns the 128-bit UUID representing a registered characteristic when passed a name or the 16- or 32-bit UUID alias.
- [`BluetoothUUID.getDescriptor()`](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothUUID/getDescriptor_static) *[experimental]*
  - : Returns a UUID representing a registered descriptor when passed a name or the 16- or 32-bit UUID alias.
- [`BluetoothUUID.getService()`](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothUUID/getService_static) *[experimental]*
  - : Returns a UUID representing a registered service when passed a name or the 16- or 32-bit UUID alias.

## Examples

In the following example the UUID representing the service named `device_information` is returned and printed to the console.

```js
let result = BluetoothUUID.getService("device_information");
console.log(result); // "0000180a-0000-1000-8000-00805f9b34fb"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothUUID)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothUUID)
