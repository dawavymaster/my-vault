---
title: MDN — HTMLSelectElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ea495bb4d02a8bd79e10c572bc4b7d4b9a21a9e4bc6a70332201602a1ffa5725
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 777
---

# MDN — HTMLSelectElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: input event](Web-API-Element-input_event--250b05ab6d.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLElement: change event](Web-API-HTMLElement-change_event--3e16bb6ca6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlselectelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlselectelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLSelectElement`

## Reference text

The **`HTMLSelectElement`** interface represents a [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) HTML Element. These elements also share all of the properties and methods of other HTML elements via the [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement)

## Instance properties

_This interface inherits the properties of [HTMLElement](Web-API-HTMLElement--e83df8ee38.md), and of [Element](Web-API-Element--269bf6482f.md) and [Node](Web-API-Node--b814dc1657.md)._

- [HTMLSelectElement.autocomplete](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/autocomplete)
  - : A string value reflecting the [`autocomplete`](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md), which indicates whether the value of the control can be automatically completed by the browser.
- [HTMLSelectElement.disabled](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/disabled)
  - : A boolean value reflecting the [`disabled`](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) HTML attribute, which indicates whether the control is disabled. If it is disabled, it does not accept clicks.
- [HTMLSelectElement.form](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/form) *[read-only]*
  - : An [HTMLFormElement](Web-API-HTMLFormElement--4e7136926f.md) referencing the form that this element is associated with. If the element is not associated with of a [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) element, then it returns `null`.
- [HTMLSelectElement.labels](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/labels) *[read-only]*
  - : A [NodeList](Web-API-NodeList--2c2c092e66.md) of [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md) elements associated with the element.
- [HTMLSelectElement.length](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/length)
  - : An `unsigned long` The number of [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) elements in this `select` element.
- [HTMLSelectElement.multiple](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/multiple)
  - : A boolean value reflecting the [`multiple`](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) HTML attribute, which indicates whether multiple items can be selected.
- [HTMLSelectElement.name](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/name)
  - : A string reflecting the [`name`](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) HTML attribute, containing the name of this control used by servers and DOM search functions.
- [HTMLSelectElement.options](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/options) *[read-only]*
  - : An [HTMLOptionsCollection](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionsCollection) representing the set of [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) ([HTMLOptionElement](Web-API-HTMLOptionElement--4ba0b7c600.md)) elements contained by this element.
- [HTMLSelectElement.required](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/required)
  - : A boolean value reflecting the [`required`](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) HTML attribute, which indicates whether the user is required to select a value before submitting the form.
- [HTMLSelectElement.selectedIndex](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/selectedIndex)
  - : A `long` reflecting the index of the first selected [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) element. The value `-1` indicates no element is selected.
- [HTMLSelectElement.selectedOptions](Web-API-HTMLSelectElement-selectedOptions--9fc4575ebc.md) *[read-only]*
  - : An [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) representing the set of [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) elements that are selected.
- [HTMLSelectElement.size](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/size)
  - : A `long` reflecting the [`size`](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) HTML attribute, which contains the number of visible items in the control. The default is 1, unless `multiple` is `true`, in which case it is 4.
- [HTMLSelectElement.type](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/type) *[read-only]*
  - : A string representing the form control's type. When `multiple` is `true`, it returns `"select-multiple"`; otherwise, it returns `"select-one"`.
- [HTMLSelectElement.validationMessage](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/validationMessage) *[read-only]*
  - : A string representing a localized message that describes the validation constraints that the control does not satisfy (if any). This attribute is the empty string if the control is not a candidate for constraint validation (`willValidate` is false), or it satisfies its constraints.
- [HTMLSelectElement.validity](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/validity) *[read-only]*
  - : A [ValidityState](Web-API-ValidityState--8e18cc259e.md) reflecting the validity state that this control is in.
- [HTMLSelectElement.value](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/value)
  - : A string reflecting the value of the form control. Returns the `value` property of the first selected option element if there is one, otherwise the empty string.
- [HTMLSelectElement.willValidate](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/willValidate) *[read-only]*
  - : A boolean value that indicates whether the button is a candidate for constraint validation. It is `false` if any conditions bar it from constraint validation.

## Instance methods

_This interface inherits the methods of [HTMLElement](Web-API-HTMLElement--e83df8ee38.md), and of [Element](Web-API-Element--269bf6482f.md) and [Node](Web-API-Node--b814dc1657.md)._

- [HTMLSelectElement.add()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/add)
  - : Adds an element to the collection of `option` elements for this `select` element.
- [HTMLSelectElement.checkValidity()](Web-API-HTMLSelectElement-checkValidity--4b3eb81bad.md)
  - : Checks whether the element has any constraints and whether it satisfies them. If the element fails its constraints, the browser fires a cancelable [invalid](Web-API-HTMLInputElement-invalid_event--fb00159f38.md) event at the element (and returns `false`).
- [HTMLSelectElement.item()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/item)
  - : Gets an item from the options collection for this [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element. You can also access an item by specifying the index in square brackets or parentheses, without calling this method explicitly.
- [HTMLSelectElement.namedItem()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/namedItem)
  - : Gets the item in the options collection with the specified name. The name string can match either the `id` or the `name` attribute of an option node. You can also access an item by specifying the name in square brackets or parentheses, without calling this method explicitly.
- [HTMLSelectElement.remove()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/remove)
  - : Removes the element at the specified index from the options collection for this `select` element.
- [HTMLSelectElement.reportValidity()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/reportValidity)
  - : This method reports the problems with the constraints on the element, if any, to the user. If there are problems, it fires a cancelable [invalid](Web-API-HTMLInputElement-invalid_event--fb00159f38.md) event at the element, and returns `false`; if there are no problems, it returns `true`.
- [HTMLSelectElement.setCustomValidity()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/setCustomValidity)
  - : Sets the custom validity message for the selection element to the specified message. Use the empty string to indicate that the element does _not_ have a custom validity error.
- [showPicker()](Web-API-HTMLSelectElement-showPicker--3c520de46a.md)
  - : Shows the option picker.

## Events

_This interface inherits the events of [HTMLElement](Web-API-HTMLElement--e83df8ee38.md), and of [Element](Web-API-Element--269bf6482f.md) and [Node](Web-API-Node--b814dc1657.md)._

Listen to these events using [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the `oneventname` property of this interface:

- [change](Web-API-HTMLElement-change_event--3e16bb6ca6.md) event
  - : Fires when the user selects an option.
- [input](Web-API-Element-input_event--250b05ab6d.md) event
  - : Fires when the `value` of an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md), [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md), or [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) element has been changed.

## Example

### Get information about the selected option

```js
/* assuming we have the following HTML
<select id='s'>
    <option>First</option>
    <option selected>Second</option>
    <option>Third</option>
</select>
*/

const select = document.getElementById("s");

// return the index of the selected option
console.log(select.selectedIndex); // 1

// return the value of the selected option
console.log(select.options[select.selectedIndex].value); // Second
```

A better way to track changes to the user's selection is to watch for the [change](Web-API-HTMLElement-change_event--3e16bb6ca6.md) event to occur on the `<select>`. This will tell you when the value changes, and you can then update anything you need to. See [the example provided](Web-API-HTMLElement-change_event--3e16bb6ca6.md) in the documentation for the `change` event for details.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement)

## See also

- The [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) HTML element, which implements this interface.
