---
title: MDN — Push API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Push_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8f3863497aba50b5f6a20c13d11f1d0c42f95ce026e95fc9ff31ead385ae9691
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 571
---

# MDN — Push API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PushManager](Web-API-PushManager--b7a9e4b213.md) · [PushManager: subscribe() method](Web-API-PushManager-subscribe--147aa5e11d.md) · [PushSubscription](Web-API-PushSubscription--541e594153.md) · [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) · [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md) · [ServiceWorkerGlobalScope: pushsubscriptionchange event](Web-API-ServiceWorkerGlobalScope-pushsubscriptionchange_event--cc0f28837e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Push_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/push_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/push_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.PushEvent', 'api.PushMessageData']`

## Reference text

[MDN DefaultAPISidebar — Push API](https://developer.mozilla.org/en-US/docs/Web/API/Push_API)*[worker availability: see upstream page]*

The **Push API** gives web applications the ability to receive messages pushed to them from a server, whether or not the web app is in the foreground, or even currently loaded, on a user agent. This lets developers deliver asynchronous notifications and updates to users that opt in, resulting in better engagement with timely new content.

## Push concepts and usage

> [!WARNING]
> When implementing PushManager subscriptions, it is vitally important that you protect against CSRF/XSRF issues in your app. See the following articles for more information:
>
> - [Cross-Site Request Forgery (CSRF) Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html)
> - [Preventing CSRF and XSRF Attacks](https://blog.codinghorror.com/preventing-csrf-and-xsrf-attacks/)

For an app to receive push messages, it has to have an active [service worker](Web-API-Service_Worker_API--dd1581f80f.md). When the service worker is active, it can subscribe to push notifications, using [PushManager.subscribe()](Web-API-PushManager-subscribe--147aa5e11d.md).

The resulting [PushSubscription](Web-API-PushSubscription--541e594153.md) includes all the information that the application needs to send a push message: an endpoint and the encryption key needed for sending data.

The service worker will be started as necessary to handle incoming push messages, which are delivered to the [onpush](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/push_event) event handler. This allows apps to react to push messages being received, for example, by displaying a notification (using [ServiceWorkerRegistration.showNotification()](Web-API-ServiceWorkerRegistration-showNotification--c5f2a48993.md).)

Each subscription is unique to a service worker. The endpoint for the subscription is a unique [capability URL](https://w3ctag.github.io/capability-urls/): knowledge of the endpoint is all that is necessary to send a message to your application. The endpoint URL therefore needs to be kept secret, or other applications might be able to send push messages to your application.

Activating a service worker to deliver a push message can result in increased resource usage, particularly of the battery. Different browsers have different schemes for handling this, there is currently no standard mechanism. Firefox allows a limited number (quota) of push messages to be sent to an application, although Push messages that generate notifications are exempt from this limit. The limit is refreshed each time the site is visited. In Chrome there are no limits.

## Interfaces

- [PushEvent](https://developer.mozilla.org/en-US/docs/Web/API/PushEvent)
  - : Represents a push action, sent to the [global scope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md) of a [ServiceWorker](Web-API-ServiceWorker--f41532192a.md). It contains information sent from an application to a [PushSubscription](Web-API-PushSubscription--541e594153.md).
- [PushManager](Web-API-PushManager--b7a9e4b213.md)
  - : Provides a way to receive notifications from third-party servers, as well as request URLs for push notifications.
- [PushMessageData](https://developer.mozilla.org/en-US/docs/Web/API/PushMessageData)
  - : Provides access to push data sent by a server, and includes methods to manipulate the received data.
- [PushSubscription](Web-API-PushSubscription--541e594153.md)
  - : Provides a subscription's URL endpoint, and allows unsubscribing from a push service.
- [PushSubscriptionOptions](https://developer.mozilla.org/en-US/docs/Web/API/PushSubscriptionOptions)
  - : Represents the options associated with the push subscription.

## Service worker additions

The following additions to the [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md) have been specified in the Push API spec to provide an entry point for using Push messages. They also monitor and respond to push and subscription change events.

- [ServiceWorkerRegistration.pushManager](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/pushManager) *[read-only]*
  - : Returns a reference to the [PushManager](Web-API-PushManager--b7a9e4b213.md) interface for managing push subscriptions including subscribing, getting an active subscription, and accessing push permission status. This is the entry point into using Push messaging.
- [onpush](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/push_event)
  - : An event handler fired whenever a [push](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/push_event) event occurs; that is, whenever a server push message is received.
- [onpushsubscriptionchange](Web-API-ServiceWorkerGlobalScope-pushsubscriptionchange_event--cc0f28837e.md)
  - : An event handler fired whenever a [pushsubscriptionchange](Web-API-ServiceWorkerGlobalScope-pushsubscriptionchange_event--cc0f28837e.md) event occurs; for example, when a push subscription has been invalidated, or is about to be invalidated (e.g., when a push service sets an expiration time.)

## Examples

Mozilla's [ServiceWorker Cookbook](https://github.com/mdn/serviceworker-cookbook) contains many useful Push examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Push_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Push_API)

## See also

- [Sending VAPID identified WebPush Notifications via Mozilla's Push Service](https://blog.mozilla.org/services/2016/08/23/sending-vapid-identified-webpush-notifications-via-mozillas-push-service/)
- [Push notifications overview](https://web.dev/articles/push-notifications-overview)
- [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md)
