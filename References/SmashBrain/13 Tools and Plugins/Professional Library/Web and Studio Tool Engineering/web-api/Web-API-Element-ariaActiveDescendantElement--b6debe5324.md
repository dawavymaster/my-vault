---
title: 'MDN — Element: ariaActiveDescendantElement property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaActiveDescendantElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a8fd43ac8ab2a62c53bcfae644416ab609a80ba871f178f9e4e049aeb8243ff2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 418
---

# MDN — Element: ariaActiveDescendantElement property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attribute reflection](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: getAttribute() method](Web-API-Element-getAttribute--fb77ab1e84.md) · [Element: ariaActiveDescendantElement property](Web-API-ElementInternals-ariaActiveDescendantElement--bd3fdaad0d.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [ARIA: aria-activedescendant attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-activedescendant--8f737cc3cc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaActiveDescendantElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/ariaactivedescendantelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/ariaactivedescendantelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Element.ariaActiveDescendantElement`

## Reference text

The **`ariaActiveDescendantElement`** property of the [Element](Web-API-Element--269bf6482f.md) interface represents the current active element when focus is on a [`composite`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-composite_role--344a14b002.md) widget, [`combobox`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md), [`textbox`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md), [`group`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md), or [`application`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-application_role--5ff7d5b83b.md).

The [`aria-activedescendant`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-activedescendant--8f737cc3cc.md) topic contains additional information about how the attribute and property should be used.

## Value

A subclass of [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) that represents the active descendant, or `null` if there is no active descendant.

## Description

The property is a flexible alternative to using the [`aria-activedescendant`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-activedescendant--8f737cc3cc.md) attribute.
Unlike `aria-activedescendant`, the element assigned to this property does not have to have an [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attribute.

The property reflects the element's [`aria-activedescendant`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-errormessage--f73e8c1eda.md) attribute when it is defined, but only for reference `id` values that match valid in-scope elements.
If the property is set, then the corresponding attribute is cleared.
For more information about reflected element references and scope see [Reflected element references](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) in the _Reflected attributes_ guide.

## Examples

### Get the active descendant

This example shows how `ariaActiveDescendantElement` can be used to get the current active descendant.

#### HTML

The HTML defines a listbox for selecting different kinds of streets, consisting of a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element with the [`listbox` role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md) and nested `<div>` items for each of the options.
The active descendant is initially set to the element with `id` of `avenue` using `aria-activedescendant`.

```html
<div id="streetType" role="listbox" aria-activedescendant="avenue">
  <div>Street</div>
  <div id="avenue">Avenue</div>
  <div>Lane</div>
</div>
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

The code below first checks whether the `ariaActiveDescendantElement` is supported.
It the property is supported the code then logs the value of `aria-activedescendant` (the `id` of the referenced element) using [Element.getAttribute()](Web-API-Element-getAttribute--fb77ab1e84.md), the property element, and the element's text content.

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

```js
// Feature test for ariaActiveDescendantElement
if ("ariaActiveDescendantElement" in Element.prototype) {
  log(`getAttribute(): ${streetType.getAttribute("aria-activedescendant")}`);
  log(`ariaActiveDescendantElement: ${streetType.ariaActiveDescendantElement}`);
  log(`text: ${streetType.ariaActiveDescendantElement?.textContent.trim()}`);
} else {
  log("ariaActiveDescendantElement not supported by browser");
}
```

#### Result

The log below shows the output of the above code.
The value returned from the `aria-activedescendant` property should be `"avenue"`, the associated element should be a `HTMLDivElement` element, and the text in that element should be `Avenue`.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaActiveDescendantElement)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaActiveDescendantElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaActiveDescendantElement)

## See also

- [`aria-activedescendant`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-activedescendant--8f737cc3cc.md) attribute
- [ElementInternals.ariaActiveDescendantElement](Web-API-ElementInternals-ariaActiveDescendantElement--bd3fdaad0d.md)
- [Reflected element references](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) in the _Attribute reflection_ guide.
