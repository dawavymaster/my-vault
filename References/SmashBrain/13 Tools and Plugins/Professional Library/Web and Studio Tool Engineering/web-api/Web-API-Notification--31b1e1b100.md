---
title: MDN — Notification
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Notification
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 309f0f5e4c2f22bf00ec03469fb8c077c15cf0713c3877604d4c559b627ee38d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 678
---

# MDN — Notification

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [Notification: Notification() constructor](Web-API-Notification-Notification--542cbe57a6.md) · [Notification: actions property](Web-API-Notification-actions--e75d331509.md) · [Notification: close() method](Web-API-Notification-close--78c1ce3fb4.md) · [Notification: navigate property](Web-API-Notification-navigate--5d1f9a548e.md) · [Notification: permission static property](Web-API-Notification-permission_static--25c559a532.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Notification) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/notification/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/notification/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Notification`

## Reference text

*[secure context required]* *[worker availability: see upstream page]*

The **`Notification`** interface of the [Notifications API](https://developer.mozilla.org/en-US/docs/Web/API/Notifications%20API) is used to configure and display desktop notifications to the user.

These notifications' appearance and specific functionality vary across platforms but generally they provide a way to asynchronously provide information to the user.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Notification)

## Constructor

- [Notification()](Web-API-Notification-Notification--542cbe57a6.md)
  - : Creates a new instance of the `Notification` object.

## Static properties

_Also inherits properties from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)_.

- [Notification.permission](Web-API-Notification-permission_static--25c559a532.md) *[read-only]*
  - : A string representing the current permission to display notifications. Possible values are:
    - `denied` — The user refuses to have notifications displayed.
    - `granted` — The user accepts having notifications displayed.
    - `default` — The user choice is unknown and therefore the browser will act as if the value were denied.

- [Notification.maxActions](https://developer.mozilla.org/en-US/docs/Web/API/Notification/maxActions_static) *[read-only]*
  - : The maximum number of actions supported by the device and the User Agent.

## Instance properties

_Also inherits properties from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)_.

- [Notification.actions](Web-API-Notification-actions--e75d331509.md) *[read-only]*
  - : The actions array of the notification as specified in the constructor's `options` parameter.
- [Notification.badge](https://developer.mozilla.org/en-US/docs/Web/API/Notification/badge) *[read-only]*
  - : A string containing the URL of an image to represent the notification when there is not enough space to display the notification itself such as for example, the Android Notification Bar. On Android devices, the badge should accommodate devices up to 4x resolution, about 96 by 96 px, and the image will be automatically masked.
- [Notification.body](https://developer.mozilla.org/en-US/docs/Web/API/Notification/body) *[read-only]*
  - : The body string of the notification as specified in the constructor's `options` parameter.
- [Notification.data](https://developer.mozilla.org/en-US/docs/Web/API/Notification/data) *[read-only]*
  - : Returns a structured clone of the notification's data.
- [Notification.dir](https://developer.mozilla.org/en-US/docs/Web/API/Notification/dir) *[read-only]*
  - : The text direction of the notification as specified in the constructor's `options` parameter.
- [Notification.icon](https://developer.mozilla.org/en-US/docs/Web/API/Notification/icon) *[read-only]*
  - : The URL of the image used as an icon of the notification as specified in the constructor's `options` parameter.
- [Notification.image](https://developer.mozilla.org/en-US/docs/Web/API/Notification/image) *[read-only]* *[experimental]*
  - : The URL of an image to be displayed as part of the notification, as specified in the constructor's `options` parameter.
- [Notification.lang](https://developer.mozilla.org/en-US/docs/Web/API/Notification/lang) *[read-only]*
  - : The language code of the notification as specified in the constructor's `options` parameter.
- [Notification.navigate](Web-API-Notification-navigate--5d1f9a548e.md) *[read-only]*
  - : The navigation URL of the notification. When set, activating the notification navigates to this URL instead of firing the [click](https://developer.mozilla.org/en-US/docs/Web/API/Notification/click_event) or [notificationclick](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/notificationclick_event) event.
- [Notification.renotify](https://developer.mozilla.org/en-US/docs/Web/API/Notification/renotify) *[read-only]* *[experimental]*
  - : Specifies whether the user should be notified after a new notification replaces an old one.
- [Notification.requireInteraction](https://developer.mozilla.org/en-US/docs/Web/API/Notification/requireInteraction) *[read-only]*
  - : A boolean value indicating that a notification should remain active until the user clicks or dismisses it, rather than closing automatically.
- [Notification.silent](https://developer.mozilla.org/en-US/docs/Web/API/Notification/silent) *[read-only]*
  - : Specifies whether the notification should be silent — i.e., no sounds or vibrations should be issued regardless of the device settings.
- [Notification.tag](https://developer.mozilla.org/en-US/docs/Web/API/Notification/tag) *[read-only]*
  - : The ID of the notification (if any) as specified in the constructor's `options` parameter.
- [Notification.timestamp](https://developer.mozilla.org/en-US/docs/Web/API/Notification/timestamp) *[read-only]* *[experimental]*
  - : Specifies the time at which a notification is created or applicable (past, present, or future).
- [Notification.title](https://developer.mozilla.org/en-US/docs/Web/API/Notification/title) *[read-only]*
  - : The title of the notification as specified in the first parameter of the constructor.
- [Notification.vibrate](https://developer.mozilla.org/en-US/docs/Web/API/Notification/vibrate) *[read-only]* *[deprecated]*
  - : Specifies a vibration pattern for devices with vibration hardware to emit.

## Static methods

_Also inherits methods from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)_.

- [Notification.requestPermission()](Web-API-Notification-requestPermission_static--b3140d6e36.md)
  - : Requests permission from the user to display notifications.

## Instance methods

_Also inherits methods from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)_.

- [Notification.close()](Web-API-Notification-close--78c1ce3fb4.md)
  - : Programmatically closes a notification instance.

## Events

_Also inherits events from its parent interface, [EventTarget](Web-API-EventTarget--2559768534.md)_.

- [click](https://developer.mozilla.org/en-US/docs/Web/API/Notification/click_event)
  - : Fires when the user clicks the notification.
- [close](https://developer.mozilla.org/en-US/docs/Web/API/Notification/close_event)
  - : Fires when the user closes the notification.
- [error](https://developer.mozilla.org/en-US/docs/Web/API/Notification/error_event)
  - : Fires when the notification encounters an error.
- [show](https://developer.mozilla.org/en-US/docs/Web/API/Notification/show_event)
  - : Fires when the notification is displayed.

## Examples

Assume this basic HTML:

```html
<button>Notify me!</button>
```

It's possible to send a notification as follows — here we present a fairly verbose and complete set of code you could use if you wanted to first check whether notifications are supported, then check if permission has been granted for the current origin to send notifications, then request permission if required, before then sending a notification.

```js
document.querySelector("button").addEventListener("click", notifyMe);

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

We no longer show a live sample on this page, as Chrome and Firefox no longer allow notification permissions to be requested from cross-origin [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md)s, with other browsers to follow. To see an example in action, check out our [To-do list example](https://github.com/mdn/dom-examples/tree/main/to-do-notifications) (also see [the app running live](https://mdn.github.io/dom-examples/to-do-notifications/)).

> [!NOTE]
> In the above example we spawn notifications in response to a user gesture (clicking a button). This is not only best practice — you should not be spamming users with notifications they didn't agree to — but going forward browsers will explicitly disallow notifications not triggered in response to a user gesture. Firefox is already doing this from version 72, for example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Notification)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Notification)

## See also

- [Using the Notifications API](Web-API-Notifications_API-Using_the_Notifications_API--8d8d1d3558.md)
