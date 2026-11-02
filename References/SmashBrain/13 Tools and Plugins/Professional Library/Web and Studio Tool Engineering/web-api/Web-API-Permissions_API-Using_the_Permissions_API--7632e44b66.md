---
title: MDN — Using the Permissions API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Permissions_API/Using_the_Permissions_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d11166dfa345efc7fc623130c57e2e21952ea02ef6bb39dd09647cf6d2958b04
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 710
---

# MDN — Using the Permissions API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Clipboard API](Web-API-Clipboard_API--12be9dc917.md) · [Geolocation: getCurrentPosition() method](Web-API-Geolocation-getCurrentPosition--47edbb1983.md) · [Geolocation API](Web-API-Geolocation_API--901036a048.md) · [HTMLGeolocationElement: permissionStatus property](Web-API-HTMLGeolocationElement-permissionStatus--6d3688ac32.md) · [Notifications API](Web-API-Notifications_API--7b644fc534.md) · [Permissions: query() method](Web-API-Permissions-query--fa5bf04421.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Permissions_API/Using_the_Permissions_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/permissions_api/using_the_permissions_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/permissions_api/using_the_permissions_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — Permissions API](https://developer.mozilla.org/en-US/docs/Web/API/Permissions_API/Using_the_Permissions_API)

This article provides a basic guide to using the [Permissions API](Web-API-Permissions_API--f6a5cf408a.md), which provides a programmatic way to query the status of API permissions attributed to the current context.

## The trouble with asking for permission…

Permissions on the Web are a necessary evil, but they are not much fun to deal with as developers.

Historically, different APIs handle their own permissions inconsistently — for example the [Notifications API](Web-API-Notifications_API--7b644fc534.md) had its own methods for checking the permission status and requesting permission, whereas the [Geolocation API](Web-API-Geolocation_API--901036a048.md) did not.

The [Permissions API](Web-API-Permissions_API--f6a5cf408a.md) provides a consistent approach for developers, and allows them to implement a better user experience as far as permissions are concerned.
Specifically, developers can use [Permissions.query()](Web-API-Permissions-query--fa5bf04421.md) to check whether permission to use a particular API in the current context is granted, denied, or requires specific user permission via a prompt.
Querying permissions in the main thread is [broadly supported](Web-API-Permissions_API--f6a5cf408a.md), and also in [Workers](Web-API-Permissions_API--f6a5cf408a.md) (with a notable exception).

Many APIs now enable permission querying, such as the [Clipboard API](Web-API-Clipboard_API--12be9dc917.md), [Notifications API](Web-API-Notifications_API--7b644fc534.md), [Push API](Web-API-Push_API--6c4c9c2f0d.md), and [Web MIDI API](Web-API-Web_MIDI_API--008dc6a828.md). A list of many permission enabled APIs is provided in the [API Overview](Web-API-Permissions_API--f6a5cf408a.md), and you can get a sense of browser support in the [compatibility table here](Web-API-Permissions_API--f6a5cf408a.md).

[Permissions](https://developer.mozilla.org/en-US/docs/Web/API/Permissions) has other methods to specifically request permission to use an API, and to revoke permission, but these are deprecated (non-standard, and/or not broadly supported).

## A simple example

For this article, we have put together a simple demo called Location Finder. It uses Geolocation to query the user's current location and plot it out on a Google Map:

[Source image: Screenshot showing a map of Greenfield, UK.](https://developer.mozilla.org/en-US/docs/Web/API/Permissions_API/Using_the_Permissions_API/location-finder-with-permissions-api.png)

You can [run the example live](https://chrisdavidmills.github.io/location-finder-permissions-api/), or [view the source code on GitHub](https://github.com/chrisdavidmills/location-finder-permissions-api/tree/gh-pages). Most of the code is simple and unremarkable — below we'll just be walking through the Permissions API-related code, so check the code yourself if you want to study any of the other parts.

### Accessing the Permissions API

The [Navigator.permissions](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/permissions) property has been added to the browser to allow access to the global [Permissions](https://developer.mozilla.org/en-US/docs/Web/API/Permissions) object. This object will eventually include methods for querying, requesting, and revoking permissions, although currently it only contains [Permissions.query()](Web-API-Permissions-query--fa5bf04421.md); see below.

### Querying permission state

In our example, the Permissions functionality is handled by one function — `handlePermission()`. This starts off by querying the permission status using [Permissions.query()](Web-API-Permissions-query--fa5bf04421.md). Depending on the value of the [state](https://developer.mozilla.org/en-US/docs/Web/API/PermissionStatus/state) property of the [PermissionStatus](Web-API-HTMLGeolocationElement-permissionStatus--6d3688ac32.md) object returned when the promise resolves, it reacts differently:

- `"granted"`
  - : The "Enable Geolocation" button is hidden, as it isn't needed if Geolocation is already active.
- `"prompt"`
  - : The "Enable Geolocation" button is hidden, as it isn't needed if the user will be prompted to grant permission for Geolocation. The [Geolocation.getCurrentPosition()](Web-API-Geolocation-getCurrentPosition--47edbb1983.md) function is then run, which prompts the user for permission; it runs the `revealPosition()` function if permission is granted (which shows the map), or the `positionDenied()` function if permission is denied (which makes the "Enable Geolocation" button appear).
- `"denied"`
  - : The "Enable Geolocation" button is revealed (this code needs to be here too, in case the permission state is already set to denied for this origin when the page is first loaded).

```js
function handlePermission() {
  navigator.permissions.query({ name: "geolocation" }).then((result) => {
    if (result.state === "granted") {
      report(result.state);
      geoBtn.style.display = "none";
    } else if (result.state === "prompt") {
      report(result.state);
      geoBtn.style.display = "none";
      navigator.geolocation.getCurrentPosition(
        revealPosition,
        positionDenied,
        geoSettings,
      );
    } else if (result.state === "denied") {
      report(result.state);
      geoBtn.style.display = "inline";
    }
    result.addEventListener("change", () => {
      report(result.state);
    });
  });
}

function report(state) {
  console.log(`Permission ${state}`);
}

handlePermission();
```

### Permission descriptors

The [Permissions.query()](Web-API-Permissions-query--fa5bf04421.md) method takes a `PermissionDescriptor` dictionary as a parameter — this contains the name of the API you are interested in. Some APIs have more complex `PermissionDescriptor`s containing additional information, which inherit from the default `PermissionDescriptor`. For example, the `PushPermissionDescriptor` should also contain a Boolean that specifies if [`userVisibleOnly`](Web-API-PushManager-subscribe--147aa5e11d.md) is `true` or `false`.

### Responding to permission state changes

You'll notice that we're listening to the [change](https://developer.mozilla.org/en-US/docs/Web/API/PermissionStatus/change_event) event in the code above, attached to the [PermissionStatus](Web-API-HTMLGeolocationElement-permissionStatus--6d3688ac32.md) object — this allows us to respond to any changes in the permission status for the API we are interested in. At the moment we are just reporting the change in state.
