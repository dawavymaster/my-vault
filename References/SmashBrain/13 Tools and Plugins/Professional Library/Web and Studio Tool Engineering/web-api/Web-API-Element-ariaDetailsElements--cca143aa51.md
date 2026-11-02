---
title: 'MDN — Element: ariaDetailsElements property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaDetailsElements
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1b082f930539f795ba180e596609571e123d58bc17c15c68bb9ce245ff396eae
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 395
---

# MDN — Element: ariaDetailsElements property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attribute reflection](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: ariaDescribedByElements property](Web-API-Element-ariaDescribedByElements--57840b56b6.md) · [Element: getAttribute() method](Web-API-Element-getAttribute--fb77ab1e84.md) · [ElementInternals: ariaDetailsElements property](Web-API-ElementInternals-ariaDetailsElements--e5bb73f7b3.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaDetailsElements) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/ariadetailselements/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/ariadetailselements/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Element.ariaDetailsElements`

## Reference text

The **`ariaDetailsElements`** property of the [Element](Web-API-Element--269bf6482f.md) interface is an array containing the element (or elements) that provide an accessible details for the element it is applied to.
The accessible details are similar to the accessible description (see [ariaDescribedByElements](Web-API-Element-ariaDescribedByElements--57840b56b6.md)), but provides more verbose information.

The [`aria-details`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-details--57f78f3e94.md) topic contains additional information about how the attribute and property should be used.

## Value

An array of subclasses of [HTMLElement](Web-API-HTMLElement--e83df8ee38.md).
The inner text of these elements can be joined with spaces to get the accessible details.

When read, the returned array is static and read-only.
When written, the assigned array is copied: subsequent changes to the array do not affect the value of the property.

## Description

The property is a flexible alternative to using the [`aria-details`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-details--57f78f3e94.md) attribute to set the accessible details information.
Unlike `aria-details`, the elements assigned to this property do not have to have an [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attribute.

The property reflects the element's [`aria-details`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-details--57f78f3e94.md) attribute when it is defined, but only for listed reference `id` values that match valid in-scope elements.
If the property is set, then the corresponding attribute is cleared.
For more information about reflected element references and scope see [Reflected element references](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) in the _Reflected attributes_ guide.

## Examples

### Get the accessible details

This example shows how `ariaDetailsElements` can be used to get the information defined using the `aria-details` attribute in HTML.

#### HTML

The HTML defines two [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) elements and references their ids in the `aria-details` attribute of a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md).

```html
<button aria-details="details1 details2">Button text</button>
…
<span id="details1">Details 1 information about the element.</span>
<span id="details2">Details 2 information about the element.</span>
```

```html hidden
<pre id="log"></pre>
```

```css hidden
#log {
  height: 70px;
  overflow-x: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

#### JavaScript

The code below first logs the value of the `aria-details` attribute from [Element.getAttribute()](Web-API-Element-getAttribute--fb77ab1e84.md) (a string listing the `id` values of the referenced elements).
It then checks whether the `ariaDetailsElements` is supported, and if so, logs its value.
Finally it returns the accessible string, calculated by iterating through the returned elements and concatenating their inner text.

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

```js
const buttonElement = document.querySelector("button");
log(`aria-details: ${buttonElement.getAttribute("aria-details")}`);
// Feature test for ariaDetailsElements
if ("ariaDetailsElements" in Element.prototype) {
  // Get ariaDetailsElements
  const buttonElements = buttonElement.ariaDetailsElements;
  log(`ariaDetailsElements: ${buttonElements}`);

  // Accessible details from ariaDetailsElements
  const text = buttonElements.map((e) => e.textContent.trim()).join(" ");
  log(`Accessible details: ${text.trim()}`);
} else {
  log("element.ariaDetailsElements: not supported by browser");
}
```

#### Result

The log below shows the original element references, the associated/returned elements, and the accessible details.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaDetailsElements)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaDetailsElements)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaDetailsElements)

## See also

- [`aria-details`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-details--57f78f3e94.md) attribute
- [ElementInternals.ariaDetailsElements](Web-API-ElementInternals-ariaDetailsElements--e5bb73f7b3.md)
- [Reflected element references](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) in the _Attribute reflection_ guide.
