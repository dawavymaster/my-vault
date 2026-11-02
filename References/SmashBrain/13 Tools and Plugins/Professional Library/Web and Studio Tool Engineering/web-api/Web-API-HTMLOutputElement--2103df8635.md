---
title: MDN — HTMLOutputElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLOutputElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b89fcef00d4ceeabd536fab8a7e81ea626119d112f1f6690777724ff1a4fe7df
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 547
---

# MDN — HTMLOutputElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) · [HTMLInputElement: invalid event](Web-API-HTMLInputElement-invalid_event--fb00159f38.md) · [HTMLOutputElement: setCustomValidity() method](Web-API-HTMLOutputElement-setCustomValidity--6f808d9924.md) · [Node: textContent property](Web-API-Node-textContent--bc984df7ef.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOutputElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmloutputelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmloutputelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLOutputElement`

## Reference text

The **`HTMLOutputElement`** interface provides properties and methods (beyond those inherited from [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)) for manipulating the layout and presentation of [output](../web-html/Web-HTML-Reference-Elements-output--98bf6df187.md) elements.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOutputElement)

## Constructor

- [HTMLOutputElement()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOutputElement/HTMLOutputElement) *[experimental]*
  - : Creates a new `HTMLOutputElement` object.

## Instance properties

_This interface also inherits properties from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLOutputElement.defaultValue](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOutputElement/defaultValue)
  - : A string representing the default value of the element, initially the empty string.
- [HTMLOutputElement.form](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOutputElement/form) *[read-only]*
  - : An [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) indicating the form associated with the control, reflecting the [`form`](../web-html/Web-HTML-Reference-Elements-output--98bf6df187.md) HTML attribute if it is defined.
- [HTMLOutputElement.htmlFor](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOutputElement/htmlFor) *[read-only]*
  - : A [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) reflecting the [`for`](../web-html/Web-HTML-Reference-Elements-output--98bf6df187.md) HTML attribute, containing a list of IDs of other elements in the same document that contribute to (or otherwise affect) the calculated `value`.
- [HTMLOutputElement.labels](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOutputElement/labels) *[read-only]*
  - : A [NodeList](Web-API-NodeList--2c2c092e66.md) of [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md) elements associated with the element.
- [HTMLOutputElement.name](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOutputElement/name)
  - : A string reflecting the [`name`](../web-html/Web-HTML-Reference-Elements-output--98bf6df187.md) HTML attribute, containing the name for the control that is submitted with form data.
- [HTMLOutputElement.type](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOutputElement/type) *[read-only]*
  - : The string `"output"`.
- [HTMLOutputElement.validationMessage](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOutputElement/validationMessage) *[read-only]*
  - : A string representing a localized message that describes the validation constraints that the control does not satisfy (if any). This is the empty string if the control is not a candidate for constraint validation (`willValidate` is `false`), or it satisfies its constraints.
- [HTMLOutputElement.validity](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOutputElement/validity) *[read-only]*
  - : A [ValidityState](Web-API-ValidityState--8e18cc259e.md) representing the validity states that this element is in.
- [HTMLOutputElement.value](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOutputElement/value)
  - : A string representing the value of the contents of the elements. Behaves like the [Node.textContent](Web-API-Node-textContent--bc984df7ef.md) property.
- [HTMLOutputElement.willValidate](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOutputElement/willValidate) *[read-only]*
  - : Returns a boolean value that indicates whether the element is a candidate for constraint validation. Always `false` for `HTMLOutputElement` objects.

## Instance methods

_This interface also inherits methods from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLOutputElement.checkValidity()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOutputElement/checkValidity)
  - : Checks the validity of the element and returns a boolean value holding the check result.
- [HTMLOutputElement.reportValidity()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOutputElement/reportValidity)
  - : This method reports the problems with the constraints on the element, if any, to the user. If there are problems, fires an [invalid](Web-API-HTMLInputElement-invalid_event--fb00159f38.md) event at the element, and returns `false`; if there are no problems, it returns `true`.

    When the problem is reported, the user agent may focus the element and change the scrolling position of the document or perform some other action that brings the element to the user's attention. User agents may report more than one constraint violation if this element suffers from multiple problems at once. If the element is not rendered, then the user agent may report the error for the running script instead of notifying the user.

- [HTMLOutputElement.setCustomValidity()](Web-API-HTMLOutputElement-setCustomValidity--6f808d9924.md)
  - : Sets a custom validity message for the element. If this message is not the empty string, then the element is suffering from a custom validity error, and does not validate.

## Modes

This element behaves in one of two modes: _default_ mode and _value_ mode.

### Default mode

Initially, the element is in default mode, and so the contents of the element represent both the value of the element and its default value.

If the element is in default mode when the descendants of the element are changed in any way, the `defaultValue` property is set to the value of the [textContent](Web-API-Node-textContent--bc984df7ef.md) property.

Resetting the form puts the element into default mode, and sets the [textContent](Web-API-Node-textContent--bc984df7ef.md) property to the value of the `defaultValue` property.

### Value mode

The element goes into value mode when the contents of the `value` property are set. The `value` property otherwise behaves like the [textContent](Web-API-Node-textContent--bc984df7ef.md) property. When the element is in value mode, the default value is accessible only through the `defaultValue` property.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOutputElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOutputElement)

## See also

- The HTML element implementing this interface: [output](../web-html/Web-HTML-Reference-Elements-output--98bf6df187.md).
