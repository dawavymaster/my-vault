---
title: MDN — HTMLInputElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 55268f916a07e54c00718b017fe56a18bf69d9aa9129afb48c123f797e92939e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2326
---

# MDN — HTMLInputElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [FileList](Web-API-FileList--feb71d5c59.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLInputElement: checkValidity() method](Web-API-HTMLInputElement-checkValidity--2cc7ce0b6f.md) · [HTMLInputElement: checked property](Web-API-HTMLInputElement-checked--50793e1db8.md) · [HTMLInputElement: dirName property](Web-API-HTMLInputElement-dirName--b3e31784a8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLInputElement`

## Reference text

The **`HTMLInputElement`** interface provides special properties and methods for manipulating the options, layout, and presentation of [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) elements.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement)

## Instance properties

_Also inherits properties from its parent interface, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

Some properties only apply to input element types that support the corresponding attributes.

- [align](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/align) *[deprecated]*
  - : A string that represents the alignment of the element. _Use CSS instead._

- [alpha](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/alpha) *[experimental]*
  - : A boolean that represents the element's [`alpha`](../web-html/Web-HTML-Reference-Elements-input-color--1d5881e49e.md) attribute, indicating whether the color's alpha component can be manipulated by the end user and does not have to be fully opaque.

- [colorSpace](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/colorSpace)
  - : A string that represents the element's [`colorspace`](../web-html/Web-HTML-Reference-Elements-input-color--1d5881e49e.md) attribute, indicating the [color space](https://developer.mozilla.org/en-US/docs/Glossary/color%20space) of the serialized CSS color (sRGB or display-p3).

- [defaultValue](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/defaultValue)
  - : A string that represents the default value as originally specified in the HTML that created this object.

- [dirName](Web-API-HTMLInputElement-dirName--b3e31784a8.md)
  - : A string that represents the directionality of the element.

- [incremental](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/incremental) [Upstream template: Non-standard_Inline]
  - : A boolean that represents the search event fire mode, if `true`, fires on every keypress, or on clicking the cancel button; otherwise fires when pressing <kbd>Enter</kbd>.

- [labels](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/labels) *[read-only]*
  - : Returns a list of [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md) elements that are labels for this element.

- [list](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/list) *[read-only]*
  - : Returns the element pointed to by the [`list`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute. The property may be `null` if no HTML element is found in the same tree.

- [multiple](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/multiple)
  - : A boolean that represents the element's [`multiple`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, indicating whether more than one value is possible (e.g., multiple files).

- [name](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/name)
  - : A string that represents the element's [`name`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, containing a name that identifies the element when submitting the form.

- [popoverTargetAction](Web-API-HTMLInputElement-popoverTargetAction--61a07f2c04.md)
  - : Gets and sets the action to be performed (`"hide"`, `"show"`, or `"toggle"`) on a popover element being controlled by an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element of `type="button"`. It reflects the value of the [`popovertargetaction`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) HTML attribute.

- [popoverTargetElement](Web-API-HTMLInputElement-popoverTargetElement--a22828410b.md)
  - : Gets and sets the popover element to control via an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element of `type="button"`. The JavaScript equivalent of the [`popovertarget`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) HTML attribute.

- [step](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/step)
  - : A string that represents the element's [`step`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, which works with [`min`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) and [`max`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) to limit the increments at which a numeric or date-time value can be set. It can be the string `any` or a positive floating point number. If this is not set to `any`, the control accepts only values at multiples of the step value greater than the minimum.

- [type](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/type)
  - : A string that represents the element's [`type`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, indicating the type of control to display. For possible values, see the documentation for the [`type`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute.

- [useMap](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/useMap) *[deprecated]*
  - : A string that represents a client-side image map.

- [value](Web-API-HTMLInputElement-value--91e567f694.md)
  - : A string that represents the current value of the control. If the user enters a value different from the value expected, this may return an empty string.

- [valueAsDate](Web-API-HTMLInputElement-valueAsDate--527c2d390c.md)
  - : A [Date](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) that represents the value of the element, interpreted as a date, or `null` if conversion is not possible.

- [valueAsNumber](Web-API-HTMLInputElement-valueAsNumber--fa0cb84dab.md)
  - : A number that represents the value of the element, interpreted as one of the following, in order: A time value, a number, or `NaN` if conversion is impossible.

### Instance properties related to the parent form

- [form](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/form) *[read-only]*
  - : Returns a reference to the parent [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) element.

- [formAction](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/formAction)
  - : A string that represents the element's [`formaction`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, containing the URL of a program that processes information submitted by the element. This overrides the [`action`](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) attribute of the parent form.

- [formEnctype](Web-API-HTMLInputElement-formEnctype--56b6e350b3.md)
  - : A string that represents the element's [`formenctype`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, containing the type of content that is used to submit the form to the server. This overrides the [`enctype`](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) attribute of the parent form.

- [formMethod](Web-API-HTMLInputElement-formMethod--a52bbe46af.md)
  - : A string that represents the element's [`formmethod`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, containing the HTTP method that the browser uses to submit the form. This overrides the [`method`](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) attribute of the parent form.

- [formNoValidate](Web-API-HTMLInputElement-formNoValidate--8f7655ce75.md)
  - : A boolean that represents the element's [`formnovalidate`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, indicating that the form is not to be validated when it is submitted. This overrides the [`novalidate`](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) attribute of the parent form.

- [formTarget](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/formTarget)
  - : A string that represents the element's [`formtarget`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, containing a name or keyword indicating where to display the response that is received after submitting the form. This overrides the [`target`](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) attribute of the parent form.

### Instance properties that apply to any type of input element that is not hidden

- [disabled](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/disabled)
  - : A boolean that represents the element's [`disabled`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, indicating that the control is not available for interaction. The input values will not be submitted with the form. See also [`readonly`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md).

- [required](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/required)
  - : A boolean that represents the element's [`required`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, indicating that the user must fill in a value before submitting a form.

- [validationMessage](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/validationMessage) *[read-only]*
  - : Returns a localized message that describes the validation constraints that the control does not satisfy (if any). This is the empty string if the control is not a candidate for constraint validation ([willValidate](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/willValidate) is `false`), or it satisfies its constraints. This value can be set by the [setCustomValidity()](Web-API-HTMLInputElement-setCustomValidity--6af747ecae.md) method.

- [validity](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/validity) *[read-only]*
  - : Returns the element's current validity state.

- [willValidate](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/willValidate) *[read-only]*
  - : Returns whether the element is a candidate for constraint validation. It is `false` if any conditions bar it from constraint validation, including: its `type` is one of `hidden`, `reset` or `button`, it has a [datalist](../web-html/Web-HTML-Reference-Elements-datalist--1a5abb7417.md) ancestor or its `disabled` property is `true`.

### Instance properties that apply only to elements of type checkbox or radio

- [checked](Web-API-HTMLInputElement-checked--50793e1db8.md)
  - : A boolean that represents the current state of the element.

- [defaultChecked](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/defaultChecked)
  - : A boolean that represents the default state of a radio button or checkbox as originally specified in HTML that created this object.

- [indeterminate](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/indeterminate)
  - : A boolean that represents whether the checkbox or radio button is in indeterminate state. For checkboxes, the effect is that the appearance of the checkbox is obscured/grayed in some way as to indicate its state is indeterminate (not checked but not unchecked). Does not affect the value of the `checked` attribute, and clicking the checkbox will set the value to false.

### Instance properties that apply only to elements of type image

- [alt](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/alt)
  - : A string that represents the element's [`alt`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, containing alternative text to use.

- [height](Web-API-HTMLInputElement-height--a568e208c5.md)
  - : A string that represents the element's [`height`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, which defines the height of the image displayed for the button.

- [src](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/src)
  - : A string that represents the element's [`src`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, which specifies a URI for the location of an image to display on the graphical submit button.

- [width](Web-API-HTMLInputElement-width--0c96619cfc.md)
  - : A string that represents the element's [`width`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, which defines the width of the image displayed for the button.

### Instance properties that apply only to elements of type file

- [accept](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/accept)
  - : A string that represents the element's [`accept`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, containing comma-separated list of file types that can be selected.

- [capture](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/capture)
  - : A string that represents the element's [`capture`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, indicating the media capture input method in file upload controls.

- [files](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/files)
  - : A [FileList](Web-API-FileList--feb71d5c59.md) that represents the files selected for upload.

- [webkitdirectory](Web-API-HTMLInputElement-webkitdirectory--04d8841550.md)
  - : A boolean that represents the [`webkitdirectory`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute. If `true`, the file-system-picker interface only accepts directories instead of files.

- [webkitEntries](Web-API-HTMLInputElement-webkitEntries--b791cc3495.md) *[read-only]*
  - : Describes the currently selected files or directories.

### Instance properties that apply only to visible elements containing text or numbers

- [autocomplete](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/autocomplete)
  - : A string that represents the element's [`autocomplete`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, indicating whether the value of the control can be automatically completed by the browser.

- [max](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/max)
  - : A string that represents the element's [`max`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, containing the maximum (numeric or date-time) value for this item, which must not be less than its minimum ([`min`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute) value.

- [maxLength](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/maxLength)
  - : A number that represents the element's [`maxlength`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, containing the maximum number of characters (in Unicode code points) that the value can have.

- [min](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/min)
  - : A string that represents the element's [`min`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, containing the minimum (numeric or date-time) value for this item, which must not be greater than its maximum ([`max`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute) value.

- [minLength](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/minLength)
  - : A number that represents the element's [`minlength`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, containing the minimum number of characters (in Unicode code points) that the value can have.

- [pattern](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/pattern)
  - : A string that represents the element's [`pattern`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, containing a regular expression that the control's value is checked against. Use the [`title`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute to describe the pattern to help the user. This attribute only applies when the value of the [`type`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute is `text`, `search`, `tel`, `url` or `email`.

- [placeholder](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/placeholder)
  - : A string that represents the element's [`placeholder`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, containing a hint to the user of what can be entered in the control. The placeholder text must not contain carriage returns or line-feeds. This attribute only applies when the value of the [`type`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute is `text`, `search`, `tel`, `url` or `email`.

- [readOnly](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/readOnly)
  - : A boolean that represents the element's [`readonly`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, indicating that the user cannot modify the value of the control. This is ignored if the [`type`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) is `hidden`, `range`, `color`, `checkbox`, `radio`, `file`, or a button type.

- [selectionDirection](Web-API-HTMLInputElement-selectionDirection--e99af37dd6.md)
  - : A string that represents the direction in which selection occurred. Possible values are: `forward` (the selection was performed in the start-to-end direction of the current locale), `backward` (the opposite direction) or `none` (the direction is unknown).

- [selectionEnd](Web-API-HTMLInputElement-selectionEnd--2c0e0bb21a.md)
  - : A number that represents the end index of the selected text. When there's no selection, this returns the offset of the character immediately following the current text input cursor position.

- [selectionStart](Web-API-HTMLInputElement-selectionStart--9c31c7552d.md)
  - : A number that represents the beginning index of the selected text. When nothing is selected, this returns the position of the text input cursor (caret) inside of the [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element.

- [size](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/size)
  - : A number that represents the element's [`size`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, containing visual size of the control. This value is in pixels unless the value of [`type`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) is `text` or `password`, in which case, it is an integer number of characters. Applies only when [`type`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) is set to `text`, `search`, `tel`, `url`, `email`, or `password`.

## Instance methods

_Also inherits methods from its parent interface, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [checkValidity()](Web-API-HTMLInputElement-checkValidity--2cc7ce0b6f.md)
  - : Returns a boolean value that is `false` if the element is a candidate for constraint validation, and it does not satisfy its constraints. In this case, it also fires an [invalid](Web-API-HTMLInputElement-invalid_event--fb00159f38.md) event at the element. It returns `true` if the element is not a candidate for constraint validation, or if it satisfies its constraints.

- [reportValidity()](Web-API-HTMLInputElement-reportValidity--b7ea88b271.md)
  - : Runs the `checkValidity()` method, and if it returns false (for an invalid input or no pattern attribute provided), then it reports to the user that the input is invalid in the same manner as if you submitted a form.

- [select()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/select)
  - : Selects all the text in the input element, and focuses it so the user can subsequently replace all of its content.

- [setCustomValidity()](Web-API-HTMLInputElement-setCustomValidity--6af747ecae.md)
  - : Sets a custom validity message for the element. If this message is not the empty string, then the element is suffering from a custom validity error, and does not validate.

- [setRangeText()](Web-API-HTMLInputElement-setRangeText--e88af7a9b3.md)
  - : Replaces a range of text in the input element with new text.

- [setSelectionRange()](Web-API-HTMLInputElement-setSelectionRange--22ef13943d.md)
  - : Selects a range of text in the input element (but does not focus it).

- [showPicker()](Web-API-HTMLInputElement-showPicker--c00152fc72.md)
  - : Shows a browser picker for date, time, color, and files.

- [stepDown()](Web-API-HTMLInputElement-stepDown--ea0c0dd800.md)
  - : Decrements the [`value`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) by ([`step`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) \* n), where n defaults to 1 if not specified.

- [stepUp()](Web-API-HTMLInputElement-stepUp--3982e8899b.md)
  - : Increments the [`value`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) by ([`step`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) \* n), where n defaults to 1 if not specified.

## Events

_Also inherits events from its parent interface, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

Listen to these events using [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the `oneventname` property of this interface:

- [cancel](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/cancel_event) event
  - : Fired when the user cancels the file picker dialog via the <kbd>Esc</kbd> key or the cancel button and when the user re-selects the same files that were previously selected.
- [invalid](Web-API-HTMLInputElement-invalid_event--fb00159f38.md) event
  - : Fired when an element does not satisfy its constraints during constraint validation.
- [search](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/search_event) event [Upstream template: Non-standard_Inline]
  - : Fired when a search is initiated on an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) of `type="search"`.
- [select](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/select_event) event
  - : Fired when some text has been selected.
- [selectionchange](Web-API-HTMLInputElement-selectionchange_event--d32c1e811e.md) event
  - : Fires when the text selection in an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element has been changed.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement)

## See also

- HTML element implementing this interface: [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)
