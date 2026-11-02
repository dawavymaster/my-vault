---
title: 'MDN — PushManager: subscribe() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PushManager/subscribe
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 365fe36d4328ca290d1065e6b123d5b7b9c8447768e2897829f24ddc5aa430d8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 254
---

# MDN — PushManager: subscribe() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PushManager](Web-API-PushManager--b7a9e4b213.md) · [PushSubscription](Web-API-PushSubscription--541e594153.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PushManager/subscribe) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pushmanager/subscribe/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pushmanager/subscribe/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.PushManager.subscribe`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`subscribe()`** method of the [PushManager](Web-API-PushManager--b7a9e4b213.md)
interface subscribes to a push service.

It returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to a [PushSubscription](Web-API-PushSubscription--541e594153.md)
object containing details of a push subscription. A new push subscription is created if
the current service worker does not have an existing subscription.

## Syntax

```js-nolint
subscribe(options)
```

### Parameters

- `options` *[optional]*
  - : An object containing optional configuration parameters. It can have the following
    properties:
    - `userVisibleOnly`
      - : A boolean indicating that the returned push
        subscription will only be used for messages whose effect is made visible to the
        user.
    - `applicationServerKey`
      - : A Base64-encoded string or
        [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) containing an [ECDSA](https://en.wikipedia.org/wiki/Elliptic_Curve_Digital_Signature_Algorithm)
        P-256 public key that the push server will use to authenticate your application
        server. If specified, all messages from your application server must use the [VAPID](https://datatracker.ietf.org/doc/html/rfc8292) authentication scheme, and
        include a JWT signed with the corresponding private key. This key **_IS
        NOT_** the same ECDH key that you use to encrypt the data. For more
        information, see "[Using VAPID with WebPush](https://blog.mozilla.org/services/2016/04/04/using-vapid-with-webpush/)".

    > [!NOTE]
    > This parameter is required in some browsers like
    > Chrome and Edge. They will reject the Promise if `userVisibleOnly` is not set to `true`.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to a [PushSubscription](Web-API-PushSubscription--541e594153.md) object.

## Examples

```js
this.onpush = (event) => {
  console.log(event.data);
  // From here we can write the data to IndexedDB, send it to any open
  // windows, display a notification, etc.
};

navigator.serviceWorker.register("serviceworker.js");

// Use serviceWorker.ready to ensure that you can subscribe for push
navigator.serviceWorker.ready.then((serviceWorkerRegistration) => {
  const options = {
    userVisibleOnly: true,
    applicationServerKey,
  };
  serviceWorkerRegistration.pushManager.subscribe(options).then(
    (pushSubscription) => {
      console.log(pushSubscription.endpoint);
      // The push subscription details needed by the application
      // server are now available, and can be sent to it using,
      // for example, the fetch() API.
    },
    (error) => {
      // During development it often helps to log errors to the
      // console. In a production environment it might make sense to
      // also report information about errors back to the
      // application server.
      console.error(error);
    },
  );
});
```

### Responding to user gestures

`subscribe()` calls should be done in response to a user gesture, such as
clicking a button, for example:

```js
btn.addEventListener("click", () => {
  serviceWorkerRegistration.pushManager
    .subscribe(options)
    .then((pushSubscription) => {
      // handle subscription
    });
});
```

This is not only best practice — you should not be spamming users with notifications
they didn't agree to — but going forward browsers will explicitly disallow notifications
not triggered in response to a user gesture. Firefox is already doing this from version
72, for example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PushManager/subscribe)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PushManager/subscribe)
