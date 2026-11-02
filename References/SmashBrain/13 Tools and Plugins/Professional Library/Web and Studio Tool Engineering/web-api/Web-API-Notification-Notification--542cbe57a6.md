---
title: 'MDN — Notification: Notification() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Notification/Notification
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b9c94c075ba5f2251f8b528f0bdf2aa68e68d5543fd355f499d04e71316277ad
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 950
---

# MDN — Notification: Notification() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Notification](Web-API-Notification--31b1e1b100.md) · [Notification: navigate property](Web-API-Notification-navigate--5d1f9a548e.md) · [Notification: requestPermission() static method](Web-API-Notification-requestPermission_static--b3140d6e36.md) · [Notifications API](Web-API-Notifications_API--7b644fc534.md) · [Using the Notifications API](Web-API-Notifications_API-Using_the_Notifications_API--8d8d1d3558.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Notification/Notification) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/notification/notification/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/notification/notification/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.Notification.Notification`

## Reference text

*[secure context required]* *[worker availability: see upstream page]*

The **`Notification()`** constructor creates a new [Notification](Web-API-Notification--31b1e1b100.md) object instance, which represents a user notification.

> [!WARNING]
> This constructor throws a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) when called in nearly all mobile browsers.
> Instead, you need to register a service worker and use [ServiceWorkerRegistration.showNotification()](Web-API-ServiceWorkerRegistration-showNotification--c5f2a48993.md).

## Syntax

```js-nolint
new Notification(title)
new Notification(title, options)
```

### Parameters

- `title`
  - : Defines a title for the notification, which is shown at the top of the notification window.
- `options` *[optional]*
  - : An options object containing any custom settings that you want to apply to the notification.
    The possible options are:
    - `actions` *[optional]*
      - : Must be unspecified or an empty array.
        `actions` is only supported for [persistent notifications](Web-API-Notifications_API--7b644fc534.md) fired from a service worker using [ServiceWorkerRegistration.showNotification()](Web-API-ServiceWorkerRegistration-showNotification--c5f2a48993.md).
    - `badge` *[optional]*
      - : A string containing the URL of a small icon representing the web application itself.
        The badge is used by the platform when there is not enough space to display the full notification — for example, in a status bar.
        It should have less visual priority than the `icon` and `image` options.
        On Android, the badge should accommodate up to 4x display resolution (about 96×96px), and the image will be automatically masked to a monochrome silhouette.
    - `body` *[optional]*
      - : A string representing the body text of the notification, which is displayed below the title.
        The default is the empty string.
    - `data` *[optional]*
      - : Arbitrary data that you want associated with the notification.
        This can be of any [structured-clonable](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md) data type.
        The default is `null`.
    - `dir` *[optional]*
      - : The direction in which to display the notification.
        It defaults to `auto`, which just adopts the browser's language setting behavior, but you can override that behavior by setting values of `ltr` and `rtl` (although most browsers seem to ignore these settings.)
    - `icon` *[optional]*
      - : A string containing the URL of a small image that reinforces the notification — for example, an app logo or a photo of the message sender.
        It is displayed alongside the notification title and body.
    - `image` *[optional]*
      - : A string containing the URL of a large image displayed as part of the notification's content body — for example, a news photo or product thumbnail.
        It has the highest visual priority of the three image options (`image`, `icon`, `badge`). See [Notifications with different images](Web-API-ServiceWorkerRegistration-showNotification--c5f2a48993.md) for a comparison of these three image options.
    - `lang` *[optional]*
      - : The notification's language, as specified using a string representing a [BCP 47 language tag](https://developer.mozilla.org/en-US/docs/Glossary/BCP%2047%20language%20tag).
        The default is the empty string.
    - `navigate` *[optional]* *[experimental]*
      - : A string containing a URL to navigate to when the user activates the notification.
        When set, the user agent navigates to this URL instead of firing the [click](https://developer.mozilla.org/en-US/docs/Web/API/Notification/click_event) event.
        The value is parsed relative to the base URL of the page.
        See [Notification.navigate](Web-API-Notification-navigate--5d1f9a548e.md) for more information.
    - `renotify` *[optional]*
      - : A boolean value specifying whether the user should be notified after a new notification replaces an old one.
        The default is `false`, which means they won't be notified.
        If `true`, `tag` must also be set.
    - `requireInteraction` *[optional]*
      - : Indicates that a notification should remain active until the user clicks or dismisses it, rather than closing automatically.
        The default value is `false`.
    - `silent` *[optional]*
      - : A boolean value specifying whether the notification should be silent, i.e., no sounds or vibrations should be issued regardless of the device settings.
        If set to `true`, the notification is silent; if set to `null` (the default value), the device's default settings are respected.
    - `tag` *[optional]*
      - : A string representing an identifying tag for the notification.
        The default is the empty string.
    - `timestamp` *[optional]*
      - : A timestamp, given as [Unix time](https://developer.mozilla.org/en-US/docs/Glossary/Unix%20time) in milliseconds, representing the time associated with the notification.
        This could be in the past when a notification is used for a message that couldn't immediately be delivered because the device was offline, or in the future for a meeting that is about to start.
    - `vibrate` *[optional]*
      - : A [vibration pattern](Web-API-Vibration_API--bc7fcaa7d1.md) for the device's vibration hardware to emit with the notification.
        If specified, `silent` must not be `true`.

### Return value

An instance of the [Notification](Web-API-Notification--31b1e1b100.md) object.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if:
    - The constructor is called within the [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md).
    - The `actions` option is specified and is not empty.
    - The `silent` option is `true` and the `vibrate` option is specified.
    - The `renotify` option is `true` but the `tag` option is empty.
- `DataCloneError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if serializing the `data` option failed for some reason.

## Description

The constructor creates a new [Notification](Web-API-Notification--31b1e1b100.md) object instance, which represents a user notification.

You must get permission to display notifications using [Notification.requestPermission()](Web-API-Notification-requestPermission_static--b3140d6e36.md).
The permission may not be grantable, for example if the page is in private browsing mode.

This constructor throws a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) when called in nearly all mobile browsers, and this is unlikely to change, because web pages on mobile devices almost never "run in the background", which is the main use case for notifications.
Instead, you need to register a service worker and use [ServiceWorkerRegistration.showNotification()](Web-API-ServiceWorkerRegistration-showNotification--c5f2a48993.md).
See [Chrome issue #481856](https://crbug.com/481856) for more information.

## Examples

For more examples, see the [Notification](Web-API-Notification--31b1e1b100.md) page and [Using the Notifications API](Web-API-Notifications_API-Using_the_Notifications_API--8d8d1d3558.md).

### Basic example

This is a basic example that shows a notification if permission is already granted.
This will not work on mobile devices.

```js
if (Notification.permission === "granted") {
  const notification = new Notification("Hi there!");
}
```

### Using Notification() as a fallback

This example shows a more robust approach that allows showing notifications on both desktop and mobile devices.

First we check if [Notification](Web-API-Notification--31b1e1b100.md) is supported, and if permission has been granted, returning early if either condition is not met.
We then check if there is an active service worker.
If so, we use it to call [ServiceWorkerRegistration.showNotification()](Web-API-ServiceWorkerRegistration-showNotification--c5f2a48993.md); if not, we fall back to calling the constructor.

```js
async function showNotification(title, options = {}) {
  if (!("Notification" in window)) return;
  if (Notification.permission !== "granted") return;

  // Only use SW if one is already active — don't hang waiting
  const swReg = navigator.serviceWorker?.controller
    ? await navigator.serviceWorker.getRegistration()
    : null;

  if (swReg) {
    await swReg.showNotification(title, options);
  } else {
    new Notification(title, options);
  }
}
```

Note that this will still throw an error on a mobile device if the page does not have a service worker ready.
Depending on your application, you might wrap this code in a `try...catch` block.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Notification/Notification)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Notification/Notification)

## See also

- [Using the Notifications API](Web-API-Notifications_API-Using_the_Notifications_API--8d8d1d3558.md)
