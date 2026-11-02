---
title: MDN — PushManager
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PushManager
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fa876e1994c55135580584c84b6d2707200fc5c3aa04cf0a21de0e2edcf33235
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 236
---

# MDN — PushManager

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PushManager: permissionState() method](Web-API-PushManager-permissionState--46b9448747.md) · [PushManager: subscribe() method](Web-API-PushManager-subscribe--147aa5e11d.md) · [PushManager: supportedContentEncodings static property](Web-API-PushManager-supportedContentEncodings_static--d58e6231a9.md) · [PushSubscription](Web-API-PushSubscription--541e594153.md) · [Push API](Web-API-Push_API--6c4c9c2f0d.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PushManager) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pushmanager/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pushmanager/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PushManager`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`PushManager`** interface of the [Push API](Web-API-Push_API--6c4c9c2f0d.md) provides a way to receive notifications from third-party servers as well as request URLs for push notifications.

This interface is accessed via the [ServiceWorkerRegistration.pushManager](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/pushManager) property.

## Static properties

- [`PushManager.supportedContentEncodings`](Web-API-PushManager-supportedContentEncodings_static--d58e6231a9.md) *[read-only]*
  - : Returns an array of supported content codings that can be used to encrypt the payload of a push message.

## Instance methods

- [PushManager.getSubscription()](https://developer.mozilla.org/en-US/docs/Web/API/PushManager/getSubscription)
  - : Retrieves an existing push subscription. It returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to a [PushSubscription](Web-API-PushSubscription--541e594153.md) object containing details of an existing subscription. If no existing subscription exists, this resolves to a `null` value.
- [PushManager.permissionState()](Web-API-PushManager-permissionState--46b9448747.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to the permission state of the current `PushManager`, which will be one of `'granted'`, `'denied'`, or `'prompt'`.
- [PushManager.subscribe()](Web-API-PushManager-subscribe--147aa5e11d.md)
  - : Subscribes to a push service. It returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to a [PushSubscription](Web-API-PushSubscription--541e594153.md) object containing details of a push subscription. A new push subscription is created if the current service worker does not have an existing subscription.

### Deprecated methods

- [PushManager.hasPermission()](https://developer.mozilla.org/en-US/docs/Web/API/PushManager/hasPermission) *[deprecated]* [Upstream template: non-standard_inline]
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to the `PushPermissionStatus` of the requesting webapp, which will be one of `granted`, `denied`, or `default`. Replaced by [PushManager.permissionState()](Web-API-PushManager-permissionState--46b9448747.md).
- [PushManager.register()](https://developer.mozilla.org/en-US/docs/Web/API/PushManager/register) *[deprecated]* [Upstream template: non-standard_inline]
  - : Subscribes to a push subscription. Replaced by [PushManager.subscribe()](Web-API-PushManager-subscribe--147aa5e11d.md).
- [PushManager.registrations()](https://developer.mozilla.org/en-US/docs/Web/API/PushManager/registrations) *[deprecated]* [Upstream template: non-standard_inline]
  - : Retrieves existing push subscriptions. Replaced by [PushManager.getSubscription()](https://developer.mozilla.org/en-US/docs/Web/API/PushManager/getSubscription).
- [PushManager.unregister()](https://developer.mozilla.org/en-US/docs/Web/API/PushManager/unregister) *[deprecated]* [Upstream template: non-standard_inline]
  - : Unregisters and deletes a specified subscription endpoint. In the updated API, a subscription is unregistered by calling the [PushSubscription.unsubscribe()](https://developer.mozilla.org/en-US/docs/Web/API/PushSubscription/unsubscribe) method.

## Example

```js
this.onpush = (event) => {
  console.log(event.data);
  // From here we can write the data to IndexedDB, send it to any open
  // windows, display a notification, etc.
};

navigator.serviceWorker
  .register("serviceworker.js")
  .then((serviceWorkerRegistration) => {
    serviceWorkerRegistration.pushManager.subscribe().then(
      (pushSubscription) => {
        console.log(pushSubscription.endpoint);
        // The push subscription details needed by the application
        // server are now available, and can be sent to it using,
        // for example, the fetch() API.
      },
      (error) => {
        console.error(error);
      },
    );
  });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PushManager)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PushManager)

## See also

- [Push API](Web-API-Push_API--6c4c9c2f0d.md)
- [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md)
