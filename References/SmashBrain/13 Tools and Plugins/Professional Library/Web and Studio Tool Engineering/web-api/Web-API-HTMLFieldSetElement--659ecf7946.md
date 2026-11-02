---
title: MDN — HTMLFieldSetElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLFieldSetElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3c67767fd7ebf51a43c8ccc7adbd1c46ece8af1beade000cbc0248f97af8bf58
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 326
---

# MDN — HTMLFieldSetElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLFieldSetElement: validity property](Web-API-HTMLFieldSetElement-validity--a9e5f630b6.md) · [HTMLFormControlsCollection](Web-API-HTMLFormControlsCollection--5bcae25e55.md) · [ValidityState](Web-API-ValidityState--8e18cc259e.md) · [`<fieldset>` HTML field set element](../web-html/Web-HTML-Reference-Elements-fieldset--ca0fd56182.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFieldSetElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlfieldsetelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlfieldsetelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLFieldSetElement`

## Reference text

The **`HTMLFieldSetElement`** interface provides special properties and methods (beyond the regular [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface it also has available to it by inheritance) for manipulating the layout and presentation of [fieldset](../web-html/Web-HTML-Reference-Elements-fieldset--ca0fd56182.md) elements.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFieldSetElement)

## Instance properties

_Inherits properties from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLFieldSetElement.disabled](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFieldSetElement/disabled)
  - : A boolean value reflecting the [`disabled`](../web-html/Web-HTML-Reference-Elements-fieldset--ca0fd56182.md) HTML attribute, indicating whether the user can interact with the control.
- [HTMLFieldSetElement.elements](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFieldSetElement/elements) *[read-only]*
  - : The elements belonging to this field set. The type of this property depends on the version of the spec that is implemented by the browser.
- [HTMLFieldSetElement.form](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFieldSetElement/form) *[read-only]*
  - : An [HTMLFormControlsCollection](Web-API-HTMLFormControlsCollection--5bcae25e55.md) or [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) referencing the containing form element, if this element is in a form.
    If the field set is not a descendant of a form element, then the attribute can be the ID of any form element in the same document it is related to, or the `null` value if none matches.
- [HTMLFieldSetElement.name](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFieldSetElement/name)
  - : A string reflecting the [`name`](../web-html/Web-HTML-Reference-Elements-fieldset--ca0fd56182.md) HTML attribute, containing the name of the field set. This can be used when accessing the field set in JavaScript. It is _not_ part of the data which is sent to the server.
- [HTMLFieldSetElement.type](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFieldSetElement/type) *[read-only]*
  - : The string `"fieldset"`.
- [HTMLFieldSetElement.validationMessage](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFieldSetElement/validationMessage) *[read-only]*
  - : A string representing a localized message that describes the validation constraints that the element does not satisfy (if any). This is the empty string if the element is not a candidate for constraint validation (`willValidate` is `false`), or it satisfies its constraints.
- [HTMLFieldSetElement.validity](Web-API-HTMLFieldSetElement-validity--a9e5f630b6.md) *[read-only]*
  - : A [ValidityState](Web-API-ValidityState--8e18cc259e.md) representing the validity states that this element is in.
- [HTMLFieldSetElement.willValidate](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFieldSetElement/willValidate) *[read-only]*
  - : A boolean value `false`, because [fieldset](../web-html/Web-HTML-Reference-Elements-fieldset--ca0fd56182.md) objects are never candidates for constraint validation.

## Instance methods

_Inherits methods from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLFieldSetElement.checkValidity()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFieldSetElement/checkValidity)
  - : Always returns `true` because [fieldset](../web-html/Web-HTML-Reference-Elements-fieldset--ca0fd56182.md) objects are never candidates for constraint validation.
- [HTMLFieldSetElement.reportValidity()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFieldSetElement/reportValidity)
  - : Always returns `true` because [fieldset](../web-html/Web-HTML-Reference-Elements-fieldset--ca0fd56182.md) objects are never candidates for constraint validation.
- [HTMLFieldSetElement.setCustomValidity()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFieldSetElement/setCustomValidity)
  - : Sets a custom validity message for the field set. If this message is not the empty string, then the field set is suffering from a custom validity error, and does not validate.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFieldSetElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFieldSetElement)

## See also

- The HTML element implementing this interface: [fieldset](../web-html/Web-HTML-Reference-Elements-fieldset--ca0fd56182.md).
