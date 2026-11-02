---
title: MDN — Display a badge on the app icon
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/How_to/Display_badge_on_app_icon
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f5b1006c91ece24bc2a4f54a2e8f36c254f6117520a56b38a3958123dab881f5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1113
---

# MDN — Display a badge on the app icon

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Background Synchronization API](../web-api/Web-API-Background_Synchronization_API--84a713646e.md) · [Badging API](../web-api/Web-API-Badging_API--3ff6adefa3.md) · [Using the Notifications API](../web-api/Web-API-Notifications_API-Using_the_Notifications_API--8d8d1d3558.md) · [Permissions API](../web-api/Web-API-Permissions_API--f6a5cf408a.md) · [Push API](../web-api/Web-API-Push_API--6c4c9c2f0d.md) · [ServiceWorkerRegistration: showNotification() method](../web-api/Web-API-ServiceWorkerRegistration-showNotification--c5f2a48993.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/How_to/Display_badge_on_app_icon) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/how_to/display_badge_on_app_icon/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/how_to/display_badge_on_app_icon/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `how-to`

## Reference text

Applications native to mobile and desktop operating systems can display badges on top of their app icons to inform users that new content is available. For example, an email client application can display the total number of unread messages in a badge and update this number even if the app is not running.

Here is an example showing the Mail application on an iOS device with a badge in its top right corner:

[Source image: The dock area on an iPhone home screen, showing a badge on the Mail app icon](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/How_to/Display_badge_on_app_icon/mail-badge-ios.png)

[Progressive Web Apps](Web-Progressive_web_apps--84dda2bff7.md) (PWAs) can display and update badges on their app icons too.

Displaying and updating a badge is done by using the [Badging API](../web-api/Web-API-Badging_API--3ff6adefa3.md). You can call this API from the app's [service worker](../web-api/Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md), to display or update the badge even when the app is not running.

## Support for badges

App badges are only supported when a PWA is installed on its host operating system. Badges appear on the app icon which only exists after the app has been installed.

> [!NOTE]
> This article focuses on the [Navigator.setAppBadge()](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/setAppBadge) and [Navigator.clearAppBadge()](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/clearAppBadge) methods from the Badging API and ignores the `Navigator.setClientBadge` and `Navigator.clearClientBadge`. Although these methods are defined in the [Badging API specification](https://w3c.github.io/badging/) too, they are for displaying badges on documents, not on application icons.

### Desktop support

On desktop operating systems, badges are only supported on Windows and macOS, and only when the PWA is installed from Chrome or Edge. While the Badging API is supported on Chromium-based browsers on Linux, badges are not displayed on this operating system.

Safari and Firefox on desktop do not support the Badging API and do not support installing PWAs.

### Mobile support

Badges are supported in Safari on iOS and iPadOS, starting with iPadOS 16.4. The badging API is not supported on Chromium-based browsers running on Android. Instead, Android automatically shows a badge on the PWA's app icon when there is an unread notification, just as it does for Android apps.

## Badge best practices

Before learning how to use badges, consider these best practices to ensure your app uses badges in the most effective and useful way for your users.

### Check for support

To ensure the Badging API is [supported](#support_for_badges) in the user's browser and operating system, to prevent throwing a JavaScript error, check for support before using the API:

```js
if (navigator.setAppBadge) {
  // The API is supported, use it.
} else {
  // The API is not supported, don't use it.
}
```

Do not rely solely on badges to inform users about the availability of new content. Browsers that support the Badging API may be installed on operating systems that do not support displaying a badge. For example, while Chrome supports the Badging API, badges will not appear on installed application icons on Linux.

### Request notification permissions for iOS and/or iPadOS

While notification badges are supported on iOS and iPadOS, badges will not appear until the application is granted notification permissions. To request notification permissions, call the [`Notification.requestPermission()`](../web-api/Web-API-Notifications_API-Using_the_Notifications_API--8d8d1d3558.md) method:

```js
Notification.requestPermission().then((result) => {
  console.log(result);
});
```

Optionally, you can check if a user has previously granted notification permissions using the [Permissions API](../web-api/Web-API-Permissions_API--f6a5cf408a.md).

### Use badges sparingly

Like notifications, badges can be a very effective way to re-engage users with your app when used sparingly. Make sure to use badges to only signal new content that's important for your users to know about.

### Update badges in real-time

Make sure to update your application badge in real-time. This means updating the badge count to reflect how many new items are actually left for the user to consume, and clearing the app badge when there are no new items.

For example, if an email client app receives new messages in the background, it should update its badge to display the right number of unread messages in the inbox, potentially filtering out messages from other folders such as a spam folder. It's possible to [update badges in the background](#updating_the_badge_in_the_background) by using the `navigator.setAppBadge()` method from a service worker.

Once the user launches the app and starts reading messages, the email client app should update its badge accordingly by calling `navigator.setAppBadge()` with the new unread messages count, or by calling `navigator.clearAppBadge()` when there are no unread messages.

### Highlight new content in the app

When your app receives new content and adds a badge on the app icon, make sure to highlight that new content for users when they launch the app.

For example, if an email client app displays the unread messages count on the app icon badge, then those messages should be bolded or highlighted in some way when the app is opened.

## Displaying and updating the badge

To display a badge on your PWA's app icon that shows a number of unread messages, use the [Navigator.setAppBadge()](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/setAppBadge) method:

```js
// Check for support first.
if (navigator.setAppBadge) {
  // Display the number of unread messages.
  navigator.setAppBadge(numberOfUnreadMessages);
}
```

You can also display an empty badge using the same method by omitting the count parameter, or setting it to `0`:

```js
// Check for support first.
if (navigator.setAppBadge) {
  // Just display the badge, with no number in it.
  navigator.setAppBadge();
}
```

To remove the badge on the app icon, use the [Navigator.clearAppBadge()](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/clearAppBadge) method:

```js
// Check for support first.
if (navigator.clearAppBadge) {
  // Remove the badge on the app icon.
  navigator.clearAppBadge();
}
```

## Updating the badge in the background

Badges can be useful to re-engage users with your app when they're not already using the app. This means that your app must be able to update its badge even when it's not running.

PWAs can use the following mechanisms to update in the background and display, update, or hide their badges:

- [Push API](../web-api/Web-API-Push_API--6c4c9c2f0d.md)
  - : PWAs can use this API to receive messages from a server even when the app is not running. Most browsers require a notification to be displayed whenever a push message is received. This is fine for some use cases (for example, showing a notification when updating the badge), but makes it impossible to subtly update the badge without displaying a notification. In addition, users must grant your site notification permission in order to receive push messages.
    For more information, see the [ServiceWorkerRegistration: showNotification() method](../web-api/Web-API-ServiceWorkerRegistration-showNotification--c5f2a48993.md).
- [Background Synchronization API](../web-api/Web-API-Background_Synchronization_API--84a713646e.md)
  - : PWAs can use this API to run code in the background when a stable network connection is detected.
- [Web Periodic Background Synchronization API](../web-api/Web-API-Web_Periodic_Background_Synchronization_API--cad0544066.md)
  - : PWAs can use this API to run code in the background at periodic intervals of time.

Here is a service worker code example showing how to listen to a server's Push messages and update the app badge to reflect an unread messages count:

```js
// Listen to "push" events in the service worker.
self.addEventListener("push", (event) => {
  // Extract the unread count from the push message data.
  const message = event.data.json();
  const unreadCount = message.unreadCount;

  // Set or clear the badge.
  if (navigator.setAppBadge) {
    if (unreadCount && unreadCount > 0) {
      navigator.setAppBadge(unreadCount);
    } else {
      navigator.clearAppBadge();
    }
  }
  // It's obligatory to show the notification to the user.
  self.registration.showNotification(`${unreadCount} unread messages`);
});
```

## See also

- [How to create an app badge](https://web.dev/articles/web-apps/badges)
- [Badging for app icons](https://developer.chrome.com/docs/capabilities/web-apis/badging-api)
- [Re-engage users with badges, notifications, and push messages](https://learn.microsoft.com/en-us/microsoft-edge/progressive-web-apps/how-to/notifications-badges)
- [Codelab: Build a push notification server](https://web.dev/articles/push-notifications-server-codelab)
