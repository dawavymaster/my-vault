---
title: 'MDN — HTMLInputElement: value property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/value
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4833dba29a49ded396b162692d5abb767646dbc0e6e7d5d8fa3fa37376d57ffc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 154
---

# MDN — HTMLInputElement: value property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: keyup event](Web-API-Element-keyup_event--239c5a6572.md) · [HTMLElement: change event](Web-API-HTMLElement-change_event--3e16bb6ca6.md) · [HTMLElement: innerText property](Web-API-HTMLElement-innerText--7175173c90.md) · [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) · [HTMLInputElement: valueAsDate property](Web-API-HTMLInputElement-valueAsDate--527c2d390c.md) · [HTMLInputElement: valueAsNumber property](Web-API-HTMLInputElement-valueAsNumber--fa0cb84dab.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/value) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/value/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/value/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLInputElement.value`

## Reference text

The **`value`** property of the [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) interface represents the current value of the [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element as a string.

This property can also be set directly, for example to set a default value based on some condition.

## Value

A string specifying the default value of the [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element.

## Examples

### Retrieving a text input's value

In this example, the log displays the current value as the user enters data into the input.

#### HTML

We include an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) and an associated [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md), with a [pre](../web-html/Web-HTML-Reference-Elements-pre--104b655c5c.md) container for our output.

```html
<label for="given-name">Your name:</label>

<input name="given-name" id="given-name" />

<pre id="log"></pre>
```

#### JavaScript

The `<pre>` element's [innerText](Web-API-HTMLElement-innerText--7175173c90.md) is updated to the current value of the `<input>` every time a [keyup](Web-API-Element-keyup_event--239c5a6572.md) event is fired.

```js
const logElement = document.getElementById("log");
const inputElement = document.getElementById("given-name");

inputElement.addEventListener("keyup", () => {
  logElement.innerText = `Name: ${inputElement.value}`;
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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/value)

### Retrieving a color value

This example demonstrates that the `value` property with an `<input>` of type [color](../web-html/Web-HTML-Reference-Elements-input-color--1d5881e49e.md).

#### HTML

We include an `<input>` of type `color`:

```html
<label for="color">Pick a color:</label>

<input name="color" id="color" type="color" />

<pre id="log"></pre>
```

#### JavaScript

The `<pre>` element's [innerText](Web-API-HTMLElement-innerText--7175173c90.md) is updated with the default color value (`#000000`) and then updated every time a [change](Web-API-HTMLElement-change_event--3e16bb6ca6.md) event is fired.

```js
const logElement = document.getElementById("log");
const inputElement = document.getElementById("color");

logElement.innerText = `Color: ${inputElement.value}`;

inputElement.addEventListener("change", () => {
  logElement.innerText = `Color: ${inputElement.value}`;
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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/value)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/value)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/value)

## See also

- [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)
- [HTMLInputElement.valueAsDate](Web-API-HTMLInputElement-valueAsDate--527c2d390c.md)
- [HTMLInputElement.valueAsNumber](Web-API-HTMLInputElement-valueAsNumber--fa0cb84dab.md)
