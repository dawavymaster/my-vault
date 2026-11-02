---
title: 'MDN — PaymentRequestEvent: respondWith() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent/respondWith
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b00829d79bdfb9c0582f553a19d6b2c9e39a6da1e7ace971347070256f5f8567
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 172
upstream_status:
- experimental
---

# MDN — PaymentRequestEvent: respondWith() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PaymentRequestEvent](Web-API-PaymentRequestEvent--bc4934e060.md) · [Payment processing concepts](Web-API-Payment_Request_API-Concepts--c10e57a245.md) · [Using the Payment Request API](Web-API-Payment_Request_API-Using_the_Payment_Request_API--cbc9932e94.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent/respondWith) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paymentrequestevent/respondwith/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paymentrequestevent/respondwith/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.PaymentRequestEvent.respondWith`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent/respondWith)*[worker availability: see upstream page]*

The **`respondWith()`** method of the [PaymentRequestEvent](Web-API-PaymentRequestEvent--bc4934e060.md) interface prevents the default event handling and allows you to provide a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) for a payment handler response object yourself.

## Syntax

```js-nolint
respondWith(promise)
```

### Parameters

- `promise`
  - : A payment handler response object or a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to one. This object should contain the following properties:
    - `methodName`
      - : The payment method identifier for the payment method that the user selected to fulfill the transaction.
    - `details`
      - : A JSON-serializable object that provides a payment method-specific message used by the merchant to process the transaction and determine a successful fund transfer. See [8.1.2 `details` attribute](https://w3c.github.io/web-based-payment-handler/#details-attribute) for more details.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

The example below is taken from [Open the payment handler window to display the web-based payment app frontend](https://web.dev/articles/orchestrating-payment-transactions#open-payment-handler-window). Read the article to understand the context of the code.

```js
self.addEventListener("paymentrequest", async (e) => {
  // Retain a promise for future resolution
  resolver = new PromiseResolver();

  // Pass a promise that resolves when payment is done.
  e.respondWith(resolver.promise);
  // Open the checkout page.
  try {
    // Open the window and preserve the client
    client = await e.openWindow(checkoutURL);
    if (!client) {
      // Reject if the window fails to open
      throw new Error("Failed to open window");
    }
  } catch (err) {
    // Reject the promise on failure
    resolver.reject(err);
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent/respondWith)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestEvent/respondWith)

## See also

- [Web-based payment apps overview](https://web.dev/articles/web-based-payment-apps-overview)
- [Setting up a payment method](https://web.dev/articles/setting-up-a-payment-method)
- [Life of a payment transaction](https://web.dev/articles/life-of-a-payment-transaction)
- [Using the Payment Request API](Web-API-Payment_Request_API-Using_the_Payment_Request_API--cbc9932e94.md)
- [Payment processing concepts](Web-API-Payment_Request_API-Concepts--c10e57a245.md)
