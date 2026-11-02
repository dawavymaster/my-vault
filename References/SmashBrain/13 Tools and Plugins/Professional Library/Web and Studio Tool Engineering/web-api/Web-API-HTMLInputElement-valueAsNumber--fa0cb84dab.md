---
title: 'MDN — HTMLInputElement: valueAsNumber property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/valueAsNumber
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 20d32a8af1e97c1c0f4b533773d4feff129a04d0018236da19cf66a6b1efb752
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 205
---

# MDN — HTMLInputElement: valueAsNumber property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement: change event](Web-API-HTMLElement-change_event--3e16bb6ca6.md) · [HTMLElement: innerText property](Web-API-HTMLElement-innerText--7175173c90.md) · [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) · [HTMLInputElement: value property](Web-API-HTMLInputElement-value--91e567f694.md) · [HTMLInputElement: valueAsDate property](Web-API-HTMLInputElement-valueAsDate--527c2d390c.md) · [`<input>` HTML input element](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/valueAsNumber) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/valueasnumber/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/valueasnumber/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLInputElement.valueAsNumber`

## Reference text

The **`valueAsNumber`** property of the [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) interface represents the current value of the [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element as a number or `NaN` if converting to a numeric value is not possible.

This property can also be set directly, for example to set a default numeric value based on some condition.

## Value

A number that represents the value of the element or `NaN` if numeric conversion is impossible.

## Examples

### Retrieving a number value

In this example, the log displays the current value of the [number](../web-html/Web-HTML-Reference-Elements-input-number--8d2a0c8992.md) input when changed.

#### HTML

We include an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) of type `number` and an associated [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md), with a [pre](../web-html/Web-HTML-Reference-Elements-pre--104b655c5c.md) container for our output.

```html
<label for="number">Pick a number between 1 and 10:</label>

<input name="number" id="number" min="1" max="10" type="number" />

<pre id="log"></pre>
```

#### JavaScript

The `<pre>` element's [innerText](Web-API-HTMLElement-innerText--7175173c90.md) is updated to the current value of the `<input>` every time a [change](Web-API-HTMLElement-change_event--3e16bb6ca6.md) event is fired.

```js
const logElement = document.getElementById("log");
const inputElement = document.getElementById("number");

inputElement.addEventListener("change", () => {
  logElement.innerText = `Number: ${inputElement.valueAsNumber}`;
});
```

```css hidden
#log {
  height: 20px;
  padding: 0.5rem;
  background-color: #ededed;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/valueAsNumber)

If you delete the number in the widget, the result is `NaN`.

### Retrieving a date value as a number

This example demonstrates the `valueAsNumber` property of an `<input>` with type [datetime-local](../web-html/Web-HTML-Reference-Elements-input-datetime-local--f36cc14d83.md).

#### HTML

We include an `<input>` of type `datetime-local`:

```html
<label for="date">Pick a date and time:</label>

<input name="date" id="date" type="datetime-local" />

<pre id="log"></pre>
```

#### JavaScript

When no date or time is selected, the empty string resolves to `NaN`. Each time a selection is made, a [change](Web-API-HTMLElement-change_event--3e16bb6ca6.md) event is fired, updating the `<pre>` content showing the [HTMLInputElement.value](Web-API-HTMLInputElement-value--91e567f694.md) of the form control compared to that value as a number.

```js
const logElement = document.getElementById("log");
const inputElement = document.getElementById("date");

logElement.innerText = `Initial value: ${inputElement.valueAsNumber}`;

inputElement.addEventListener("change", () => {
  const d = new Date(inputElement.valueAsNumber);
  logElement.innerText = `${inputElement.value} resolves to ${inputElement.valueAsNumber}, \nwhich is ${d.toDateString()} at ${d.toTimeString()}`;
});
```

```css hidden
#log {
  height: 20px;
  padding: 0.5rem;
  background-color: #ededed;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/valueAsNumber)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/valueAsNumber)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/valueAsNumber)

## See also

- [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)
- [HTMLInputElement.value](Web-API-HTMLInputElement-value--91e567f694.md)
- [HTMLInputElement.valueAsDate](Web-API-HTMLInputElement-valueAsDate--527c2d390c.md)
