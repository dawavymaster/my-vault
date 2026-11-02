---
title: MDN — HTMLTextAreaElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e113f5bb6a245feb2ad09f4c26ba84d461e658f01cc09cd11e9b1d92788facac
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 908
---

# MDN — HTMLTextAreaElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLTextAreaElement: checkValidity() method](Web-API-HTMLTextAreaElement-checkValidity--4a70e45640.md) · [HTMLTextAreaElement: dirName property](Web-API-HTMLTextAreaElement-dirName--b1674eea03.md) · [HTMLTextAreaElement: selectionEnd property](Web-API-HTMLTextAreaElement-selectionEnd--698b0d37ab.md) · [HTMLTextAreaElement: selectionStart property](Web-API-HTMLTextAreaElement-selectionStart--8dbdde0f54.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltextareaelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltextareaelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLTextAreaElement`

## Reference text

The **`HTMLTextAreaElement`** interface provides properties and methods for manipulating the layout and presentation of [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) elements.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement)

## Instance properties

_Also inherits properties from its parent interface, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [autocomplete](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/autocomplete)
  - : A string that represents the element's [`autocomplete`](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) attribute.
- [cols](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/cols)
  - : A number that represents the element's [`cols`](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) attribute, indicating the visible width of the text area.
- [defaultValue](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/defaultValue)
  - : A string that represents the control's default value, which behaves like the [Node.textContent](Web-API-Node-textContent--bc984df7ef.md) property.
- [dirName](Web-API-HTMLTextAreaElement-dirName--b1674eea03.md)
  - : A string that represents the directionality of the element.
- [disabled](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/disabled)
  - : A boolean that represents the element's [`disabled`](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) attribute, indicating that the control is not available for interaction.
- [form](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/form) *[read-only]*
  - : Returns a reference to the parent form element. If this element is not contained in a form element, it can be the [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attribute of any [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) element in the same document or the value `null`.
- [labels](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/labels) *[read-only]*
  - : Returns a [NodeList](Web-API-NodeList--2c2c092e66.md) of the [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md) elements associated with this element.
- [maxLength](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/maxLength)
  - : A number that represents the element's [`maxlength`](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) attribute, indicating the maximum number of characters the user can enter. This constraint is evaluated only when the value changes.
- [minLength](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/minLength)
  - : A number that represents the element's [`minlength`](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) attribute, indicating the minimum number of characters the user can enter. This constraint is evaluated only when the value changes.
- [name](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/name)
  - : A string that represents the element's [`name`](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) attribute, containing the name of the control.
- [placeholder](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/placeholder)
  - : A string that represents the element's [`placeholder`](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) attribute, containing a hint to the user about what to enter in the control.
- [readOnly](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/readOnly)
  - : A boolean that represents the element's [`readonly`](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) attribute, indicating that the user cannot modify the value of the control.
- [required](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/required)
  - : A boolean that represents the element's [`required`](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) attribute, indicating that the user must specify a value before submitting the form.
- [rows](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/rows)
  - : A number that represents the element's [`rows`](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) attribute, indicating the number of visible text lines for the control.
- [selectionDirection](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/selectionDirection)
  - : A string that represents the direction in which selection occurred. This is `forward` if selection was performed in the start-to-end direction of the current locale, or `backward` for the opposite direction. This can also be `none` if the direction is unknown.
- [selectionEnd](Web-API-HTMLTextAreaElement-selectionEnd--698b0d37ab.md)
  - : A number that represents the index of the end of selected text. If no text is selected, it contains the index of the character that follows the input cursor. On being set, the control behaves as if `setSelectionRange()` had been called with this as the second argument, and `selectionStart` as the first argument.
- [selectionStart](Web-API-HTMLTextAreaElement-selectionStart--8dbdde0f54.md)
  - : A number that represents the index of the beginning of selected text. If no text is selected, it contains the index of the character that follows the input cursor. On being set, the control behaves as if `setSelectionRange()` had been called with this as the first argument and `selectionEnd` as the second argument.
- [textLength](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/textLength) *[read-only]*
  - : Returns the code point length of the control's `value`. Same as reading `value.length`.
- [type](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/type) *[read-only]*
  - : Returns the string `textarea`.
- [validationMessage](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/validationMessage) *[read-only]*
  - : Returns a localized message that describes the validation constraints that the control does not satisfy (if any). This is the empty string if the control is not a candidate for constraint validation (`willValidate` is `false`), or it satisfies its constraints.
- [validity](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/validity) *[read-only]*
  - : Returns the validity state that this element is in.
- [value](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/value)
  - : A string that represents the raw value contained in the control.
- [willValidate](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/willValidate) *[read-only]*
  - : Returns whether the element is a candidate for constraint validation. `false` if any conditions bar it from constraint validation, including its `readOnly` or `disabled` property is `true`.
- [wrap](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/wrap)
  - : A string that represents the element's [`wrap`](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) attribute, indicating how the control wraps text.

## Instance methods

_Also inherits methods from its parent interface, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [checkValidity()](Web-API-HTMLTextAreaElement-checkValidity--4a70e45640.md)
  - : Returns `false` if the element is a candidate for constraint validation, and it does not satisfy its constraints. In this case, it also fires a cancelable `invalid` event at the control. It returns `true` if the control is not a candidate for constraint validation, or if it satisfies its constraints.
- [reportValidity()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/reportValidity)
  - : This method reports the problems with the constraints on the element, if any, to the user. If there are problems, it fires a cancelable `invalid` event at the element, and returns `false`; if there are no problems, it returns `true`.
- [select()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/select)
  - : Selects the contents of the control.
- [setCustomValidity()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/setCustomValidity)
  - : Sets a custom validity message for the element. If this message is not the empty string, then the element is suffering from a custom validity error, and does not validate.
- [setRangeText()](Web-API-HTMLTextAreaElement-setRangeText--0034997ca7.md)
  - : Replaces a range of text in the element with new text.
- [setSelectionRange()](Web-API-HTMLTextAreaElement-setSelectionRange--4a0525a15e.md)
  - : Selects a range of text in the element (but does not focus it).

## Events

_Also inherits events from its parent interface, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

Listen to these events using [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the `oneventname` property of this interface:

- [select](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement/select_event) event
  - : Fires when some text has been selected.
- [selectionchange](Web-API-HTMLTextAreaElement-selectionchange_event--0c53420aae.md) event
  - : Fires when the text selection in a [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) element has been changed.

## Examples

### Autogrowing textarea example

Make a textarea autogrow while typing:

#### JavaScript

```js
function autoGrow(field) {
  if (field.scrollHeight > field.clientHeight) {
    field.style.height = `${field.scrollHeight}px`;
  }
}

document.querySelector("textarea").addEventListener("keyup", (e) => {
  autoGrow(e.target);
});
```

#### CSS

```css
textarea.no-scrollbars {
  overflow: hidden;
  width: 300px;
  height: 100px;
}
```

#### HTML

```html
<fieldset>
  <legend>Your comments</legend>
  <p><textarea class="no-scrollbars"></textarea></p>
</fieldset>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement)

### Insert HTML tags example

Insert some HTML tags in a textarea:

```js live-sample___insert-html
const textArea = document.querySelector("#my-text-area");

function insert(startTag, endTag) {
  const start = textArea.selectionStart;
  const end = textArea.selectionEnd;
  const oldText = textArea.value;

  const prefix = oldText.substring(0, start);
  const inserted = startTag + oldText.substring(start, end) + endTag;
  const suffix = oldText.substring(end);

  textArea.value = `${prefix}${inserted}${suffix}`;

  const newStart = start + startTag.length;
  const newEnd = end + startTag.length;

  textArea.setSelectionRange(newStart, newEnd);
  textArea.focus();
}

function insertURL() {
  const newURL = prompt("Enter the full URL for the link");
  if (newURL) {
    insert(`<a href="${newURL}">`, "</a>");
  } else {
    textArea.focus();
  }
}

const strong = document.querySelector("#format-strong");
const em = document.querySelector("#format-em");
const link = document.querySelector("#format-link");
const code = document.querySelector("#format-code");

strong.addEventListener("click", (e) => insert("<strong>", "</strong>"));
em.addEventListener("click", (e) => insert("<em>", "</em>"));
link.addEventListener("click", (e) => insertURL());
code.addEventListener("click", (e) => insert("<code>", "</code>"));
```

Decorate the span to behave like a link:

```css live-sample___insert-html
.intLink {
  cursor: pointer;
  text-decoration: underline;
  color: blue;
}
```

```html live-sample___insert-html
<p>
  [
  <span class="intLink" id="format-strong"><strong>Bold</strong></span> |
  <span class="intLink" id="format-em"><em>Italic</em></span> |
  <span class="intLink" id="format-link">URL</span> |
  <span class="intLink" id="format-code">code</span> ]
</p>

<p>
  <textarea id="my-text-area" name="myTextArea" rows="10" cols="50">
Lorem ipsum dolor sit amet, consectetur adipiscing elit. Ut facilisis, arcu vitae adipiscing placerat, nisl lectus accumsan nisi, vitae iaculis sem neque vel lectus. Praesent tristique commodo lorem quis fringilla. Sed ac tellus eros. 
  </textarea>
</p>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTextAreaElement)
