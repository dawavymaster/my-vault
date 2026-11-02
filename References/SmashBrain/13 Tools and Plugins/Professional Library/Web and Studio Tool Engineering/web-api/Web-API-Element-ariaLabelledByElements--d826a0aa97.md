---
title: 'MDN — Element: ariaLabelledByElements property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaLabelledByElements
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2c1d548ecd136b1db879fb43e8ff7dfd58c79205ec00ed15328553470839e395
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 564
---

# MDN — Element: ariaLabelledByElements property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attribute reflection](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: getAttribute() method](Web-API-Element-getAttribute--fb77ab1e84.md) · [ElementInternals: ariaLabelledByElements property](Web-API-ElementInternals-ariaLabelledByElements--3e8ffa6817.md) · [ARIA: aria-labelledby attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) · [`<div>` HTML content division element](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaLabelledByElements) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/arialabelledbyelements/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/arialabelledbyelements/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Element.ariaLabelledByElements`

## Reference text

The **`ariaLabelledByElements`** property of the [Element](Web-API-Element--269bf6482f.md) interface is an array containing the element (or elements) that provide an accessible name for the element it is applied to.

The property reflects [`aria-labelledby`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) (in some circumstances) and is similarly intended to provide a label for elements that don't have a standard method for defining their accessible name.
The main difference is that the property can be used to provide label text from elements that don't have an `id`, and takes precedence over all other methods of setting the ARIA label.

## Value

An array of elements.
The inner text of these elements can be joined with spaces to get the accessible name.

When read, the returned array is static and read-only.
When written, the assigned array is copied: subsequent changes to the array do not affect the value of the property.

## Description

The property is a flexible alternative to using the [`aria-labelledby`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) attribute to set the accessible name.
Unlike `aria-labelledby`, the elements assigned to this property do not have to have an [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attribute.

For example, this might be used to label a container element, such as a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) or [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) (provided it has been given an [appropriate ARIA role](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md)).
The property takes precedence over other mechanisms for providing an accessible name for elements, and may therefore also be used to provide a name for elements that would normally get it from their inner content or from an associated element such as a label.

The property reflects the element's [`aria-labelledby`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) attribute when it is defined, but only for listed reference `id` values that match valid in-scope elements.
If the property is set, then the corresponding attribute is cleared.
For more information about reflected element references and scope see [Reflected element references](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) in the _Reflected attributes_ guide.

See [`aria-labelledby`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) for additional information about how the attribute and property should be used.

## Examples

### Get the accessible name

This example shows how `ariaLabelledByElements` can be used to get an ARIA label defined using `aria-labelledby`.

#### HTML

The HTML defines two [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) elements and references their ids in the `aria-labelledby` attribute of an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md).
The accessible name of the `<input>` is the concatenation of the inner text of the two referenced elements, separated by a space.

```html
<span id="label_1">Street name</span>
<input aria-labelledby="label_1 label_2" />
<span id="label_2">(just the name, no "Street" or "Road" or "Place")</span>
```

```html hidden
<pre id="log"></pre>
```

```css hidden
#log {
  height: 70px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

#### JavaScript

The code below first logs the value of the `aria-labelledby` attribute from [Element.getAttribute()](Web-API-Element-getAttribute--fb77ab1e84.md) (a string listing the `id` values of the referenced elements).
It then checks whether the `ariaLabelledByElements` is supported, and if so, logs its value.
Finally it returns the accessible string, calculated by iterating through the elements and concatenating their inner text.

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

```js
const inputElement = document.querySelector("input");
log(`aria-labelledby: ${inputElement.getAttribute("aria-labelledby")}`);
// Feature test for ariaLabelledByElements
if ("ariaLabelledByElements" in Element.prototype) {
  // Get ariaLabelledByElements
  const labelElements = inputElement.ariaLabelledByElements;
  log(`ariaLabelledByElements: ${labelElements}`);

  // Log inner text of elements to get accessible name
  const text = labelElements.map((e) => e.textContent.trim()).join(" ");
  log(`Accessible name: ${text.trim()}`);
} else {
  log("element.ariaLabelledByElements: not supported by browser");
}
```

#### Result

The log below shows the original element references, the associated/returned elements, and the accessible name.
Note that the example doesn't do anything with text entered into the street name `<input>`.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaLabelledByElements)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaLabelledByElements)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaLabelledByElements)

## See also

- [`aria-labelledby`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md) attribute
- [ElementInternals.ariaLabelledByElements](Web-API-ElementInternals-ariaLabelledByElements--3e8ffa6817.md)
- [Reflected element references](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) in the _Attribute reflection_ guide.
