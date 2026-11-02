---
title: 'MDN — Notification: permission static property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Notification/permission_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 40fe10c806091c3fd192d7e5c2adc6dd73e207e124986d231c6d40b68e170be7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 168
---

# MDN — Notification: permission static property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Notification](Web-API-Notification--31b1e1b100.md) · [Notifications API](Web-API-Notifications_API--7b644fc534.md) · [Using the Notifications API](Web-API-Notifications_API-Using_the_Notifications_API--8d8d1d3558.md) · [Permissions API](Web-API-Permissions_API--f6a5cf408a.md) · [Using the Permissions API](Web-API-Permissions_API-Using_the_Permissions_API--7632e44b66.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Notification/permission_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/notification/permission_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/notification/permission_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-property`
- browser-compat: `api.Notification.permission_static`

## Reference text

*[secure context required]* *[worker availability: see upstream page]*

The **`permission`** read-only static property of the [Notification](Web-API-Notification--31b1e1b100.md)
interface indicates the current permission granted by the user for the current origin to
display web notifications.

## Value

A string representing the current permission. The value can be:

- `granted`
  - : The user has explicitly granted permission for the current
    origin to display system notifications.
- `denied`
  - : The user has explicitly denied permission for the current
    origin to display system notifications.
- `default`
  - : The user decision is unknown; in this case the application
    will act as if permission was `denied`.

## Examples

The following snippet could be used if you wanted to first check whether notifications
are supported, then check if permission has been granted for the current origin to send
notifications, then request permission if required, before then sending a notification.

```js
function notifyMe() {
  if (!("Notification" in window)) {
    // Check if the browser supports notifications
    alert("This browser does not support desktop notification");
  } else if (Notification.permission === "granted") {
    // Check whether notification permissions have already been granted;
    // if so, create a notification
    const notification = new Notification("Hi there!");
    // …
  } else if (Notification.permission !== "denied") {
    // We need to ask the user for permission
    Notification.requestPermission().then((permission) => {
      // If the user accepts, let's create a notification
      if (permission === "granted") {
        const notification = new Notification("Hi there!");
        // …
      }
    });
  }

  // At last, if the user has denied notifications, and you
  // want to be respectful there is no need to bother them anymore.
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Notification/permission_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Notification/permission_static)

## See also

- [Notifications API](Web-API-Notifications_API--7b644fc534.md)
- [Using the Notifications API](Web-API-Notifications_API-Using_the_Notifications_API--8d8d1d3558.md)
- [Permissions API](Web-API-Permissions_API--f6a5cf408a.md)
- [Using the Permissions API](Web-API-Permissions_API-Using_the_Permissions_API--7632e44b66.md)
