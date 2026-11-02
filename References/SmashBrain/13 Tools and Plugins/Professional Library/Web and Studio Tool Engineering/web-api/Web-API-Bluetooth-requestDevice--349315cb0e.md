---
title: 'MDN — Bluetooth: requestDevice() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Bluetooth/requestDevice
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d86ee9b8910d540732a79fec8b890682135ebcbfd179f5a2627a46e860f16748
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 833
upstream_status:
- experimental
---

# MDN — Bluetooth: requestDevice() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Web Bluetooth API](Web-API-Web_Bluetooth_API--c3f3d69690.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Bluetooth/requestDevice) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/bluetooth/requestdevice/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/bluetooth/requestdevice/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Bluetooth.requestDevice`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Bluetooth/requestDevice)*[secure context required]*

The **`Bluetooth.requestDevice()`** method of the [Bluetooth](https://developer.mozilla.org/en-US/docs/Web/API/Bluetooth) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a [BluetoothDevice](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothDevice) object matching the specified options.
If there is no chooser UI, this method returns the first device matching the criteria.

## Syntax

```js-nolint
requestDevice()
requestDevice(options)
```

### Parameters

- `options` *[optional]*
  - : An object that sets options for selecting an appropriate device.
    The available options are:
    - `filters` *[optional]*
      - : An array of filter objects indicating the properties of devices that will be matched.
        To match a filter object, a device must match all the values of the filter: all its specified `services`, `name`, `namePrefix`, and so on.

        Each filter consists of an array of objects with the following properties:
        - `services` *[optional]*
          - : An array of values indicating the Bluetooth GATT (Generic Attribute Profile) services that a Bluetooth device must support.
            Each value can be a valid name from the [GATT assigned services list](https://github.com/WebBluetoothCG/registries/blob/master/gatt_assigned_services.txt), such as `'battery_service'` or `'blood_pressure'`.
            You can also pass a full service UUID such as `'0000180F-0000-1000-8000-00805f9b34fb'` or the short 16-bit (`0x180F`) or 32-bit alias.
            Note that these are the same values that can be passed to [BluetoothUUID.getService()](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothUUID/getService_static).

        - `name` *[optional]*
          - : A string containing the precise name of the device to match against.
        - `namePrefix` *[optional]*
          - : A string containing the name prefix to match against.
            All devices that have a name starting with this string will be matched.
        - `manufacturerData` *[optional]*
          - : An array of objects matching against manufacturer data in the Bluetooth Low Energy (BLE) advertising packets. <!-- BluetoothManufacturerDataFilterInit -->
            Each filter object has the following properties:
            - `companyIdentifier`
              - : A mandatory number identifying the manufacturer of the device.
                Company identifiers are listed in the Bluetooth specification [Assigned numbers](https://www.bluetooth.com/specifications/assigned-numbers/), Section 7.
                For example, to match against devices manufactured by "Digianswer A/S", with assigned hex number `0x000C`, you would specify `12`.
            - `dataPrefix` *[optional]*
              - : The data prefix.
                A buffer containing values to match against the values at the start of the advertising manufacturer data.
            - `mask` *[optional]*
              - : This allows you to match against bytes within the manufacturer data, by masking some bytes of the service data `dataPrefix`.

        - `serviceData` *[optional]* <!-- BluetoothServiceDataFilterInit -->
          - : An array of objects matching against service data in the Bluetooth Low Energy (BLE) advertising packets.<!-- BluetoothServiceDataFilterInit -->
            Each filter object has the following properties:
            - `service`
              - : The GATT service name, the service UUID, or the UUID 16-bit or 32-bit form.
                This takes the same values as the elements of the [`services`](#services) array.
            - `dataPrefix` *[optional]*
              - : The data prefix.
                A buffer containing values to match against the values at the start of the advertising service data.
            - `mask` *[optional]*
              - : This allows you to match against bytes within the service data, by masking some bytes of the service data `dataPrefix`.

    - `exclusionFilters` *[optional]*
      - : An array of filter objects indicating the characteristics of devices that will be excluded from matching.
        The properties of the array elements are the same as for [`filters`](#filters).
    - `optionalServices` *[optional]*
      - : An array of optional service identifiers.

        The identifiers take the same values as the elements of the [`services`](#services) array (a GATT service name, service UUID, or UUID short 16-bit or 32-bit form).

    - `optionalManufacturerData` *[optional]*
      - : An optional array of integer manufacturer codes.
        This takes the same values as [`companyIdentifier`](#companyidentifier).

        The data is not used for filtering the devices, but advertisements that match the specified set are still delivered in `advertisementreceived` events.
        This is useful because it allows code to specify an interest in data received from Bluetooth devices without constraining the filter controlling which devices are presented to the user in the permission prompt.

    - `acceptAllDevices` *[optional]*
      - : A boolean value indicating that the requesting script can accept all Bluetooth devices.
        The default is `false`.

        This option is appropriate when devices have not advertised enough information for filtering to be useful.
        When `acceptAllDevices` is set to `true` you should omit all [`filters`](#filters) and [`exclusionFilters`](#exclusionfilters), and you must set [`optionalServices`](#optionalservices) to be able to _use_ the returned device.

After the user selects a device to pair in the current origin, it is only allowed to access services whose UUID was listed in the services list in any element of [`filters.services`](#services) or in [`optionalServices`](#optionalservices).
It is therefore important to list the required services.
In particular, when filtering with just [`name`](#name) you must remember to also specify the desired services in [`optionalServices`](#optionalservices).

> [!NOTE]
> Even though the `options` argument is technically optional, in order to return any results you must either set a value for `filters` or set `acceptAllDevices` to `true`.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) to a [BluetoothDevice](https://developer.mozilla.org/en-US/docs/Web/API/BluetoothDevice) object.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the provided `options` do not make sense.
    For example, if `options.filters` is present and `options.acceptAllDevices` is `true`, `options.filters` is not present and `options.acceptAllDevices` is `false`, or `options.filters` is `[]`.
- `NotFoundError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if there is no Bluetooth device that matches the specified options.
- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if this operation is not permitted in this context due to [security concerns](Web-API-Web_Bluetooth_API--c3f3d69690.md), such as being called from an insecure origin.

## Examples

```js
// Discovery options match any devices advertising:
// - The standard heart rate service.
// - Both 16-bit service IDs 0x1802 and 0x1803.
// - A proprietary 128-bit UUID service c48e6067-5295-48d3-8d5c-0395f61792b1.
// - Devices with name "ExampleName".
// - Devices with name starting with "Prefix".
//
// And enables access to the battery service if devices
// include it, even if devices do not advertise that service.
let options = {
  filters: [
    { services: ["heart_rate"] },
    { services: [0x1802, 0x1803] },
    { services: ["c48e6067-5295-48d3-8d5c-0395f61792b1"] },
    { name: "ExampleName" },
    { namePrefix: "Prefix" },
  ],
  optionalServices: ["battery_service"],
};

navigator.bluetooth
  .requestDevice(options)
  .then((device) => {
    console.log(`Name: ${device.name}`);
    // Do something with the device.
  })
  .catch((error) => console.error(`Something went wrong. ${error}`));
```

[Detailed examples](https://webbluetoothcg.github.io/web-bluetooth/#example-filter-by-services) are in the specification and also in [Communicating with Bluetooth devices over JavaScript](https://developer.chrome.com/docs/capabilities/bluetooth) on _developer.chrome.com_.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Bluetooth/requestDevice)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Bluetooth/requestDevice)

## See also

- [Communicating with Bluetooth devices over JavaScript](https://developer.chrome.com/docs/capabilities/bluetooth) on _developer.chrome.com_.
