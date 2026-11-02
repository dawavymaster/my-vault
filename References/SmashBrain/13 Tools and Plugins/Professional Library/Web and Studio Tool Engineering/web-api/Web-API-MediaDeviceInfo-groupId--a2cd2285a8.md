---
title: 'MDN — MediaDeviceInfo: groupId property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaDeviceInfo/groupId
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9e0b388fdfecde0b930a7a87a0d70e2ad9eabf44165f703a24eee0bb32671cef
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 296
---

# MDN — MediaDeviceInfo: groupId property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MediaDeviceInfo](Web-API-MediaDeviceInfo--8f9a9b0392.md) · [MediaDevices: enumerateDevices() method](Web-API-MediaDevices-enumerateDevices--3151361caa.md) · [Array.prototype.forEach()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-forEach--3ca3c56218.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaDeviceInfo/groupId) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediadeviceinfo/groupid/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediadeviceinfo/groupid/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.MediaDeviceInfo.groupId`

## Reference text

*[secure context required]*

The **`groupId`** read-only property of
the [MediaDeviceInfo](Web-API-MediaDeviceInfo--8f9a9b0392.md) interface returns a string that
is a group identifier.

Two devices have the same group identifier if they
belong to the same physical device; for example, a monitor with both a built-in camera
and microphone.

## Value

A string which uniquely identifies the group of related devices to
which this device belongs.

## Examples

In this example, we assemble a list of the devices which are part of the same group as
a given device. This might be used to produce a user interface that gathers associated
devices together for presentation purposes, or to make it easy for the user to choose to
use the built-in camera and microphone on the same display at the same time.

```js
const getDeviceGroup = (mainDevInfo) => {
  let devList = [];

  navigator.mediaDevices.enumerateDevices().then((devices) => {
    devices.forEach((device) => {
      if (device.groupId === mainDevInfo.groupId) {
        devList.push(device);
      }
    });
  });

  return devList;
};
```

The `getDeviceGroup()` function takes as input the
`MediaDeviceInfo` object describing the device for which a group list is to
be built. The function starts by initializing the result array, `devList`, to
be an empty array.

Then [navigator.mediaDevices.enumerateDevices()](Web-API-MediaDevices-enumerateDevices--3151361caa.md) is called to get the list of all media
devices. Once the promise resolves, we walk the list using [forEach()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-forEach--3ca3c56218.md).
For each device, if its `groupId` matches the main device's `groupId`, we push the
[MediaDeviceInfo](Web-API-MediaDeviceInfo--8f9a9b0392.md) object onto the list.

Finally, the list, which now contains a `MediaDeviceInfo` object for each
device in the same group, is returned to the caller.

This could be altered easily to either leave out the passed-in device from the returned
list, or to place it at the top of the list, by comparing the two objects'
[deviceId](https://developer.mozilla.org/en-US/docs/Web/API/MediaDeviceInfo/deviceId) values, only pushing the device onto
the result list if it doesn't match.

This version of the example puts the passed-in device at the top of the result list,
then adds any other members of the group that are found:

```js
const getDeviceGroup = (mainDevInfo) => {
  let devList = [mainDevInfo];

  navigator.mediaDevices.enumerateDevices().then((devices) => {
    devices.forEach((device) => {
      if (
        device.groupId === mainDevInfo.groupId &&
        device.deviceId !== mainDevInfo.deviceId
      ) {
        devList.push(device);
      }
    });
  });

  return devList;
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaDeviceInfo/groupId)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaDeviceInfo/groupId)
