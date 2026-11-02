---
title: 'MDN — Element: ariaOwnsElements property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaOwnsElements
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8d0626a3b3e33aaf7b3859cea3d87ed487f3626f59c146fd819fe498288d6803
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 530
---

# MDN — Element: ariaOwnsElements property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attribute reflection](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) · [Element](Web-API-Element--269bf6482f.md) · [ElementInternals: ariaOwnsElements property](Web-API-ElementInternals-ariaOwnsElements--9907d1eb85.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [ARIA: aria-flowto attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-flowto--21831ba161.md) · [ARIA: aria-owns attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-owns--de5d1c397a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaOwnsElements) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/ariaownselements/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/ariaownselements/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Element.ariaOwnsElements`

## Reference text

The **`ariaOwnsElements`** property of the [Element](Web-API-Element--269bf6482f.md) interface is an array containing the element (or elements) that define a visual, functional, or contextual relationship between a parent element that it is applied to, and its child elements.
This is used when the DOM hierarchy cannot be used to represent the relationship, and it would not otherwise be available to assistive technology,

The [`aria-owns`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-owns--de5d1c397a.md) topic contains additional information about how the attribute and property should be used.

## Value

An array of subclasses of [HTMLElement](Web-API-HTMLElement--e83df8ee38.md).

When read, the returned array is static and read-only.
When written, the assigned array is copied: subsequent changes to the array do not affect the value of the property.

## Description

The property is a flexible alternative to using the [`aria-owns`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-owns--de5d1c397a.md) attribute to indicate ownership of an element.
Unlike `aria-owns`, the elements assigned to this property do not have to have an [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attribute.

The property reflects the element's [`aria-owns`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-owns--de5d1c397a.md) attribute when it is defined, but only for listed reference `id` values that match valid in-scope elements.
If the property is set, then the corresponding attribute is cleared.
For more information about reflected element references and scope see [Reflected element references](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) in the _Reflected attributes_ guide.

## Examples

### Get the owned element

This example demonstrates how the `aria-owns` attribute and property are used.

The code defines a menu and its associated submenu in separate and non-nested [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements.
Because these elements are not nested the ownership relationship between the menu and submenu is not captured by the DOM.
Here we provide that information to accessibility tools using the `aria-owns` attribute, but we could also do it using the reflected property.

Note that we could construct a menu where the submenu was nested: the example has been _contrived_ to make it easier to demonstrate a case where the relationship needs to be defined.

#### HTML

The HTML defines [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements for the menu, with `id=parentMenu` and the submenu with `id="subMenu1"`.
We've added a `<div>` in between just to make it even more obvious that there is no direct ownership model defined in the DOM.

The parent menu `<div>` includes the attribute `aria-owns="subMenu1"` to create this ownership relationship.

```html
<div class="menu" id="parentMenu" role="menubar" aria-owns="subMenu1">
  Top level menu (hover over)
</div>

<div>Some other element</div>

<div class="submenu" id="subMenu1" role="menu">
  <a href="#" role="menuitem">Menu item 1</a>
  <a href="#" role="menuitem">Menu item 2</a>
  <a href="#" role="menuitem">Menu item 3</a>
</div>
```

#### CSS

The CSS styles the menu and submenu, and displays the submenu when the menu is hovered over.

```css
.menu {
  position: relative;
  display: inline-block;
  color: purple;
}

.submenu {
  display: none;
  position: absolute;
  background-color: #f9f9f9;
  min-width: 160px;
  box-shadow: 0px 6px 14px 0px rgb(0 0 0 / 0.2);
  z-index: 1;
  top: 20px;
  left: 0;
}

.menu:hover ~ .submenu {
  display: block;
}

.submenu a {
  color: black;
  padding: 12px 16px;
  text-decoration: none;
  display: block;
}

.submenu a:hover {
  background-color: #f1f1f1;
}
```

```html hidden
<pre id="log"></pre>
```

```css hidden
#log {
  height: 80px;
  overflow: scroll;
  padding: 0.5rem;
  margin: 5px;
  border: 1px solid black;
}
```

#### JavaScript

The code first checks whether the `ariaOwnsElements` is supported.
If it is, we log the attribute, the elements in the property, and the `id` value for each element.

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

```js
// Feature test for ariaOwnsElements
if ("ariaOwnsElements" in Element.prototype) {
  const parentMenu = document.querySelector("#parentMenu");
  log(`parentMenu.getAttribute(): ${parentMenu.getAttribute("aria-owns")}`);
  log(`parentMenu.ariaOwnsElements: ${parentMenu.ariaOwnsElements}`);
  parentMenu.ariaOwnsElements?.forEach((elem) => {
    log(`  id: ${elem.id}`);
  });
} else {
  log("element.ariaOwnsElements: not supported by browser");
}
```

#### Result

The result of running the code is shown below.
The log shows that the relationship defined using the `aria-owns` attribute is reflected in the `ariaOwnsElements` property (elements in the array match the attribute element references).

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaOwnsElements)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaOwnsElements)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaOwnsElements)

## See also

- [`aria-owns`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-flowto--21831ba161.md) attribute
- [ElementInternals.ariaOwnsElements](Web-API-ElementInternals-ariaOwnsElements--9907d1eb85.md)
- [Reflected element references](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) in the _Attribute reflection_ guide.
