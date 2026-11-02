---
title: 'MDN — Notification: actions property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Notification/actions
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e3612c79972002f5d9acb9d726d2b219400015d43f8b1e29dadc9b584f233e33
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 323
---

# MDN — Notification: actions property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Notification](Web-API-Notification--31b1e1b100.md) · [Notification: Notification() constructor](Web-API-Notification-Notification--542cbe57a6.md) · [Notification: navigate property](Web-API-Notification-navigate--5d1f9a548e.md) · [Notifications API](Web-API-Notifications_API--7b644fc534.md) · [Using the Notifications API](Web-API-Notifications_API-Using_the_Notifications_API--8d8d1d3558.md) · [ServiceWorkerRegistration: showNotification() method](Web-API-ServiceWorkerRegistration-showNotification--c5f2a48993.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Notification/actions) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/notification/actions/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/notification/actions/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Notification.actions`

## Reference text

*[secure context required]* *[worker availability: see upstream page]*

The **`actions`** read-only property of the [Notification](Web-API-Notification--31b1e1b100.md) interface provides the actions available for users to select when interacting with the notification.

## Value

A read-only array of actions.
Each element in the array is an object with the following members:

- `action`
  - : A string identifying a user action to be displayed on the notification.
- `title`
  - : A string containing action text to be shown to the user.
- `icon`
  - : A string containing the URL of an icon to display with the action.
- `navigate` *[optional]* *[experimental]*
  - : A string containing a URL to navigate to when the user activates this action.
    When set, the user agent navigates to this URL instead of firing the [notificationclick](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/notificationclick_event) event.
    See [Notification.navigate](Web-API-Notification-navigate--5d1f9a548e.md) for more information.

## Description

Notification actions are buttons or controls that appear within [persistent notifications](Web-API-Notifications_API--7b644fc534.md).
They are set using the [`actions`](Web-API-ServiceWorkerRegistration-showNotification--c5f2a48993.md) option of the second argument of the [showNotification()](Web-API-ServiceWorkerRegistration-showNotification--c5f2a48993.md) method.
Note that actions are not available for non-persistent notifications.
If you pass an `options` object with an `actions` property that is anything other than `null` to the [Notification()](Web-API-Notification-Notification--542cbe57a6.md) constructor, a `TypeError` is thrown.

Clicking the button associated with an action navigates to the URL set in the [`navigate`](#navigate) option if one is specified.
Otherwise, it fires a [`notificationclick`](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/notificationclick_event) event on the service worker that includes the action that was selected (and the associated `Notification` instance), so the worker can handle it without the user ever switching to your page.

> [!NOTE]
> Browsers typically limit the maximum number of actions they will display for a particular notification.
> Check the static [Notification.maxActions](https://developer.mozilla.org/en-US/docs/Web/API/Notification/maxActions_static) property to determine the limit.

## Examples

### Basic usage

The following code shows how a service worker might listen for the `notificationclick` event and use it to retrieve both the clicked action and an array of all actions.

```js
// sw.js
self.addEventListener("notificationclick", (event) => {
  const clickedAction = event.action; // e.g. "reply" or "" if body was clicked

  // Read all defined actions
  const notification = event.notification; // the Notification object
  console.log(notification.actions); // full array of action objects

  notification.close();
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Notification/actions)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Notification/actions)

## See also

- [Using the Notifications API](Web-API-Notifications_API-Using_the_Notifications_API--8d8d1d3558.md)
- [Notification.maxActions](https://developer.mozilla.org/en-US/docs/Web/API/Notification/maxActions_static)
