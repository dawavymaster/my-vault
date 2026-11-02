---
title: MDN — WorkerNavigator
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ae1bf4eceba58aa0dda8bb8f07a7ee14fc60b99db25202e2baa9a676ae31a1d6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 512
---

# MDN — WorkerNavigator

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MediaCapabilities](Web-API-MediaCapabilities--3844645eb5.md) · [Navigator](Web-API-Navigator--b2cd0cceb8.md) · [NavigatorUAData](Web-API-NavigatorUAData--38e4a775f9.md) · [NetworkInformation](Web-API-NetworkInformation--a8f1df2dfa.md) · [Permissions API](Web-API-Permissions_API--f6a5cf408a.md) · [Serial](Web-API-Serial--c3d77c545f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/workernavigator/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/workernavigator/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.WorkerNavigator`

## Reference text

*[worker availability: see upstream page]*

The **`WorkerNavigator`** interface represents a subset of the [Navigator](Web-API-Navigator--b2cd0cceb8.md) interface allowed to be accessed from a [Worker](Web-API-Worker--631c914a06.md). Such an object is initialized for each worker and is available via the [self.navigator](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/navigator) property.

## Instance properties

_The `WorkerNavigator` interface doesn't inherit any property._

- [WorkerNavigator.appCodeName](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/appCodeName) *[read-only]*
  - : Always returns `'Mozilla'`, in any browser. This property is kept only for compatibility purposes.
- [WorkerNavigator.appName](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/appName) *[read-only]*
  - : Returns the official name of the browser. Do not rely on this property to return the correct value.
- [WorkerNavigator.appVersion](Web-API-WorkerNavigator-appVersion--e644da9d7c.md) *[read-only]*
  - : Returns the version of the browser as a string. Do not rely on this property to return the correct value.
- [WorkerNavigator.connection](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/connection) *[read-only]*
  - : Provides a [NetworkInformation](Web-API-NetworkInformation--a8f1df2dfa.md) object containing information about the network connection of a device.
- [WorkerNavigator.deviceMemory](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/deviceMemory) *[read-only]* *[secure context required]*
  - : Returns the amount of device memory in gigabytes. This value is an approximation given by rounding to the nearest power of 2 and dividing that number by 1024.
- [WorkerNavigator.globalPrivacyControl](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/globalPrivacyControl) *[read-only]*
  - : Returns a boolean indicating a user's consent to their information being shared or sold.
- [WorkerNavigator.gpu](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/gpu) *[read-only]* *[secure context required]*
  - : Returns the [GPU](https://developer.mozilla.org/en-US/docs/Web/API/GPU) object for the current worker context. The entry point for the [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md).
- [WorkerNavigator.hardwareConcurrency](Web-API-WorkerNavigator-hardwareConcurrency--54494ce150.md) *[read-only]*
  - : Returns the number of logical processor cores available.
- [WorkerNavigator.hid](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/hid) *[read-only]* *[experimental]* *[secure context required]*
  - : Returns an [HID](https://developer.mozilla.org/en-US/docs/Web/API/HID) object providing methods for connecting to HID devices already granted permission by the user and listing attached HID devices, and event handlers for responding to HID devices connecting and disconnecting.
- [WorkerNavigator.language](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/language) *[read-only]*
  - : Returns a string representing the preferred language of the user, usually the language of the browser UI. The `null` value is returned when this is unknown.
- [WorkerNavigator.languages](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/languages) *[read-only]*
  - : Returns an array of strings representing the languages known to the user, by order of preference.
- [WorkerNavigator.locks](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/locks) *[read-only]* *[secure context required]*
  - : Returns a [LockManager](https://developer.mozilla.org/en-US/docs/Web/API/LockManager) object which provides methods for requesting a new [Lock](https://developer.mozilla.org/en-US/docs/Web/API/Lock) object and querying for an existing [Lock](https://developer.mozilla.org/en-US/docs/Web/API/Lock) object.
- [WorkerNavigator.mediaCapabilities](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/mediaCapabilities) *[read-only]*
  - : Returns a [MediaCapabilities](Web-API-MediaCapabilities--3844645eb5.md) object that can expose information about the decoding and encoding capabilities for a given format and output capabilities.
- [WorkerNavigator.onLine](Web-API-WorkerNavigator-onLine--ded0185aa5.md) *[read-only]*
  - : Returns a boolean value indicating whether the browser is online.
- [WorkerNavigator.permissions](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/permissions) *[read-only]*
  - : Returns a [Permissions](https://developer.mozilla.org/en-US/docs/Web/API/Permissions) object that can be used to query and update permission status of APIs covered by the [Permissions API](Web-API-Permissions_API--f6a5cf408a.md).
- [WorkerNavigator.platform](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/platform) *[read-only]*
  - : Returns a string representing the platform of the browser. Do not rely on this property to return the correct value.
- [WorkerNavigator.product](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/product) *[read-only]*
  - : Always returns `'Gecko'`, on any browser. This property is kept only for compatibility purposes.
- [WorkerNavigator.serial](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/serial) *[read-only]* *[secure context required]*
  - : Returns a [Serial](Web-API-Serial--c3d77c545f.md) object, which represents the entry point into the [Web Serial API](Web-API-Web_Serial_API--ac6cb980c8.md), to enable the control of serial ports.
- [WorkerNavigator.serviceWorker](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/serviceWorker) *[read-only]* *[secure context required]*
  - : Returns a [ServiceWorkerContainer](Web-API-ServiceWorkerContainer--1569890662.md) object, which provides access to registration, removal, upgrade, and communication with the [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) objects for the [associated document](https://html.spec.whatwg.org/multipage/browsers.html#concept-document-window).
- [WorkerNavigator.storage](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/storage) *[read-only]* *[secure context required]*
  - : Returns a [StorageManager](https://developer.mozilla.org/en-US/docs/Web/API/StorageManager) interface for managing persistence permissions and estimating available storage.
- [WorkerNavigator.usb](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/usb) *[read-only]* *[secure context required]*
  - : Returns a [USB](https://developer.mozilla.org/en-US/docs/Web/API/USB) object for the current document, providing access to [WebUSB API](Web-API-WebUSB_API--430c33e656.md) functionality.
- [WorkerNavigator.userAgent](Web-API-WorkerNavigator-userAgent--3c66464265.md) *[read-only]*
  - : Returns the user agent string for the current browser.
- [WorkerNavigator.userAgentData](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/userAgentData) *[read-only]* *[experimental]* *[secure context required]*
  - : Returns a [NavigatorUAData](Web-API-NavigatorUAData--38e4a775f9.md) object, which gives access to information about the browser and operating system of the user.

## Instance methods

_The `WorkerNavigator` interface doesn't inherit any method._

- [WorkerNavigator.clearAppBadge()](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/clearAppBadge) *[secure context required]*
  - : Clears a badge on the current app's icon and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md).
- [WorkerNavigator.setAppBadge()](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/setAppBadge) *[secure context required]*
  - : Sets a badge on the icon associated with this app and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator)

## See also

- Other Worker-related interfaces: [Worker](Web-API-Worker--631c914a06.md), [WorkerLocation](Web-API-WorkerLocation--32008f1c6d.md), and [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md)
- [Using web workers](Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md)
