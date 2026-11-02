---
title: 'MDN — PaymentMethodChangeEvent: PaymentMethodChangeEvent() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PaymentMethodChangeEvent/PaymentMethodChangeEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c802633db11fc854ac0e7860556802fc735bd833fded5c084b3c85bb9f7c1641
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 197
---

# MDN — PaymentMethodChangeEvent: PaymentMethodChangeEvent() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PaymentMethodChangeEvent](Web-API-PaymentMethodChangeEvent--8020ac904b.md) · [PaymentRequest: paymentmethodchange event](Web-API-PaymentRequest-paymentmethodchange_event--8d62c5a582.md) · [Payment Request API](Web-API-Payment_Request_API--129b808d4e.md) · [Payment processing concepts](Web-API-Payment_Request_API-Concepts--c10e57a245.md) · [Using the Payment Request API](Web-API-Payment_Request_API-Using_the_Payment_Request_API--cbc9932e94.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PaymentMethodChangeEvent/PaymentMethodChangeEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paymentmethodchangeevent/paymentmethodchangeevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paymentmethodchangeevent/paymentmethodchangeevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.PaymentMethodChangeEvent.PaymentMethodChangeEvent`

## Reference text

*[secure context required]*

The **`PaymentMethodChangeEvent()`**
constructor creates a new [PaymentMethodChangeEvent](Web-API-PaymentMethodChangeEvent--8020ac904b.md) object providing
details about a [paymentmethodchange](Web-API-PaymentRequest-paymentmethodchange_event--8d62c5a582.md) event.

## Syntax

```js-nolint
new PaymentMethodChangeEvent(type)
new PaymentMethodChangeEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers set it to `paymentmethodchange`.
- `options` *[optional]*
  - : An object that, _in addition of the properties defined in [Event()](https://developer.mozilla.org/en-US/docs/Web/API/Event/Event)_,
    can have the following properties:
    - `methodName` *[optional]*
      - : A string containing the payment method identifier for the
        payment handler being used. This is an empty string by default.
    - `methodDetails` *[optional]*
      - : An object providing payment method-specific information describing the changes
        made to the payment, or `null` if there is no additional information
        available or required. This is `null` by default.

### Return value

A new [PaymentMethodChangeEvent](Web-API-PaymentMethodChangeEvent--8020ac904b.md) object describing a change to
the options specified for the payment method given in the `methodName`
property.

The type of the `methodDetails` property depends on the payment method. For
example, if `methodName` is `https://example.com/pay`, indicating that the
Example Pay payment method is being used for validation, the shape of `methodDetails`
is defined by the payment method.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentMethodChangeEvent/PaymentMethodChangeEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentMethodChangeEvent/PaymentMethodChangeEvent)

## See also

- [Payment Request API](Web-API-Payment_Request_API--129b808d4e.md)
- [Using the Payment Request API](Web-API-Payment_Request_API-Using_the_Payment_Request_API--cbc9932e94.md)
- [Payment processing concepts](Web-API-Payment_Request_API-Concepts--c10e57a245.md)
