---
title: 'MDN — Element: ariaControlsElements property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaControlsElements
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bfd9524ca13637da4730fce011b6b25a7732643eccb4fdbdb510431c21143d97
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 468
---

# MDN — Element: ariaControlsElements property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attribute reflection](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: getAttribute() method](Web-API-Element-getAttribute--fb77ab1e84.md) · [ElementInternals: ariaControlsElements property](Web-API-ElementInternals-ariaControlsElements--2909cf6f7d.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [ARIA: aria-controls attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-controls--636dad82c8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaControlsElements) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/ariacontrolselements/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/ariacontrolselements/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Element.ariaControlsElements`

## Reference text

The **`ariaControlsElements`** property of the [Element](Web-API-Element--269bf6482f.md) interface is an array containing the elements that are controlled by the element it is applied to.
For example, this might be set on a [combobox](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md) to indicate the element that it pops up, or on a [`scrollbar`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-scrollbar_role--cf11673ee3.md) to indicate the ID of the element it controls.

The [`aria-controls`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-controls--636dad82c8.md) topic contains additional information about how the attribute and property should be used.

## Value

An array of subclasses of [HTMLElement](Web-API-HTMLElement--e83df8ee38.md), representing the elements that are controlled by this element.

When read, the returned array is static and read-only.
When written, the assigned array is copied: subsequent changes to the array do not affect the value of the property.

## Description

The property is a flexible alternative to using the [`aria-controls`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-controls--636dad82c8.md) attribute to set the controlled elements.
Unlike `aria-controls`, the elements assigned to this property do not have to have an [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attribute.

The property reflects the [`aria-controls`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-controls--636dad82c8.md) attribute when it is defined, but only for listed reference `id` values that match valid in-scope elements.
If the property is set, then the corresponding attribute is cleared.
For more information about reflected element references and scope see [Reflected element references](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) in the _Reflected attributes_ guide.

## Examples

### Get the controlled elements

This example shows how `ariaControlsElements` can be used to get the controlled elements that were set using `aria-controls`.

#### HTML

The HTML defines first defines a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) element and two [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements, `panel1` and `panel2`, that it controls.
The references to the controlled panels are listed in the button's `aria-controls` attribute.

```html
<button id="toggleButton" aria-controls="panel1 panel2" aria-expanded="false">
  Show Details
</button>

<div class="panel" id="panel1" aria-hidden="true">
  <p>Panel1 opened/closed by button.</p>
</div>

<div class="panel" id="panel2" aria-hidden="true">
  <p>Panel2 opened/closed by button.</p>
</div>
```

```css
.panel {
  display: none; /* Initially hidden */
  border: 1px solid #cccccc;
  padding: 5px;
  margin-top: 5px;
}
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

The code first sets up the panels to be toggled open or hidden based on the [`aria-expanded`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-expanded--f570bf8730.md) attribute of the button.

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

```js
const toggleButton = document.querySelector("#toggleButton");
const panel1 = document.querySelector("#panel1");
const panel2 = document.querySelector("#panel2");

toggleButton.addEventListener("click", () => {
  const isExpanded = toggleButton.getAttribute("aria-expanded") === "true";

  toggleButton.setAttribute("aria-expanded", !isExpanded);
  panel1.style.display = isExpanded ? "none" : "block";
  panel1.setAttribute("aria-hidden", isExpanded); // true when hidden, false when shown.

  panel2.style.display = isExpanded ? "none" : "block";
  panel2.setAttribute("aria-hidden", isExpanded); // true when hidden, false when shown.
});
```

Next the example gets the value of the `aria-controls` attribute with [Element.getAttribute()](Web-API-Element-getAttribute--fb77ab1e84.md) (a string listing the `id` values of the referenced elements).
It then checks whether the `ariaControlsElements` property is supported, and if so, logs its value.
Finally it returns and logs the inner text for each of the controlled elements.

```js
log(`aria-controls: ${toggleButton.getAttribute("aria-controls")}`);
// Feature test for ariaControlsElements
if ("ariaControlsElements" in Element.prototype) {
  // Get ariaControlsElements
  const controlledElements = toggleButton.ariaControlsElements;
  log(`ariaControlsElements: ${controlledElements}`);

  // List innerText for each of the ariaControlsElements
  controlledElements.forEach((controlled) => {
    log(` Controlled element text: ${controlled.textContent.trim()}`);
  });
} else {
  log("element.ariaControlsElements: not supported by browser");
}
```

#### Result

Click the button below to show and hide the panels.
The log shows the original element references, the associated/returned elements, and the inner text of each element.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaControlsElements)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaControlsElements)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaControlsElements)

## See also

- [`aria-controls`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-controls--636dad82c8.md) attribute
- [ElementInternals.ariaControlsElements](Web-API-ElementInternals-ariaControlsElements--2909cf6f7d.md)
- [Reflected element references](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) in the _Attribute reflection_ guide
