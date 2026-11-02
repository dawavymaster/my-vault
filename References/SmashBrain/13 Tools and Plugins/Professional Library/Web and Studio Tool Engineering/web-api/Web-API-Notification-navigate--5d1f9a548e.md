---
title: 'MDN — Notification: navigate property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Notification/navigate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d72abf4ba89d855adf817e33e2f8fb4f56f381feee630a1553d681c5edbe0063
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 199
---

# MDN — Notification: navigate property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Notification](Web-API-Notification--31b1e1b100.md) · [Notification: Notification() constructor](Web-API-Notification-Notification--542cbe57a6.md) · [Using the Notifications API](Web-API-Notifications_API-Using_the_Notifications_API--8d8d1d3558.md) · [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md) · [ServiceWorkerRegistration: showNotification() method](Web-API-ServiceWorkerRegistration-showNotification--c5f2a48993.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Notification/navigate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/notification/navigate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/notification/navigate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Notification.navigate`

## Reference text

*[secure context required]* *[worker availability: see upstream page]*

The **`navigate`** read-only property of the [Notification](Web-API-Notification--31b1e1b100.md) interface contains the URL the user agent will navigate to when the user activates the notification.

This is the resolved value of the URL, if any, that was specified in the `navigate` option of the [Notification()](Web-API-Notification-Notification--542cbe57a6.md) constructor or [ServiceWorkerRegistration.showNotification()](Web-API-ServiceWorkerRegistration-showNotification--c5f2a48993.md).

Normally, activating a non-persistent notification fires the [click](https://developer.mozilla.org/en-US/docs/Web/API/Notification/click_event) event on its [Notification](Web-API-Notification--31b1e1b100.md) object, and activating a persistent notification fires the [notificationclick](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/notificationclick_event) event on the [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md).

When a notification with a navigation URL is activated by the user, the user agent navigates to the specified URL instead of firing either of these events. This allows notifications to direct users to a specific page without requiring an event handler.

## Value

A string containing a [URL](https://developer.mozilla.org/en-US/docs/Glossary/URL), or an empty string if no navigation URL has been set.

## Examples

### Reading the navigate property value

The `navigate` property returns the resolved URL string when a navigation URL has been set, or an empty string otherwise.

```js
const notification = new Notification("New message from Alice", {
  body: "Hey, are you free for lunch?",
  navigate: "/messages/alice",
});

// The property contains the resolved absolute URL
console.log(notification.navigate); // e.g. "https://example.com/messages/alice"

// Without a navigate option, the property is an empty string
const basic = new Notification("Hello!");
console.log(basic.navigate); // ""
```

### Using navigate with a service worker

When using persistent notifications through a service worker, the `navigate` option allows the notification to open a page when activated, without needing to handle the [notificationclick](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/notificationclick_event) event.

```js
// Inside a service worker
self.registration.showNotification("Order shipped!", {
  body: "Your order #1234 has been shipped.",
  navigate: "/orders/1234",
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Notification/navigate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Notification/navigate)

## See also

- [Using the Notifications API](Web-API-Notifications_API-Using_the_Notifications_API--8d8d1d3558.md)
- [Notification()](Web-API-Notification-Notification--542cbe57a6.md) constructor
- [ServiceWorkerRegistration.showNotification()](Web-API-ServiceWorkerRegistration-showNotification--c5f2a48993.md)
