---
title: 'MDN — PaymentRequestUpdateEvent: updateWith() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestUpdateEvent/updateWith
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: da8c4fef9fe06add44deef8c985f6eea99107e56dd4bf9745ff98a7446d1cdaa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 433
---

# MDN — PaymentRequestUpdateEvent: updateWith() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PaymentRequest](Web-API-PaymentRequest--9879c1710d.md) · [PaymentRequestEvent: modifiers property](Web-API-PaymentRequestEvent-modifiers--1d45e2ac84.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestUpdateEvent/updateWith) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paymentrequestupdateevent/updatewith/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paymentrequestupdateevent/updatewith/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.PaymentRequestUpdateEvent.updateWith`

## Reference text

*[secure context required]*

The **`updateWith()`** method of the
[PaymentRequestUpdateEvent](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestUpdateEvent) interface updates the details of an existing
[PaymentRequest](Web-API-PaymentRequest--9879c1710d.md).

## Syntax

```js-nolint
updateWith(details)
```

### Parameters

- `details`
  - : Either an object or a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to an object, specifying the changes applied to the payment request:
    - `displayItems` *[optional]*
      - : An array of objects, each describing one line item for the payment request. These represent the line items on a receipt or invoice, each with the following properties:
        - `amount`
          - : An object describing the monetary value of the item. This object includes the following fields:
            - `currency`
              - : A string containing a valid 3-letter [ISO 4217](https://www.iso.org/iso-4217-currency-codes.html) currency identifier ([ISO 4217](https://en.wikipedia.org/wiki/ISO_4217)) indicating the currency used for the payment `value`.
            - `value`
              - : A string containing a valid decimal value representing the mount of currency constituting the payment amount. This string must only contain an optional leading "-" to indicate a negative value, then one or more digits from 0 to 9, and an optional decimal point (".", regardless of locale) followed by at least one more digit. No whitespace is permitted.
        - `label`
          - : A string specifying a human-readable name or description of the item or service being charged for. This may be displayed to the user by the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent), depending on the design of the interface.
        - `pending`
          - : A Boolean value which is `true` if the specified `amount` has not yet been finalized. This can be used to show items such as shipping or tax amounts that depend upon the selection of shipping address, shipping option, or so forth. The user agent may show this information but is not required to do so.

    - `error` *[optional]* *[deprecated]* [Upstream template: non-standard_inline]
      - : A string specifying an error message to present to the user. When calling `updateWith()`, including `error` in the updated data causes the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) to display the text as a general error message. For address field-specific errors, use the `shippingAddressErrors` field.

    - `modifiers` *[optional]*
      - : An [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of `PaymentDetailsModifier` objects, whose properties are described in [PaymentRequestEvent.modifiers](Web-API-PaymentRequestEvent-modifiers--1d45e2ac84.md).

        For example, you can use one to adjust the total payment amount based on the selected payment method ("5% cash discount!").

    - `shippingAddressErrors` *[optional]* *[deprecated]* [Upstream template: non-standard_inline]
      - : An object which includes an error message for each property of the shipping address that could not be validated.
    - `shippingOptions` *[optional]* *[deprecated]* [Upstream template: non-standard_inline]
      - : An array of objects, each describing one available shipping option from which the user may choose.
    - `total` *[optional]*
      - : An object with the same properties as the objects in `displayItems` providing an updated total for the payment. Make sure this equals the sum of all of the items in `displayItems`. _This is not calculated automatically_. You must update this value yourself anytime the total amount due changes. This lets you have flexibility for how to handle things like tax, discounts, and other adjustments to the total price charged.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestUpdateEvent/updateWith)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaymentRequestUpdateEvent/updateWith)
