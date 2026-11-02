---
title: MDN — `<slot>` HTML web component slot element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/slot
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2e010e1fea2be531fe4964a748c609f9e29f56bd09797e5cef521a46be4466c8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 572
---

# MDN — `<slot>` HTML web component slot element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: attachShadow() method](../web-api/Web-API-Element-attachShadow--bf9aad782b.md) · [Element: slot property](../web-api/Web-API-Element-slot--1ead5e3c51.md) · [HTMLSlotElement](../web-api/Web-API-HTMLSlotElement--1cfefa2487.md) · [HTMLSlotElement: slotchange event](../web-api/Web-API-HTMLSlotElement-slotchange_event--2bd37bf471.md) · [Web Components](../web-api/Web-API-Web_components--580fd5e452.md) · [Using templates and slots](../web-api/Web-API-Web_components-Using_templates_and_slots--35b78cee69.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/slot) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/slot/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/slot/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.slot`

## Reference text

The **`<slot>`** [HTML](Web-HTML--861c0fcac6.md) element is a placeholder inside a [Web Component](../web-api/Web-API-Web_components--580fd5e452.md) that you can fill with your own markup when the component is used.
This lets you create separate DOM trees and present them together.

Slots can contain plain text, other HTML elements, or other web components.
A slot can also contain default content, which is displayed if the slot is not assigned other content when the web component is used.

## Attributes

This element includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- `name`
  - : The slot's name.
    A _named slot_ is a `<slot>` element with a `name` attribute, while an _unnamed slot_ has no `name` attribute, and the name defaults to the empty string.

    When a shadow root uses [named slot assignment](Web-HTML-Reference-Elements-template--d459404402.md), top-level child elements of its host are rendered in slots that have a matching name in their [`slot` attribute](../web-api/Web-API-Element-slot--1ead5e3c51.md).
    Slot names should be unique per shadow root: if you have two slots with the same name, all of the elements with a matching `slot` attribute are rendered in the _first_ slot.
    All top-level child elements that don't have a `slot` attribute are rendered in the first unnamed `<slot>` element, which is referred to as the _default slot_.
    The `name` has no effect if the shadow root uses [manual slot assignment](Web-HTML-Reference-Elements-template--d459404402.md).

    For more information see [`shadowrootslotassignment`](Web-HTML-Reference-Elements-template--d459404402.md) on the `<template>` element and [`Element.attachShadow()`](../web-api/Web-API-Element-attachShadow--bf9aad782b.md).

## Examples

### Basic usage

This HTML shows how a number of named slots might be declared within a [template](Web-HTML-Reference-Elements-template--d459404402.md) element.
Note that these slots are only used as slots when the template is used inside a shadow root.

```html
<template id="element-details-template">
  <style>
    details {
      font-family: "Open Sans Light", "Helvetica", "Arial", sans-serif;
    }
    .name {
      font-weight: bold;
      color: #217ac0;
      font-size: 120%;
    }
    h4 {
      margin: 10px 0 -8px 0;
      background: #217ac0;
      color: white;
      padding: 2px 6px;
      border: 1px solid #cee9f9;
      border-radius: 4px;
    }
    .attributes {
      margin-left: 22px;
      font-size: 90%;
    }
    .attributes p {
      margin-left: 16px;
      font-style: italic;
    }
  </style>
  <details>
    <summary>
      <code class="name">
        &lt;<slot name="element-name">NEED NAME</slot>&gt;
      </code>
      <span class="desc"><slot name="description">NEED DESCRIPTION</slot></span>
    </summary>
    <div class="attributes">
      <h4>Attributes</h4>
      <slot name="attributes"><p>None</p></slot>
    </div>
  </details>
  <hr />
</template>
```

> [!NOTE]
> You can see this complete example in action at [element-details](https://github.com/mdn/web-components-examples/tree/main/element-details) (see it [running live](https://mdn.github.io/web-components-examples/element-details/)). In addition, you can find an explanation at [Using templates and slots](../web-api/Web-API-Web_components-Using_templates_and_slots--35b78cee69.md).

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Content categories</a>
      </th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Flow content</a>,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">phrasing content</a>
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Transparent</a>
      </td>
    </tr>
    <tr>
      <th scope="row">Events</th>
      <td>[slotchange](../web-api/Web-API-HTMLSlotElement-slotchange_event--2bd37bf471.md)</td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>None, both the starting and ending tag are mandatory.</td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>
        Any element that accepts <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">phrasing content</a>
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <a href="https://w3c.github.io/html-aria/#dfn-no-corresponding-role">No corresponding role</a>
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>No <code>role</code> permitted</td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLSlotElement](../web-api/Web-API-HTMLSlotElement--1cfefa2487.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/slot)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/slot)

## See also

- HTML [template](Web-HTML-Reference-Elements-template--d459404402.md) element
- HTML [`slot`](Web-HTML-Reference-Global_attributes-slot--957543d162.md) attribute
- CSS [::slotted](../web-css/Web-CSS-Reference-Selectors--slotted--f44f75f69b.md) pseudo-element
- CSS [:has-slotted](https://developer.mozilla.org/en-US/docs/Web/CSS/:has-slotted) pseudo-class
- [CSS scoping](../web-css/Web-CSS-Guides-Scoping--cc160388a4.md) module
- [Using templates and slots](../web-api/Web-API-Web_components-Using_templates_and_slots--35b78cee69.md)
