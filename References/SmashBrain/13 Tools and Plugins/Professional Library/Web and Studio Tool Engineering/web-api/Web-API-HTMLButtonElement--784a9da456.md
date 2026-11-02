---
title: MDN — HTMLButtonElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f106289e217f1df65cd3aa76fc6d5c983bdaabf57e7785728ddfa13024c0625e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 725
---

# MDN — HTMLButtonElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](Web-API-Element--269bf6482f.md) · [HTMLButtonElement: checkValidity() method](Web-API-HTMLButtonElement-checkValidity--728758aae0.md) · [HTMLButtonElement: command property](Web-API-HTMLButtonElement-command--f92a6592cc.md) · [HTMLButtonElement: popoverTargetAction property](Web-API-HTMLButtonElement-popoverTargetAction--580de7ffba.md) · [HTMLButtonElement: popoverTargetElement property](Web-API-HTMLButtonElement-popoverTargetElement--5d349b39f0.md) · [HTMLButtonElement: reportValidity() method](Web-API-HTMLButtonElement-reportValidity--b31b458282.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlbuttonelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlbuttonelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLButtonElement`

## Reference text

The **`HTMLButtonElement`** interface provides properties and methods (beyond the regular [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface it also has available to it by inheritance) for manipulating [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) elements.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement)

## Instance properties

_Inherits properties from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLButtonElement.command](Web-API-HTMLButtonElement-command--f92a6592cc.md)
  - : A string value indicating the action to be performed on an element being controlled by this button.
- [HTMLButtonElement.commandForElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/commandForElement)
  - : A reference to an existing [Element](Web-API-Element--269bf6482f.md) that the button controls.
- [HTMLButtonElement.disabled](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/disabled)
  - : A boolean value indicating whether or not the control is disabled, meaning that it does not accept any clicks.
- [HTMLButtonElement.form](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/form) *[read-only]*
  - : An [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) reflecting the form that this button is associated with. If the button is a descendant of a form element, then this attribute is a reference to that form's associated `HTMLFormElement`.
    If the button is not a descendant of a form element, then the attribute can be a reference to any `HTMLFormElement` element in the same document it is related to, or the `null` value if none matches.
- [HTMLButtonElement.formAction](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/formAction)
  - : A string reflecting the URI of a resource that processes information submitted by the button. If specified, this attribute overrides the [`action`](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) attribute of the [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) element that owns this element.
- [HTMLButtonElement.formEnctype](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/formEnctype)
  - : A string reflecting the type of content that is used to submit the form to the server. If specified, this attribute overrides the [`enctype`](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) attribute of the [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) element that owns this element.
- [HTMLButtonElement.formMethod](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/formMethod)
  - : A string reflecting the HTTP method that the browser uses to submit the form. If specified, this attribute overrides the [`method`](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) attribute of the [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) element that owns this element.
- [HTMLButtonElement.formNoValidate](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/formNoValidate)
  - : A boolean value indicating that the form is not to be validated when it is submitted. If specified, this attribute overrides the [`novalidate`](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) attribute of the [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) element that owns this element.
- [HTMLButtonElement.formTarget](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/formTarget)
  - : A string reflecting a name or keyword indicating where to display the response received after submitting the form. If specified, this attribute overrides the [`target`](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) attribute of the [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) element that owns this element.
- [HTMLButtonElement.interestForElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/interestForElement) *[experimental]* [Upstream template: non-standard_inline]
  - : Gets or sets the target element of an interest invoker, in cases where the associated [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) element is specified as an [interest invoker](Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md).
- [HTMLButtonElement.labels](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/labels) *[read-only]*
  - : A [NodeList](Web-API-NodeList--2c2c092e66.md) that represents a list of [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md) elements that are labels for this button.
- [HTMLButtonElement.name](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/name)
  - : A string representing the object's name when submitted with a form. If specified, it must not be the empty string.
- [HTMLButtonElement.popoverTargetAction](Web-API-HTMLButtonElement-popoverTargetAction--580de7ffba.md)
  - : Gets and sets the action to be performed (`"hide"`, `"show"`, or `"toggle"`) on a popover element being controlled by a control button. It reflects the value of the [`popovertargetaction`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) HTML attribute.
- [HTMLButtonElement.popoverTargetElement](Web-API-HTMLButtonElement-popoverTargetElement--5d349b39f0.md)
  - : Gets and sets the popover element to control via a button. The JavaScript equivalent of the [`popovertarget`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) HTML attribute.
- [HTMLButtonElement.type](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/type)
  - : A string indicating the behavior of the button. This is an enumerated attribute with the following possible values:
    - `submit`: The button submits the form. This is the default value if the attribute is not specified, or if it is dynamically changed to an empty or invalid value.
    - `reset`: The button resets the form.
    - `button`: The button does nothing.
    - `menu`: The button displays a menu. *[experimental]*

- [HTMLButtonElement.willValidate](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/willValidate) *[read-only]*
  - : A boolean value indicating whether the button is a candidate for constraint validation. It is `false` if any conditions bar it from constraint validation, including: its `type` property is `reset` or `button`; it has a [datalist](../web-html/Web-HTML-Reference-Elements-datalist--1a5abb7417.md) ancestor; or the `disabled` property is set to `true`.
- [HTMLButtonElement.validationMessage](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/validationMessage) *[read-only]*
  - : A string representing the localized message that describes the validation constraints that the control does not satisfy (if any). This attribute is the empty string if the control is not a candidate for constraint validation (`willValidate` is `false`), or it satisfies its constraints.
- [HTMLButtonElement.validity](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/validity) *[read-only]*
  - : A [ValidityState](Web-API-ValidityState--8e18cc259e.md) representing the validity states that this button is in.
- [HTMLButtonElement.value](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/value)
  - : A string representing the current form control value of the button.

## Instance methods

_Inherits methods from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)_.

- [HTMLButtonElement.checkValidity()](Web-API-HTMLButtonElement-checkValidity--728758aae0.md)
  - : Returns `true` if the element's value has no validity problems; otherwise, returns `false`.
- [HTMLButtonElement.reportValidity()](Web-API-HTMLButtonElement-reportValidity--b31b458282.md)
  - : Performs the same action as `checkValidity()`, but also reports the result to the user if the `invalid` event was not canceled.
- [HTMLButtonElement.setCustomValidity()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/setCustomValidity)
  - : Sets the custom validity message for the element. Use the empty string to indicate that the element does _not_ have a custom validity error.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement)

## See also

- HTML element implementing this interface: [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md)
