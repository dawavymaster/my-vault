---
title: MDN — Permissions API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Permissions_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 896228c3dca7c18db2636c26bf8800203ddb5da74efab307662f51b1880cbe0d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 885
---

# MDN — Permissions API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Background Synchronization API](Web-API-Background_Synchronization_API--84a713646e.md) · [Clipboard API](Web-API-Clipboard_API--12be9dc917.md) · [Compute Pressure API](Web-API-Compute_Pressure_API--82ba215e4f.md) · [Geolocation](Web-API-Geolocation--5ba49ca31a.md) · [Geolocation API](Web-API-Geolocation_API--901036a048.md) · [HTMLGeolocationElement: permissionStatus property](Web-API-HTMLGeolocationElement-permissionStatus--6d3688ac32.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Permissions_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/permissions_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/permissions_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.Permissions', 'api.Navigator.permissions', 'api.WorkerNavigator.permissions']`
- spec-urls: `https://w3c.github.io/permissions/`

## Reference text

[MDN DefaultAPISidebar — Permissions API](https://developer.mozilla.org/en-US/docs/Web/API/Permissions_API)*[worker availability: see upstream page]*

The **Permissions API** provides a consistent programmatic way to query the status of API permissions attributed to the current context, such as a web page or worker.
For example, it can be used to determine if permission to access a particular feature or API has been granted, denied, or requires specific user permission.

## Concepts and usage

Historically different APIs handle their own permissions inconsistently — for example the [Notifications API](Web-API-Notifications_API--7b644fc534.md) provided its own methods for requesting permissions and checking permission status, whereas the [Geolocation API](Web-API-Geolocation--5ba49ca31a.md) did not.
The Permissions API provides the tools to allow developers to implement a consistent user experience for working with permissions.

The permissions from this API effectively aggregate all security restrictions for the context, including any requirement for an API to be used in a secure context, [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md) restrictions applied to the document, requirements for user interaction, and user prompts.
So, for example, if an API is restricted by permissions policy, the returned permission would be `denied` and the user would not be prompted for access.

The `permissions` property has been made available on the [Navigator](Web-API-Navigator--b2cd0cceb8.md) object, both in the standard browsing context and the worker context ([WorkerNavigator](Web-API-WorkerNavigator--25bfc519f1.md) — so permission checks are available inside workers), and returns a [Permissions](https://developer.mozilla.org/en-US/docs/Web/API/Permissions) object that provides access to the Permissions API functionality.

Once you have this object you can then use the [Permissions.query()](Web-API-Permissions-query--fa5bf04421.md) method to return a promise that resolves with the [PermissionStatus](Web-API-HTMLGeolocationElement-permissionStatus--6d3688ac32.md) for a specific API.

### Requesting permission

If the permission status is `prompt`, the user must acknowledge a prompt to grant access to the feature.

The mechanism that triggers this prompt will depend on the specific API — it is not defined as part of the Permissions API.
Generally the trigger is code calling a method to access or open the feature, or that registers for notifications from the feature that will subsequently access it.

Note that not all features require a prompt.
Permission might be granted by a `Permission Policy`, implicitly by [transient activation](https://developer.mozilla.org/en-US/docs/Glossary/transient%20activation), or via some other mechanism.

### Revoking permission

Permission revocation is not managed by the API.
More specifically, a [Permissions.revoke()](https://developer.mozilla.org/en-US/docs/Web/API/Permissions/revoke) method was proposed, but has since been removed from those browsers where it was implemented.

Users can manually remove permission for particular sites using browser settings:

- **Firefox**: _Hamburger Menu > Settings > Privacy & Security > Permissions_ (then select the **Settings** button for the permission of interest).
- **Chrome**: _Hamburger Menu > Settings > Show advanced settings_. In the _Privacy_ section, click _Content Settings_. In the resulting dialog, find the _Location_ section and select _Ask when a site tries to…_. Finally, click _Manage Exceptions_ and remove the permissions you granted to the sites you are interested in.

### Permission-aware APIs

Not all APIs' permission statuses can be queried using the Permissions API.
A non-exhaustive list of permission-aware APIs includes:

- [Background Synchronization API](Web-API-Background_Synchronization_API--84a713646e.md): `background-sync` (should always be granted)
- [Clipboard API](Web-API-Clipboard_API--12be9dc917.md): `clipboard-read`, `clipboard-write`
- [Compute Pressure API](Web-API-Compute_Pressure_API--82ba215e4f.md): `compute-pressure`
- [Geolocation API](Web-API-Geolocation_API--901036a048.md): `geolocation`
- [Local Font Access API](Web-API-Local_Font_Access_API--8dde498197.md): `local-fonts`
- [Local Network Access](../web-security/Web-Security-Defenses-Local_network_access--6dce3c842d.md): `local-network`, `loopback-network`. The older `local-network-access` permission is still supported as an alias for the more granular equivalents.
- [Media Capture and Streams API](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md): `microphone`, `camera`
- [Notifications API](Web-API-Notifications_API--7b644fc534.md): `notifications`
- [Web-based Payment Handler API](Web-API-Web-Based_Payment_Handler_API--14f092f653.md): `payment-handler`
- [Push API](Web-API-Push_API--6c4c9c2f0d.md): `push`
- [Screen Capture API](Web-API-Screen_Capture_API--a1d20ba07f.md): `captured-surface-control`, `display-capture`
- [Screen Wake Lock API](Web-API-Screen_Wake_Lock_API--d8c23a22cc.md): `screen-wake-lock`
- [Sensor APIs](Web-API-Sensor_APIs--a770137201.md): `accelerometer`, `gyroscope`, `magnetometer`, `ambient-light-sensor`
- [Storage Access API](Web-API-Storage_Access_API--f0efcb2aca.md): `storage-access`, `top-level-storage-access`
- [Storage API](Web-API-Storage_API--1c1de9849d.md): `persistent-storage`
- [Web Bluetooth API](Web-API-Web_Bluetooth_API--c3f3d69690.md): `bluetooth`
- [Web MIDI API](Web-API-Web_MIDI_API--008dc6a828.md): `midi`
- [Web Periodic Background Synchronization API](Web-API-Web_Periodic_Background_Synchronization_API--cad0544066.md): `periodic-background-sync`
- [Window Management API](Web-API-Window_Management_API--c66f2116e7.md): `window-management`

## Interfaces

- [Permissions](https://developer.mozilla.org/en-US/docs/Web/API/Permissions)
  - : Provides the core Permission API functionality, such as methods for querying and revoking permissions.
- [PermissionStatus](Web-API-HTMLGeolocationElement-permissionStatus--6d3688ac32.md)
  - : Provides access to the current status of a permission, and an event handler to respond to changes in permission status.

### Extensions to other interfaces

- [Navigator.permissions](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/permissions) and [WorkerNavigator.permissions](https://developer.mozilla.org/en-US/docs/Web/API/WorkerNavigator/permissions) *[read-only]*
  - : Provides access to the [Permissions](https://developer.mozilla.org/en-US/docs/Web/API/Permissions) object from the main context and worker context respectively.

## Examples

We have created an example called Location Finder.
You can [run the example live](https://chrisdavidmills.github.io/location-finder-permissions-api/), [view the source code on GitHub](https://github.com/chrisdavidmills/location-finder-permissions-api/tree/gh-pages), or read more about how it works in our article [Using the Permissions API](Web-API-Permissions_API-Using_the_Permissions_API--7632e44b66.md).

The [`Permissions.query()` example](Web-API-Permissions-query--fa5bf04421.md) also so shows code that tests most permissions on the current browser and logs the result.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Permissions_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Permissions_API)

## See also

- [Using the Permissions API](Web-API-Permissions_API-Using_the_Permissions_API--7632e44b66.md)
- [Using the Permissions API to Detect How Often Users Allow or Deny Camera Access](https://blog.addpipe.com/using-permissions-api-to-detect-getusermedia-responses/)
- [Notification.permission](Web-API-Notification-permission_static--25c559a532.md)
- [Privacy, permissions, and information security](../web-privacy/Web-Privacy--0ba38ab3ea.md)
