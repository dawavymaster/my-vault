---
title: 'MDN — HTMLInputElement: valueAsDate property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/valueAsDate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 565cd555088a6d375cab93ddec60818d043d684270ba4ec22f1f02f4e1044903
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 517
---

# MDN — HTMLInputElement: valueAsDate property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [HTMLElement: change event](Web-API-HTMLElement-change_event--3e16bb6ca6.md) · [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) · [HTMLInputElement: value property](Web-API-HTMLInputElement-value--91e567f694.md) · [HTMLInputElement: valueAsNumber property](Web-API-HTMLInputElement-valueAsNumber--fa0cb84dab.md) · [`<input>` HTML input element](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/valueAsDate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/valueasdate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlinputelement/valueasdate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLInputElement.valueAsDate`

## Reference text

The **`valueAsDate`** property of the [HTMLInputElement](Web-API-HTMLInputElement--598ee3757d.md) interface represents the current value of the [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element as a [Date](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md), or `null` if conversion is not possible.

This property can also be set directly, for example to set a default date based on some condition. If the provided value is neither `null` nor a `Date` object, a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) is thrown. If the provided value is `null` or an [invalid date](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md), the input value is set to the empty string.

This property always returns `null` when accessed on an input that isn't date- or time-based. When setting this property on such an input, an `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md) is thrown.

## Value

A [Date](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) object or `null` if a conversion is impossible. The date returned should always be interpreted as a UTC time—for example, using methods like `getUTCDate()` instead of `getDate()`. If you are not careful, the result may be off by 1—for example, if the user lives in a negative UTC offset (the US, for example), then interpreting the date as a local date will result in the previous day from what the user selected.

The [`month`](../web-html/Web-HTML-Reference-Elements-input-month--aac761fc8f.md), [`date`](../web-html/Web-HTML-Reference-Elements-input-date--7151c95cc1.md), and [`week`](../web-html/Web-HTML-Reference-Elements-input-week--0fe8b03d83.md) input types return a UTC date that represents the first instant of the inputted time span—that is, they are always midnight in UTC. For `month`, the date is the first day of the month. For `week`, the date is the Monday of the week. The [`time`](../web-html/Web-HTML-Reference-Elements-input-time--377fc4fbeb.md) input type always has the date set to `1970-01-01`.

The [`datetime-local`](../web-html/Web-HTML-Reference-Elements-input-datetime-local--f36cc14d83.md) input type does not support the `valueAsDate` property, because it represents a date and time in the local time zone (a [wall clock time](../web-javascript/Web-JavaScript-Reference-Global_Objects-Temporal-PlainDateTime--6561d8d7ee.md)), but `Date` objects represent an absolute point in time. However, some browsers may provide a non-standard implementation. [WHATWG is working on integrating](https://github.com/whatwg/html/issues/10882) the [Temporal](../web-javascript/Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md) API with the date/time inputs to account for this use case.

## Examples

### Retrieving a date value

This example demonstrates accessing the `valueAsDate` property on an `<input>` of type [week](../web-html/Web-HTML-Reference-Elements-input-week--0fe8b03d83.md).

#### HTML

We include an `<input>` of type `week`:

```html
<label for="date">Pick a date and time:</label>

<input name="date" id="date" type="week" />

<pre id="log"></pre>
```

#### JavaScript

When no date or time is selected, the empty input resolves to `null`. Each time a selection is made, a [change](Web-API-HTMLElement-change_event--3e16bb6ca6.md) event is fired, updating the `<pre>` content showing the [HTMLInputElement.value](Web-API-HTMLInputElement-value--91e567f694.md) of the form control compared to that value as a date.

```js
const logElement = document.getElementById("log");
const inputElement = document.getElementById("date");

logElement.innerText = `Initial value: ${inputElement.valueAsDate}`;

inputElement.addEventListener("change", () => {
  logElement.innerText = `${inputElement.value} resolves to ${inputElement.valueAsDate}`;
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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/valueAsDate)

### Using Date methods

This example demonstrates applying [Date](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) methods directly to the `valueAsDate` property of an `<input>` of type [date](../web-html/Web-HTML-Reference-Elements-input-date--7151c95cc1.md).

#### HTML

We include an `<input>` of type `date`:

```html
<label for="date2">Pick a date:</label>

<input name="date2" id="date2" type="date" />

<pre id="log"></pre>
```

#### JavaScript

When no date is selected, the empty string resolves to `null`. Each time a selection is made, a [change](Web-API-HTMLElement-change_event--3e16bb6ca6.md) event is fired. We then populate the log with the date selected, formatted using the `Date` object's [toLocaleDateString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/prototype/toLocaleDateString) method.

```js
const logElement = document.getElementById("log");
const inputElement = document.getElementById("date2");
const options = {
  weekday: "long",
  year: "numeric",
  month: "long",
  day: "numeric",
};

logElement.innerText = `Initial value: ${inputElement.valueAsDate}`;

inputElement.addEventListener("change", () => {
  if (inputElement.valueAsDate !== null) {
    logElement.innerText = `You selected ${inputElement.valueAsDate.toLocaleDateString("en-US", options)}`;
  } else {
    logElement.innerText = `${inputElement.value} resolves to ${inputElement.valueAsDate}`;
  }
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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/valueAsDate)

The date may be a day off due to your local timezone.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/valueAsDate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/valueAsDate)

## See also

- [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md)
- [HTMLInputElement.value](Web-API-HTMLInputElement-value--91e567f694.md)
- [HTMLInputElement.valueAsNumber](Web-API-HTMLInputElement-valueAsNumber--fa0cb84dab.md)
