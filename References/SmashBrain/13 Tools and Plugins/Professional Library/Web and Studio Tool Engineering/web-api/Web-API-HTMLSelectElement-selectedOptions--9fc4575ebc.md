---
title: 'MDN — HTMLSelectElement: selectedOptions property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/selectedOptions
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b7e8d7b944612908d022362a78402740eb0ef80290c2cb711353d3b1f24f28d2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 287
---

# MDN — HTMLSelectElement: selectedOptions property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Other form controls](../learn_web_development/Learn_web_development-Extensions-Forms-Other_form_controls--1d09748074.md) · [Element: click event](Web-API-Element-click_event--d744aafd10.md) · [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) · [HTMLOptionElement](Web-API-HTMLOptionElement--4ba0b7c600.md) · [HTMLSelectElement](Web-API-HTMLSelectElement--eeb1de120f.md) · [`<button>` HTML button element](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/selectedOptions) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlselectelement/selectedoptions/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlselectelement/selectedoptions/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLSelectElement.selectedOptions`

## Reference text

The **read-only** [HTMLSelectElement](Web-API-HTMLSelectElement--eeb1de120f.md) property
**`selectedOptions`** contains a list of the
[option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) elements contained within the [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md)
element that are currently selected. The list of selected options is an
[HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) object with one entry per currently selected option.

An option is considered selected if it has an [HTMLOptionElement.selected](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptionElement/selected)
attribute.

## Value

An [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) which lists every currently selected
[HTMLOptionElement](Web-API-HTMLOptionElement--4ba0b7c600.md) which is either a child of the
[HTMLSelectElement](Web-API-HTMLSelectElement--eeb1de120f.md) or of an [HTMLOptGroupElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptGroupElement) within the
`<select>` element.

In other words, any option contained within the `<select>` element may
be part of the results, but option groups are not included in the list.

If no options are currently selected, the collection is empty and returns a
[length](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCollection/length) of 0.

## Examples

In this example, a [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element with a number of options is used
to let the user order various food items.

### HTML

The HTML that creates the selection box and the [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) elements
representing each of the food choices looks like this:

```html
<label for="foods">What do you want to eat?</label><br />
<select id="foods" name="foods" size="7" multiple>
  <option value="1">Burrito</option>
  <option value="2">Cheeseburger</option>
  <option value="3">Double Bacon Burger Supreme</option>
  <option value="4">Pepperoni Pizza</option>
  <option value="5">Taco</option>
</select>
<br />
<button name="order" id="order">Order Now</button>
<p id="output"></p>
```

The `<select>` element is set to allow multiple items to be selected,
and it is 7 rows tall. Note also the [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md), whose role it is to
trigger fetching the [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) of selected elements using the
`selected` property.

### JavaScript

The JavaScript code that establishes the event handler for the button, as well as the
event handler itself, looks like this:

```js
let orderButton = document.getElementById("order");
let itemList = document.getElementById("foods");
let outputBox = document.getElementById("output");

orderButton.addEventListener("click", () => {
  let collection = itemList.selectedOptions;
  let output = "";

  for (let i = 0; i < collection.length; i++) {
    if (output === "") {
      output = "Your order for the following items has been placed: ";
    }
    output += collection[i].label;

    if (i === collection.length - 2 && collection.length < 3) {
      output += " and ";
    } else if (i < collection.length - 2) {
      output += ", ";
    } else if (i === collection.length - 2) {
      output += ", and ";
    }
  }

  if (output === "") {
    output = "You didn't order anything!";
  }

  outputBox.textContent = output;
});
```

This script sets up a [click](Web-API-Element-click_event--d744aafd10.md) event listener on the "Order Now" button. When
clicked, the event handler fetches the list of selected options using
`selectedOptions`, then iterates over the options in the list. A string is
constructed to list the ordered items, with logic to build the list using proper English
grammar rules (including a [serial comma](https://en.wikipedia.org/wiki/Serial_comma)).

### Result

The resulting content looks like this in action:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/selectedOptions)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/selectedOptions)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/selectedOptions)

## See also

- [Drop-down controls](../learn_web_development/Learn_web_development-Extensions-Forms-Other_form_controls--1d09748074.md)
