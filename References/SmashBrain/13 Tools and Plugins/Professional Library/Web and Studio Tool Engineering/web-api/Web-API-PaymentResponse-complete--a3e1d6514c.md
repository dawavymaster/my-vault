---
title: 'MDN — PaymentResponse: complete() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PaymentResponse/complete
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 63bcbb8fd3b44c5733c929247ea28d9cb7e39a79187f48ee0492937a9cf13fd8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 315
---

# MDN — PaymentResponse: complete() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md) · [PaymentRequest](Web-API-PaymentRequest--9879c1710d.md) · [PaymentRequest: show() method](Web-API-PaymentRequest-show--10288ff0d5.md) · [Payment Request API](Web-API-Payment_Request_API--129b808d4e.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PaymentResponse/complete) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paymentresponse/complete/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paymentresponse/complete/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.PaymentResponse.complete`

## Reference text

*[secure context required]*

The [PaymentRequest](Web-API-PaymentRequest--9879c1710d.md) method
**`complete()`** of the [Payment Request API](Web-API-Payment_Request_API--129b808d4e.md) notifies the
[user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) that the user interaction is over, and causes any remaining
user interface to be closed.

This method must be called after the user accepts
the payment request and the [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) returned by the
[PaymentRequest.show()](Web-API-PaymentRequest-show--10288ff0d5.md) method is resolved.

## Syntax

```js-nolint
complete()
complete(result)
```

### Parameters

- `result` *[optional]*
  - : A string indicating the state of the payment operation upon
    completion. It must be one of the following:
    - `success`
      - : The payment was successfully processed. The user agent may or may not present
        some form of "payment successful" indication to the user.
    - `fail`
      - : The payment was not successfully processed. The failure may or may not be
        announced to the user by the user agent, depending on its design.
    - `unknown`
      - : The success or failure status of the transaction is unknown or irrelevant, and
        the user agent should not present any notification, even if it normally would.
        _This is the default value._

    > [!NOTE]
    > In older versions of the specification, an empty string,
    > `""`, was used instead of `unknown` to indicate a completion
    > without a known result state. See the [Browser compatibility](#browser_compatibility) section
    > below for details.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves with no input value once the payment interface
has been fully closed. If an error occurs, the promise instead rejects, returning one of
the exceptions listed below.

### Exceptions

- `AbortError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if the document in which the payment request is taking place became inactive while the
    user interface was shown.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if the payment has already completed, or `complete()` was called while a
    request to retry the payment is pending. You can't treat a payment as complete after
    requesting that the payment be tried again.

## Examples

The following example sends payment information to a secure server using the [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md). It
calls `complete()` with an answer appropriate to the status in the response.

```js
// Initialization of PaymentRequest arguments are excerpted for the
//   sake of brevity.
const payment = new PaymentRequest(supportedInstruments, details, options);

payment
  .show()
  .then((paymentResponse) => {
    const fetchOptions = {
      method: "POST",
      credentials: include,
      body: JSON.stringify(paymentResponse),
    };
    const serverPaymentRequest = new Request("secure/payment/endpoint");
    fetch(serverPaymentRequest, fetchOptions)
      .then((response) => {
        if (response.status < 400) {
          paymentResponse.complete("success");
        } else {
          paymentResponse.complete("fail");
        }
      })
      .catch((reason) => {
        paymentResponse.complete("fail");
      });
  })
  .catch((err) => {
    console.error("Uh oh, something bad happened", err.message);
  });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentResponse/complete)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentResponse/complete)
