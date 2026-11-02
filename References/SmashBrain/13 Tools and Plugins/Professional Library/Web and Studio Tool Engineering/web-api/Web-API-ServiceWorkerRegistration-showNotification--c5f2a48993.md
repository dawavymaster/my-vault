---
title: 'MDN — ServiceWorkerRegistration: showNotification() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/showNotification
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 13cc5183842fbc73b6b4ba68c07a03e71f0f67c1e5c0aee561c53e14ab28f8f7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1127
---

# MDN — ServiceWorkerRegistration: showNotification() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Notification](Web-API-Notification--31b1e1b100.md) · [Notification: navigate property](Web-API-Notification-navigate--5d1f9a548e.md) · [ServiceWorkerRegistration](Web-API-ServiceWorkerRegistration--8fe6151170.md) · [Vibration API](Web-API-Vibration_API--bc7fcaa7d1.md) · [The structured clone algorithm](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/showNotification) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serviceworkerregistration/shownotification/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/serviceworkerregistration/shownotification/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.ServiceWorkerRegistration.showNotification`

## Reference text

*[secure context required]* *[worker availability: see upstream page]*

The **`showNotification()`** method of the
[ServiceWorkerRegistration](Web-API-ServiceWorkerRegistration--8fe6151170.md) interface creates a notification on an active
service worker.

## Syntax

```js-nolint
showNotification(title)
showNotification(title, options)
```

### Parameters

- `title`
  - : Defines a title for the notification, which is shown at the top of the notification window.
- `options` *[optional]*
  - : An options object containing any custom settings that you want to apply to the notification.
    The possible options are:
    - `actions` *[optional]* *[experimental]*
      - : An array of actions to display in the notification, for which the default is an empty array.
        Each element in the array can be an object with the following members:
        - `action`
          - : A string that uniquely identifies this particular action within the array of actions.

            When an action button without a `navigate` URL is clicked, you can determine which button was selected by checking `event.action` inside your [notificationclick](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/notificationclick_event) event listener.

        - `title`
          - : A string containing action text to be shown to the user.
        - `icon` *[optional]*
          - : A string containing the URL of an icon to display with the action.
        - `navigate` *[optional]* *[experimental]*
          - : A string containing a URL to navigate to when the user activates this action.
            When set, the user agent navigates to this URL instead of firing the [notificationclick](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/notificationclick_event) event
            See [Notification.navigate](Web-API-Notification-navigate--5d1f9a548e.md) for more information.

    - `badge` *[optional]* *[experimental]*
      - : A string containing the URL of a small icon representing the web application itself.
        The badge is used by the platform when there is not enough space to display the full notification — for example, in a status bar.
        It should have less visual priority than the `icon` and `image` options.
        On Android, the badge should accommodate up to 4x display resolution (about 96×96px), and the image will be automatically masked to a monochrome silhouette.
    - `body` *[optional]*
      - : A string representing the body text of the notification, which is displayed below the title.
        The default is the empty string.
    - `data` *[optional]* *[experimental]*
      - : Arbitrary data that you want associated with the notification.
        This can be of any [structured-clonable](Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md) data type.
        The default is `null`.
    - `dir` *[optional]*
      - : The direction in which to display the notification.
        It defaults to `auto`, which just adopts the browser's language setting behavior, but you can override that behavior by setting values of `ltr` and `rtl` (although most browsers seem to ignore these settings.)
    - `icon` *[optional]*
      - : A string containing the URL of a small image that reinforces the notification — for example, an app logo or a photo of the message sender.
        It is displayed alongside the notification title and body.
    - `image` *[optional]* *[experimental]*
      - : A string containing the URL of a large image displayed as part of the notification's content body — for example, a news photo or product thumbnail.
        It has the highest visual priority of the three image options (`image`, `icon`, `badge`).
    - `lang` *[optional]*
      - : The notification's language, as specified using a string representing a [BCP 47 language tag](https://developer.mozilla.org/en-US/docs/Glossary/BCP%2047%20language%20tag).
        The default is the empty string.
    - `navigate` *[optional]* *[experimental]*
      - : A string containing a URL to navigate to when the user activates the notification.
        When set, the user agent navigates to this URL instead of firing the [notificationclick](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/notificationclick_event) event.
        The value is parsed relative to the base URL of the service worker.
        See [Notification.navigate](Web-API-Notification-navigate--5d1f9a548e.md) for more information.
    - `renotify` *[optional]* *[experimental]*
      - : A boolean value specifying whether the user should be notified after a new notification replaces an old one.
        The default is `false`, which means they won't be notified.
        If `true`, then `tag` also must be set.
    - `requireInteraction` *[optional]* *[experimental]*
      - : Indicates that a notification should remain active until the user clicks or dismisses it, rather than closing automatically.
        The default value is `false`.
    - `silent` *[optional]*
      - : A boolean value specifying whether the notification is silent (no sounds or vibrations issued), regardless of the device settings.
        The default, `null`, means to respect device defaults.
        If `true`, then `vibrate` must not be present.
    - `tag` *[optional]*
      - : A string representing an identifying tag for the notification.
        The default is the empty string.
    - `timestamp` *[optional]*
      - : A timestamp, given as [Unix time](https://developer.mozilla.org/en-US/docs/Glossary/Unix%20time) in milliseconds, representing the time associated with the notification.
        This could be in the past when a notification is used for a message that couldn't immediately be delivered because the device was offline, or in the future for a meeting that is about to start.
    - `vibrate` *[optional]* *[experimental]*
      - : A [vibration pattern](Web-API-Vibration_API--bc7fcaa7d1.md) for the device's vibration hardware to emit with the notification.
        If specified, `silent` must not be `true`.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to `undefined`.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if:
    - The current service worker's state is not `activating` or `activated`.
    - The user has explicitly denied the browser's permission request to use the API.
    - The `silent` option is `true` and the `vibrate` option is specified.
    - The `renotify` option is `true` but the `tag` option is empty.
- `DataCloneError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if serializing the `data` option failed for some reason.

## Examples

### Basic usage

This example shows a function running in a service worker that displays a notification after first requesting, and being granted, permission.
Code to actually call the function is not shown.

```js
navigator.serviceWorker.register("sw.js");

async function showNotification() {
  const result = await Notification.requestPermission();

  if (result === "granted") {
    const registration = await navigator.serviceWorker.ready;

    registration.showNotification("Vibration Sample", {
      body: "Buzz! Buzz!",
      icon: "../images/touch/chrome-touch-icon-192x192.png",
      vibrate: [200, 100, 200, 100, 200, 100, 200],
      tag: "vibration-sample",
    });
  }
}
```

The following code shows how you might listen to the [notificationclick](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/notificationclick_event) event in order to handle user interaction with this particular notification.

```js
self.addEventListener("notificationclick", (event) => {
  const notification = event.notification;

  // Close notification if we don't need it any more.
  notification.close();

  // Process our particular notification
  if (notification.tag === "vibration-sample") {
    // Use event.waitUntil to keep the service worker alive until the promise resolves
    event
      .waitUntil
      // Code to handle the particular event.
      ();
  }
});
```

You can also retrieve details of the [Notification](Web-API-Notification--31b1e1b100.md)s that have been fired from the current service worker using [ServiceWorkerRegistration.getNotifications()](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/getNotifications).

### Notifications with different images

This example sets different placeholder images for the `badge`, `icon`, and `image` options: an app symbol, a sender's portrait, and a landscape photo, respectively. Replace the URLs with paths to your own images. It assumes that a service worker is already registered and notification permission has been granted.

```js
const registration = await navigator.serviceWorker.ready;

await registration.showNotification("New photo from Alex", {
  body: "Alex shared a photo from today's hike.",
  badge: "/images/app-badge.png",
  icon: "/images/alex-avatar.png",
  image: "/images/hiking-photo.png",
});
```

The following schematic shows how these images might appear on a desktop, a mobile home screen, and a mobile banner: the `badge` in a status bar, the `icon` alongside the title and body, and the `image` inside the expanded notification. The actual layout and which images are displayed depend on the browser and operating system.

[Source image: Three device frames showing a desktop notification with a portrait icon and landscape image, a mobile home screen with a monochrome app badge in the status bar, and an expanded mobile banner with the portrait icon and landscape image.](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/showNotification/notification-images.svg)

### Notifications with actions and action handlers

This example shows how you might display a persistent notification, which might be triggered by a push message when an email is received, for example.

The code to generate the notification includes two `actions` that will be displayed on the notification: one to reply to the message, and the other to dismiss the notification.
Each action includes a `title`, which is usually rendered as button text on the notification, and an `action`, which is used to identify the action that was selected if a user interacts with the notification.

```js
registration.showNotification("New Message", {
  body: "You've got mail.",
  icon: "/images/icon.png",
  actions: [
    { action: "reply", title: "Reply" },
    { action: "dismiss", title: "Dismiss" },
  ],
});
```

The following code shows how you can listen for `notificationclick` events from the notification, and then use the value of the `event.action` property to determine which action was selected.
Note that if the user clicks the notification body instead of an action button, `event.action` will be an empty string.

```js
self.addEventListener("notificationclick", (event) => {
  event.notification.close();

  if (event.action === "reply") {
    // handle reply
  } else if (event.action === "dismiss") {
    // handle dismiss
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/showNotification)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/showNotification)
