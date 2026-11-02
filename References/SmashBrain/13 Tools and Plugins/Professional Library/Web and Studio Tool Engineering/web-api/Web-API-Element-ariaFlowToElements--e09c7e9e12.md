---
title: 'MDN — Element: ariaFlowToElements property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaFlowToElements
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 384aa1c44d7cf16ae1220d663f4e73dfd1872157a23c2ee0958955f29e3de4ce
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 472
---

# MDN — Element: ariaFlowToElements property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attribute reflection](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) · [Element](Web-API-Element--269bf6482f.md) · [ElementInternals: ariaFlowToElements property](Web-API-ElementInternals-ariaFlowToElements--8fd367d19a.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [ARIA: aria-flowto attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-flowto--21831ba161.md) · [`<div>` HTML content division element](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaFlowToElements) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/ariaflowtoelements/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/ariaflowtoelements/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Element.ariaFlowToElements`

## Reference text

The **`ariaFlowToElements`** property of the [Element](Web-API-Element--269bf6482f.md) interface is an array containing the element (or elements) that provide an alternate reading order of content, overriding the general default reading order at the user's discretion.
If just one element is provided this is the next element in the reading order.
If multiple elements are provided, then each element represents a possible path that should be offered to the user for selection.

The [`aria-flowto`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-flowto--21831ba161.md) topic contains additional information about how the attribute and property should be used.

## Value

An array of subclasses of [HTMLElement](Web-API-HTMLElement--e83df8ee38.md).

When read, the returned array is static and read-only.
When written, the assigned array is copied: subsequent changes to the array do not affect the value of the property.

## Description

The property is a flexible alternative to using the [`aria-flowto`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-flowto--21831ba161.md) attribute to set an alternative reading order.
Unlike `aria-flowto`, the elements assigned to this property do not have to have an [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attribute.

The property reflects the element's [`aria-flowto`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-flowto--21831ba161.md) attribute when it is defined, but only for listed reference `id` values that match valid in-scope elements.
If the property is set, then the corresponding attribute is cleared.
For more information about reflected element references and scope see [Reflected element references](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) in the _Reflected attributes_ guide.

## Examples

### Get the flow-to element

This example demonstrates the normal flow through three elements `section1`, `section2`, `section3` in order, and an alternative order that jumps from `section1` to `section3`, and back again.
Note that the example is illustrative unless you have accessibility tools running: we don't actually follow this alternate path.

#### HTML

The HTML defines three [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements that define sections, with a class `"section"`, and `id` values: `section1`, `section2`, and `section3`.
Each section has a normal flow defined by it's order, starting from `section1` and ending at `section3`.
An alternative flow is defined in sections 1 and 3 using the `aria-flowto` attribute.

```html hidden
<pre id="log"></pre>
```

```css hidden
#log {
  height: 200px;
  overflow: scroll;
  padding: 0.5rem;
  margin: 5px;
  border: 1px solid black;
}
```

```html
<div id="section1" class="section" aria-flowto="section3">
  <h2>Section 1</h2>
  <p>First section in normal flow. Section 3 is alternate flow.</p>
  <a href="#section2">Jump to Section 2 (normal flow)</a>
</div>

<div id="section2" class="section">
  <h2>Section 2</h2>
  <p>Second section in normal flow.</p>
  <a href="#section3">Jump to Section 3 (normal flow)</a>
</div>

<div id="section3" class="section" aria-flowto="section1">
  <h2>Section 3</h2>
  <p>
    Third section in normal flow (end of flow). Section 1 is alternate flow.
  </p>
</div>
```

#### JavaScript

The code first checks whether the `ariaFlowToElements` is supported, and if so, logs its value.
It then iterates through the sections, logging the section `id`, `aria-flowto` attribute value, and `ariaFlowToElements` property value.

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

```js
// Feature test for ariaFlowToElements
if ("ariaFlowToElements" in Element.prototype) {
  const sections = document.querySelectorAll(".section");
  sections.forEach((sectionDivElement) => {
    log(`${sectionDivElement.id}`);
    log(` aria-flowto: ${sectionDivElement.getAttribute("aria-flowto")}`);
    log(" ariaFlowToElements:");
    // Get the ids of each of the elements in the array
    sectionDivElement.ariaFlowToElements?.forEach((elem) => {
      log(`  id: ${elem.id}`);
    });
  });
} else {
  log("element.ariaFlowToElements: not supported by browser");
}
```

#### Result

The log below shows each of the sections (identified by `id`) and the corresponding flow-to element ids that might be selected by accessibility tools.
We note here that the attribute and property identify the same flow-to elements.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaFlowToElements)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaFlowToElements)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaFlowToElements)

## See also

- [`aria-flowto`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-flowto--21831ba161.md) attribute
- [ElementInternals.ariaFlowToElements](Web-API-ElementInternals-ariaFlowToElements--8fd367d19a.md)
- [Reflected element references](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) in the _Attribute reflection_ guide.
