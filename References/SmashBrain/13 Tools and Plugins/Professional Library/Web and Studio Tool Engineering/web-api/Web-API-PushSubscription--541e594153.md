---
title: MDN — PushSubscription
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PushSubscription
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 92dc99a8834ce3ae035b21815e962fe2ae2c4e0def97f5e6e953f335d53d7aaa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 471
---

# MDN — PushSubscription

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [PushManager: subscribe() method](Web-API-PushManager-subscribe--147aa5e11d.md) · [Push API](Web-API-Push_API--6c4c9c2f0d.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) · [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PushSubscription) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pushsubscription/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/pushsubscription/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PushSubscription`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The `PushSubscription` interface of the [Push API](Web-API-Push_API--6c4c9c2f0d.md) provides a subscription's URL endpoint along with the public key and secrets that should be used for encrypting push messages to this subscription.
This information must be passed to the application server, using any desired application-specific method.

The interface also provides information about when the subscription will expire, and a method to unsubscribe from the subscription.

## Instance properties

- [PushSubscription.endpoint](https://developer.mozilla.org/en-US/docs/Web/API/PushSubscription/endpoint) *[read-only]*
  - : A string containing the endpoint associated with the push subscription.
- [PushSubscription.expirationTime](https://developer.mozilla.org/en-US/docs/Web/API/PushSubscription/expirationTime) *[read-only]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) of the subscription expiration time associated with the push subscription, if there is one, or null otherwise.
- [PushSubscription.options](https://developer.mozilla.org/en-US/docs/Web/API/PushSubscription/options) *[read-only]*
  - : An object containing the options used to create the subscription.
- [PushSubscription.subscriptionId](https://developer.mozilla.org/en-US/docs/Web/API/PushSubscription/subscriptionId) *[deprecated]* *[read-only]* [Upstream template: non-standard_inline]
  - : A string containing the subscription ID associated with the push subscription.

## Instance methods

- [PushSubscription.getKey()](https://developer.mozilla.org/en-US/docs/Web/API/PushSubscription/getKey)
  - : Returns an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) which contains the client's public key, which can then be sent to a server and used in encrypting push message data.
- [PushSubscription.toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/PushSubscription/toJSON)
  - : Returns a JSON-serializable plain object representing the `PushSubscription` object. Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).
- [PushSubscription.unsubscribe()](https://developer.mozilla.org/en-US/docs/Web/API/PushSubscription/unsubscribe)
  - : Starts the asynchronous process of unsubscribing from the push service, returning a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to a boolean value when the current subscription is successfully unregistered.

## Description

Each browser uses a particular push service.
A service worker can use [PushManager.subscribe()](Web-API-PushManager-subscribe--147aa5e11d.md) to subscribe to the supported service, and use the returned `PushSubscription` to discover the endpoint where push messages should be sent.

The `PushSubscription` is also used to get the public key and secret that the application server must use to encrypt the messages that it sends to the push service.
Note that the private keys used to decrypt push messages are not shared by the browser, and are used to decrypt messages before they are passed to the service worker.
This ensures that push messages remain private as they pass through the push server infrastructure.

The service worker doesn't need to know anything about the endpoints or encryption, other than to pass the relevant information onto the application server.
Any mechanism may be used to share the information with the application server.

## Example

### Sending coding information to the server

The [`p256dh`](https://developer.mozilla.org/en-US/docs/Web/API/PushSubscription/getKey#p256dh) public key and [`auth`](https://developer.mozilla.org/en-US/docs/Web/API/PushSubscription/getKey#auth) secret used for encrypting the message are provided to the service worker via its push subscription, using the [PushSubscription.getKey()](https://developer.mozilla.org/en-US/docs/Web/API/PushSubscription/getKey) method, along with the target endpoint for sending push messages in [PushSubscription.endpoint](https://developer.mozilla.org/en-US/docs/Web/API/PushSubscription/endpoint).
The coding that should be used for encryption is provided by the [PushManager.supportedContentEncodings](https://developer.mozilla.org/en-US/docs/Web/API/PushManager/supportedContentEncodings) static property.

This example shows how you might put the needed information from `PushSubscription` and `supportedContentEncodings` into a JSON object, serialize it using [`JSON.stringify()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md), and post the result to the application server.

```js
// Get a PushSubscription object
const pushSubscription =
  await serviceWorkerRegistration.pushManager.subscribe();

// Create an object containing the information needed by the app server
const subscriptionObject = {
  endpoint: pushSubscription.endpoint,
  keys: {
    p256dh: pushSubscription.getKey("p256dh"),
    auth: pushSubscription.getKey("auth"),
  },
  encoding: PushManager.supportedContentEncodings,
  /* other app-specific data, such as user identity */
};

// Stringify the object and post to the app server
fetch("https://example.com/push/", {
  method: "post",
  body: JSON.stringify(subscriptionObject),
});
```

### Unsubscribing from a push manager

```js
navigator.serviceWorker.ready
  .then((reg) => reg.pushManager.getSubscription())
  .then((subscription) => subscription.unsubscribe())
  .then((successful) => {
    // You've successfully unsubscribed
  })
  .catch((e) => {
    // Unsubscribing failed
  });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PushSubscription)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PushSubscription)

## See also

- [Push API](Web-API-Push_API--6c4c9c2f0d.md)
- [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md)
