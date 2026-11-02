---
title: MDN — Navigator
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Navigator
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a27984d2c821539d19fa1154d7c13b405135e8f22afec63762c033265d0b2c8a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1395
---

# MDN — Navigator

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP](../glossary/Glossary-HTTP--6db631c8fe.md) · [AudioSession](Web-API-AudioSession--bffe9916dc.md) · [BatteryManager](Web-API-BatteryManager--238797d3d7.md) · [Clipboard](Web-API-Clipboard--b0456f7876.md) · [ContactsManager](Web-API-ContactsManager--6d0b53922c.md) · [CredentialsContainer](Web-API-CredentialsContainer--46972f8ef5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Navigator) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Navigator`

## Reference text

The **`Navigator`** interface represents the state and the identity of the user agent. It allows scripts to query it and to register themselves to carry on some activities.

A `Navigator` object can be retrieved using the read-only [window.navigator](https://developer.mozilla.org/en-US/docs/Web/API/window/navigator) property.

## Instance properties

_Doesn't inherit any properties._

### Standard properties

- [Navigator.audioSession](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/audioSession) *[read-only]* *[experimental]*
  - : Returns an [AudioSession](Web-API-AudioSession--bffe9916dc.md) object that can be used to control how audio from the web application interacts with other audio playing on the device.
- [Navigator.bluetooth](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/bluetooth) *[read-only]* *[experimental]* *[secure context required]*
  - : Returns a [Bluetooth](https://developer.mozilla.org/en-US/docs/Web/API/Bluetooth) object for the current document, providing access to [Web Bluetooth API](Web-API-Web_Bluetooth_API--c3f3d69690.md) functionality.
- [Navigator.clipboard](Web-API-Navigator-clipboard--c9a3b89b65.md) *[read-only]* *[secure context required]*
  - : Returns a [Clipboard](Web-API-Clipboard--b0456f7876.md) object that provides read and write access to the system clipboard.
- [Navigator.connection](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/connection) *[read-only]*
  - : Returns a [NetworkInformation](Web-API-NetworkInformation--a8f1df2dfa.md) object containing information about the network connection of a device.
- [Navigator.contacts](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/contacts) *[read-only]* *[experimental]* *[secure context required]*
  - : Returns a [ContactsManager](Web-API-ContactsManager--6d0b53922c.md) interface which allows users to select entries from their contact list and share limited details of the selected entries with a website or application.
- [Navigator.cookieEnabled](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/cookieEnabled) *[read-only]*
  - : Returns false if setting a cookie will be ignored and true otherwise.
- [Navigator.credentials](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/credentials) *[read-only]* *[secure context required]*
  - : Returns the [CredentialsContainer](Web-API-CredentialsContainer--46972f8ef5.md) interface which exposes methods to request credentials and notify the user agent when interesting events occur such as successful sign in or sign out.
- [Navigator.deviceMemory](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/deviceMemory) *[read-only]* *[secure context required]*
  - : Returns the amount of device memory in gigabytes. This value is an approximation given by rounding to the nearest power of 2 and dividing that number by 1024.
- [Navigator.devicePosture](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/devicePosture) *[read-only]* *[experimental]*
  - : Returns the browser's [DevicePosture](https://developer.mozilla.org/en-US/docs/Web/API/DevicePosture) object, which allows developers to query the device's current posture (that is, whether the viewport is in a flat or folded state) and run code in response to posture changes.
- [Navigator.geolocation](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/geolocation) *[read-only]*
  - : Returns a [Geolocation](Web-API-Geolocation--5ba49ca31a.md) object allowing accessing the location of the device.
- [Navigator.gpu](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/gpu) *[read-only]* *[secure context required]*
  - : Returns the [GPU](https://developer.mozilla.org/en-US/docs/Web/API/GPU) object for the current browsing context. The entry point for the [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md).
- [Navigator.hardwareConcurrency](Web-API-Navigator-hardwareConcurrency--65b5fa6fa1.md) *[read-only]*
  - : Returns the number of logical processor cores available.
- [Navigator.hid](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/hid) *[read-only]* *[experimental]* *[secure context required]*
  - : Returns an [HID](https://developer.mozilla.org/en-US/docs/Web/API/HID) object providing methods for connecting to HID devices, listing attached HID devices, and event handlers for connected HID devices.
- [Navigator.ink](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/ink) *[read-only]* *[experimental]*
  - : Returns an [Ink](https://developer.mozilla.org/en-US/docs/Web/API/Ink) object for the current document, providing access to [Ink API](Web-API-Ink_API--60a441bb59.md) functionality.
- [Navigator.keyboard](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/keyboard) *[read-only]* *[experimental]* *[secure context required]*
  - : Returns a [Keyboard](Web-API-Keyboard--a6f2d156f9.md) object which provides access to functions that retrieve keyboard layout maps and toggle capturing of key presses from the physical keyboard.
- [Navigator.language](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/language) *[read-only]*
  - : Returns a string representing the preferred language of the user, usually the language of the browser UI. The `null` value is returned when this is unknown.
- [Navigator.languages](Web-API-Navigator-languages--50326bfb6a.md) *[read-only]*
  - : Returns an array of strings representing the languages known to the user, by order of preference.
- [Navigator.locks](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/locks) *[read-only]* *[secure context required]*
  - : Returns a [LockManager](https://developer.mozilla.org/en-US/docs/Web/API/LockManager) object that provides methods for requesting a new [Lock](https://developer.mozilla.org/en-US/docs/Web/API/Lock) object and querying for an existing [Lock](https://developer.mozilla.org/en-US/docs/Web/API/Lock) object.
- [Navigator.login](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/login) *[read-only]* *[secure context required]*
  - : Provides access to the browser's [NavigatorLogin](https://developer.mozilla.org/en-US/docs/Web/API/NavigatorLogin) object, which a federated identity provider (IdP) can use to set a user's login status when they sign into or out of the IdP. See [Federated Credential Management (FedCM) API](Web-API-FedCM_API--a6e99dbfcf.md) for more details.
- [Navigator.maxTouchPoints](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/maxTouchPoints) *[read-only]*
  - : Returns the maximum number of simultaneous touch contact points are supported by the current device.
- [Navigator.mediaCapabilities](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/mediaCapabilities) *[read-only]*
  - : Returns a [MediaCapabilities](Web-API-MediaCapabilities--3844645eb5.md) object that can expose information about the decoding and encoding capabilities for a given format and output capabilities.
- [Navigator.mediaDevices](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/mediaDevices) *[read-only]* *[secure context required]*
  - : Returns a reference to a [MediaDevices](Web-API-MediaDevices--b5cbc18a23.md) object which can then be used to get information about available media devices ([MediaDevices.enumerateDevices()](Web-API-MediaDevices-enumerateDevices--3151361caa.md)), find out what constrainable properties are supported for media on the user's computer and user agent ([MediaDevices.getSupportedConstraints()](Web-API-MediaDevices-getSupportedConstraints--d75f4cd18a.md)), and to request access to media using [MediaDevices.getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md).
- [Navigator.mediaSession](Web-API-Navigator-mediaSession--e684534e1c.md) *[read-only]*
  - : Returns [MediaSession](Web-API-MediaSession--5062a79fa9.md) object which can be used to provide metadata that can be used by the browser to present information about the currently-playing media to the user, such as in a global media controls UI.
- [Navigator.onLine](Web-API-Navigator-onLine--f81220a58e.md) *[read-only]*
  - : Returns a boolean value indicating whether the browser is working online.
- [Navigator.pdfViewerEnabled](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/pdfViewerEnabled) *[read-only]*
  - : Returns `true` if the browser can display PDF files inline when navigating to them, and `false` otherwise.
- [Navigator.permissions](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/permissions) *[read-only]*
  - : Returns a [Permissions](https://developer.mozilla.org/en-US/docs/Web/API/Permissions) object that can be used to query and update permission status of APIs covered by the [Permissions API](Web-API-Permissions_API--f6a5cf408a.md).
- [Navigator.preferences](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/preferences) *[read-only]* *[experimental]* *[secure context required]*
  - : Returns the document's current [PreferenceManager](Web-API-PreferenceManager--dfec4a4c51.md) object, which provides access to [user preference](https://developer.mozilla.org/en-US/docs/Web/API/User_Preferences_API) information.
- [Navigator.presentation](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/presentation) *[read-only]* *[secure context required]*
  - : Returns a reference to the [Presentation](https://developer.mozilla.org/en-US/docs/Web/API/Presentation) API.
- [Navigator.scheduling](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/scheduling) *[read-only]* *[experimental]*
  - : Returns a [Scheduling](https://developer.mozilla.org/en-US/docs/Web/API/Scheduling) object for the current document.
- [Navigator.serial](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/serial) *[read-only]* *[secure context required]*
  - : Returns a [Serial](Web-API-Serial--c3d77c545f.md) object, which represents the entry point into the [Web Serial API](Web-API-Web_Serial_API--ac6cb980c8.md) to enable the control of serial ports.
- [Navigator.serviceWorker](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/serviceWorker) *[read-only]* *[secure context required]*
  - : Returns a [ServiceWorkerContainer](Web-API-ServiceWorkerContainer--1569890662.md) object, which provides access to registration, removal, upgrade, and communication with the [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) objects for the [associated document](https://html.spec.whatwg.org/multipage/browsers.html#concept-document-window).
- [Navigator.storage](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/storage) *[read-only]* *[secure context required]*
  - : Returns the singleton [StorageManager](https://developer.mozilla.org/en-US/docs/Web/API/StorageManager) object used for managing persistence permissions and estimating available storage on a site-by-site/app-by-app basis.
- [Navigator.usb](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/usb) *[read-only]* *[secure context required]*
  - : Returns a [USB](https://developer.mozilla.org/en-US/docs/Web/API/USB) object for the current document, providing access to [WebUSB API](Web-API-WebUSB_API--430c33e656.md) functionality.
- [Navigator.userActivation](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/userActivation) *[read-only]*
  - : Returns a [UserActivation](Web-API-UserActivation--e482c029df.md) object containing information about the current window's user activation state.
- [Navigator.userAgent](Web-API-Navigator-userAgent--c418a9130d.md) *[read-only]*
  - : Returns the user agent string for the current browser.
- [Navigator.userAgentData](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/userAgentData) *[read-only]* *[experimental]* *[secure context required]*
  - : Returns a [NavigatorUAData](Web-API-NavigatorUAData--38e4a775f9.md) object, which gives access to information about the browser and operating system of the user.
- [Navigator.virtualKeyboard](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/virtualKeyboard) *[read-only]* *[experimental]* *[secure context required]*
  - : Returns a reference to the [VirtualKeyboard](Web-API-VirtualKeyboard--50a87a5fe6.md) API, to take control of the on-screen virtual keyboard.
- [Navigator.wakeLock](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/wakeLock) *[read-only]* *[secure context required]*
  - : Returns a [WakeLock](Web-API-WakeLock--ace395ea2b.md) interface you can use to request screen wake locks and prevent screen from dimming, turning off, or showing a screen saver.
- [Navigator.webdriver](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/webdriver) *[read-only]*
  - : Indicates whether the user agent is controlled by automation.
- [Navigator.windowControlsOverlay](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/windowControlsOverlay) *[read-only]* *[secure context required]*
  - : Returns the [WindowControlsOverlay](https://developer.mozilla.org/en-US/docs/Web/API/WindowControlsOverlay) interface which exposes information about the geometry of the title bar in desktop Progressive Web Apps, and an event to know whenever it changes.
- [Navigator.xr](Web-API-Navigator-xr--6f28c46d14.md) *[read-only]* *[experimental]* *[secure context required]*
  - : Returns [XRSystem](Web-API-XRSystem--a9c08ad487.md) object, which represents the entry point into the [WebXR API](Web-API-WebXR_Device_API--c6e2cceb99.md).

### Non-standard properties

- [Navigator.buildID](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/buildID) *[read-only]* [Upstream template: Non-standard_Inline]
  - : Returns the build identifier of the browser. In modern browsers this property now returns a fixed timestamp as a privacy measure, e.g., `20181001000000` in Firefox 64 onwards.
- [Navigator.globalPrivacyControl](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/globalPrivacyControl) *[read-only]* *[experimental]*
  - : Returns a boolean indicating a user's consent to their information being shared or sold.
- [Navigator.standalone](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/standalone) *[read-only]* [Upstream template: Non-standard_Inline]
  - : Returns a boolean indicating whether the browser is running in standalone mode. Available on Apple's iOS Safari only.

### Deprecated properties

- [Navigator.activeVRDisplays](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/activeVRDisplays) *[read-only]* *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Returns an array containing every [VRDisplay](https://developer.mozilla.org/en-US/docs/Web/API/VRDisplay) object that is currently presenting ([VRDisplay.isPresenting](https://developer.mozilla.org/en-US/docs/Web/API/VRDisplay/isPresenting) is `true`).
- [Navigator.appCodeName](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/appCodeName) *[read-only]*
  - : Always returns `'Mozilla'`, in any browser.
- [Navigator.appName](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/appName) *[read-only]*
  - : Always returns `'Netscape'`, in any browser.
- [Navigator.appVersion](Web-API-Navigator-appVersion--057d3275f8.md) *[read-only]*
  - : Returns the version of the browser as a string. Do not rely on this property to return the correct value.
- [Navigator.doNotTrack](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/doNotTrack) *[read-only]* *[deprecated]* [Upstream template: non-standard_inline]
  - : Reports the value of the user's do-not-track preference. When this value is "1", your website or application should not track the user.
- [Navigator.mimeTypes](Web-API-Navigator-mimeTypes--e539370d1f.md) *[read-only]*
  - : Returns a [MimeTypeArray](https://developer.mozilla.org/en-US/docs/Web/API/MimeTypeArray) listing the MIME types supported by the browser.
- [Navigator.oscpu](Web-API-Navigator-oscpu--cac7022511.md) *[read-only]*
  - : Returns a string that represents the current operating system.
- [Navigator.platform](Web-API-Navigator-platform--c924984338.md) *[read-only]*
  - : Returns a string representing the platform of the browser. Do not rely on this function to return a significant value.
- [Navigator.plugins](Web-API-Navigator-plugins--635c7e5d0b.md) *[read-only]*
  - : Returns a [PluginArray](https://developer.mozilla.org/en-US/docs/Web/API/PluginArray) listing the plugins installed in the browser.
- [Navigator.product](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/product) *[read-only]*
  - : Always returns `'Gecko'`, in any browser.
- [Navigator.productSub](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/productSub) *[read-only]*
  - : Returns either the string `'20030107'`, or `'"20100101'`.
- [Navigator.vendor](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/vendor) *[read-only]*
  - : Returns either the empty string, `'Apple Computer Inc.'`, or `'Google Inc.'`.
- [Navigator.vendorSub](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/vendorSub) *[read-only]*
  - : Always returns the empty string.

## Instance methods

_Doesn't inherit any method._

- [Navigator.canShare()](Web-API-Navigator-canShare--f8126f0504.md) *[secure context required]*
  - : Returns `true` if a call to `Navigator.share()` would succeed.
- [Navigator.clearAppBadge()](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/clearAppBadge) *[secure context required]*
  - : Clears a badge on the current app's icon and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md).
- [Navigator.deprecatedReplaceInURN()](Web-API-Navigator-deprecatedReplaceInURN--5ad753aefd.md) *[experimental]*
  - : Substitutes specified strings inside the mapped URL corresponding to a given opaque URN or `FencedFrameConfig`'s internal `url` property. This method has been made available as a temporary measure (hence "deprecated") to enable that substitution for fenced frame URLs, helping ad tech providers to migrate existing implementations across to [privacy sandbox](https://privacysandbox.google.com/) APIs.
- [Navigator.getAutoplayPolicy()](Web-API-Navigator-getAutoplayPolicy--68d4b5b3c6.md) *[experimental]*
  - : Returns a value indicating whether the specified media element, audio context, or media feature "type" is allowed to autoplay.
- [Navigator.getBattery()](Web-API-Navigator-getBattery--0cf3ec5c3c.md) *[secure context required]*
  - : Returns a promise that resolves with a [BatteryManager](Web-API-BatteryManager--238797d3d7.md) object that returns information about the battery charging status.
- [Navigator.getGamepads()](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/getGamepads)
  - : Returns an array of [Gamepad](Web-API-Gamepad--9397f467f5.md) objects, one for each gamepad connected to the device.
- [Navigator.getInstalledRelatedApps()](Web-API-Navigator-getInstalledRelatedApps--b5fbcc785f.md) *[experimental]* *[secure context required]*
  - : Returns a promise that resolves with an array of objects representing any related native or [Progressive Web Applications](../web-progressive_web_apps/Web-Progressive_web_apps--84dda2bff7.md) that the user has installed.
- [Navigator.registerProtocolHandler()](Web-API-Navigator-registerProtocolHandler--60b549d6ab.md) *[secure context required]*
  - : Allows websites to register themselves as a possible handler for a given protocol.
- [Navigator.requestMediaKeySystemAccess()](Web-API-Navigator-requestMediaKeySystemAccess--7017805158.md) *[secure context required]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) for a MediaKeySystemAccess object.
- [Navigator.requestMIDIAccess()](Web-API-Navigator-requestMIDIAccess--212f243d11.md) *[secure context required]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) representing a request for access to MIDI devices on the user's system.
- [Navigator.sendBeacon()](Web-API-Navigator-sendBeacon--f0f9338245.md)
  - : Used to asynchronously transfer a small amount of data using [HTTP](../glossary/Glossary-HTTP--6db631c8fe.md) from the User Agent to a web server.
- [Navigator.setAppBadge()](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/setAppBadge) *[secure context required]*
  - : Sets a badge on the icon associated with this app and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md).
- [Navigator.share()](Web-API-Navigator-share--613cd9b4ac.md) *[secure context required]*
  - : Invokes the native sharing mechanism of the current platform.
- [Navigator.vibrate()](Web-API-Navigator-vibrate--4b7230260b.md)
  - : Causes vibration on devices with support for it. Does nothing if vibration support isn't available.
- [Navigator.unregisterProtocolHandler()](Web-API-Navigator-unregisterProtocolHandler--e3a684d24c.md) *[secure context required]*
  - : Unregister a website that is a handler for a given protocol.

### Deprecated methods

- [Navigator.getUserMedia()](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/getUserMedia) *[deprecated]* *[secure context required]*
  - : After having prompted the user for permission, returns the audio or video stream associated to a camera or microphone on the local computer.
- [Navigator.getVRDisplays()](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/getVRDisplays) *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Returns a promise that resolves to an array of [VRDisplay](https://developer.mozilla.org/en-US/docs/Web/API/VRDisplay) objects representing any available VR devices connected to the computer.
- [Navigator.javaEnabled()](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/javaEnabled)
  - : Always returns false.
- [Navigator.taintEnabled()](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/taintEnabled)
  - : Returns `false`. JavaScript taint/untaint functions removed in JavaScript 1.2.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator)
