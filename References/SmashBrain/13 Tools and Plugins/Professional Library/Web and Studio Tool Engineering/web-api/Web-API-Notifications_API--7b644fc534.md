---
title: MDN — Notifications API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Notifications_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8da845cfbf41975b5fab49daaf38742db01f5986911ba95a78cd1165b36462f5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 564
---

# MDN — Notifications API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Notification](Web-API-Notification--31b1e1b100.md) · [Notification: Notification() constructor](Web-API-Notification-Notification--542cbe57a6.md) · [Notification: navigate property](Web-API-Notification-navigate--5d1f9a548e.md) · [Notification: requestPermission() static method](Web-API-Notification-requestPermission_static--b3140d6e36.md) · [Using the Notifications API](Web-API-Notifications_API-Using_the_Notifications_API--8d8d1d3558.md) · [ServiceWorker](Web-API-ServiceWorker--f41532192a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Notifications_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/notifications_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/notifications_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.Notification', 'api.ServiceWorkerRegistration.showNotification', 'api.ServiceWorkerRegistration.getNotifications']`
- spec-urls: `https://notifications.spec.whatwg.org/`

## Reference text

[MDN DefaultAPISidebar — Web Notifications](https://developer.mozilla.org/en-US/docs/Web/API/Notifications_API)*[secure context required]* *[worker availability: see upstream page]*

The Notifications API allows web pages to control the display of system notifications to the end user.

## Concepts and usage

A web notification is a message box used to inform users when events occur on web apps. Web notifications are rendered by the operating system's native notification system, making them display identically to notifications from any other app on the platform.
Because the underlying OS renders web notifications, they are outside the top-level browsing context viewport, and can be shown even when the user has switched tabs or moved to a different app.

### Persistent and non-persistent notifications

The Notifications API supports two types of notifications:

- **Non-persistent notifications** are created in a browsing context, such as a web page or tab.
  Their lifetime is tied to the lifetime of the page — if the page is closed, the notification can no longer be interacted with.

  They are created using the [Notification()](Web-API-Notification-Notification--542cbe57a6.md) constructor and fire events such as [click](https://developer.mozilla.org/en-US/docs/Web/API/Notification/click_event) directly on the `Notification` instance.

- **Persistent notifications** are created from a service worker, and can remain interactive beyond the lifetime of an individual page.

  They are created by calling [ServiceWorkerRegistration.showNotification()](Web-API-ServiceWorkerRegistration-showNotification--c5f2a48993.md) from inside a service worker and fire [notificationclick](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/notificationclick_event) and [notificationclose](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/notificationclose_event) events on the [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md).

> [!NOTE]
> If your code needs to run on mobile devices then you **must** use persistent notifications!
> The [Notification()](Web-API-Notification-Notification--542cbe57a6.md) constructor will throw a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) on most mobile browsers.

### Notifications require user permission

In order to use notifications, the user needs to grant the current origin permission to display system notifications.
This is generally done when the app or site initializes, using the [Notification.requestPermission()](Web-API-Notification-requestPermission_static--b3140d6e36.md) method.
This method should only be called when handling a user gesture, such as when handling a mouse click.
For example:

```js
btn.addEventListener("click", () => {
  let promise = Notification.requestPermission();
  // wait for permission
});
```

This will spawn a request dialog, along the following lines:

[Source image: A dialog box asking the user to allow notifications from that origin. There are options to never allow or allow notifications.](https://developer.mozilla.org/en-US/docs/Web/API/Notifications_API/screen_shot_2019-12-11_at_9.59.14_am.png)

From here the user can choose to allow notifications from this origin, or block them.
Once a choice has been made, the setting will generally persist for the current session.

### Notification display and handling

Notifications are created using the [Notification()](Web-API-Notification-Notification--542cbe57a6.md) constructor.
This must be passed a title argument, and can optionally be passed a parameter to specify options such as text direction, body text, icon to display, notification sound to play, and more.

For example, the following code shows how you might create a notification that sets the [`navigate`](Web-API-Notification-Notification--542cbe57a6.md) option, specifying a URL that will be opened if the notification is accepted (you can also define click handlers to process notification actions).

```js
if (Notification.permission === "granted") {
  const notification = new Notification("New message from Alice", {
    body: "Hey, are you free for lunch?",
    navigate: "/messages/alice",
  });
}
```

For more usage examples see [Using the Notifications API](Web-API-Notifications_API-Using_the_Notifications_API--8d8d1d3558.md).

## Interfaces

- [Notification](Web-API-Notification--31b1e1b100.md)
  - : Defines a notification object.
    When activated, a non-persistent notification fires a [click](https://developer.mozilla.org/en-US/docs/Web/API/Notification/click_event) event, unless a [navigate](Web-API-Notification-navigate--5d1f9a548e.md) URL is set, in which case the user agent navigates to that URL instead.
- [NotificationEvent](https://developer.mozilla.org/en-US/docs/Web/API/NotificationEvent)
  - : Represents a notification event dispatched on the [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md) of a [ServiceWorker](Web-API-ServiceWorker--f41532192a.md).

### Extensions to other interfaces

- [notificationclick](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/notificationclick_event) event
  - : Occurs when a user clicks on a displayed persistent notification, unless a [navigate](Web-API-Notification-navigate--5d1f9a548e.md) URL is set.
- [notificationclose](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/notificationclose_event) event
  - : Occurs when a user closes a displayed notification.
- [ServiceWorkerRegistration.getNotifications()](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/getNotifications)
  - : Returns a list of the notifications in the order that they were created from the current origin via the current service worker registration.
- [ServiceWorkerRegistration.showNotification()](Web-API-ServiceWorkerRegistration-showNotification--c5f2a48993.md)
  - : Displays the notification with the requested title.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Notifications_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Notifications_API)

## See also

- [Using the Notifications API](Web-API-Notifications_API-Using_the_Notifications_API--8d8d1d3558.md)
