---
title: 'MDN — PaymentMethodChangeEvent: methodDetails property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PaymentMethodChangeEvent/methodDetails
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1fdb779a67400509d502e8a8b31b70192c5091252f46f5b8d27f06cac79f0d57
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 162
---

# MDN — PaymentMethodChangeEvent: methodDetails property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PaymentMethodChangeEvent](Web-API-PaymentMethodChangeEvent--8020ac904b.md) · [PaymentMethodChangeEvent: methodName property](Web-API-PaymentMethodChangeEvent-methodName--8eb69d2587.md) · [PaymentRequest: paymentmethodchange event](Web-API-PaymentRequest-paymentmethodchange_event--8d62c5a582.md) · [PaymentRequestUpdateEvent: updateWith() method](Web-API-PaymentRequestUpdateEvent-updateWith--bef332d1f3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PaymentMethodChangeEvent/methodDetails) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paymentmethodchangeevent/methoddetails/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paymentmethodchangeevent/methoddetails/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PaymentMethodChangeEvent.methodDetails`

## Reference text

*[secure context required]*

The read-only **`methodDetails`** property of the [PaymentMethodChangeEvent](Web-API-PaymentMethodChangeEvent--8020ac904b.md) interface is an object
containing any data the payment handler may provide to describe the change the user
has made to their payment method. The value is `null` if no details
are available.

## Value

An object containing any data needed to describe the changes made to the payment
method. The contents vary depending on the actual payment method chosen, so you will
need to refer to the [methodName](Web-API-PaymentMethodChangeEvent-methodName--8eb69d2587.md)
property first, then interpret the `methodDetails` after that.

The default value is `null`, indicating that no additional details are
available.

## Examples

This example uses the [paymentmethodchange](Web-API-PaymentRequest-paymentmethodchange_event--8d62c5a582.md) event to watch for changes to
the payment method selected for Apple Pay, in order to compute a discount if the user
chooses to use a Visa card as their payment method.

```js
request.onpaymentmethodchange = (ev) => {
  const { type: cardType } = ev.methodDetails;
  const newStuff = {};
  if (ev.methodName === "https://apple.com/apple-pay") {
    switch (cardType) {
      case "visa": {
        // do Apple Pay specific handling for Visa card…
        // methodDetails contains the card information
        const discount = calculateDiscount(ev.methodDetails);
        Object.assign(newStuff, discount);
        break;
      }
    }
  }
  // finally…
  ev.updateWith(newStuff);
};
const response = await request.show();
```

Note that the `methodDetails` property is being used by the `calculateDiscount()` function to compute any payment discount, then [updateWith()](Web-API-PaymentRequestUpdateEvent-updateWith--bef332d1f3.md) is called to update the event with the computed update.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentMethodChangeEvent/methodDetails)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentMethodChangeEvent/methodDetails)
