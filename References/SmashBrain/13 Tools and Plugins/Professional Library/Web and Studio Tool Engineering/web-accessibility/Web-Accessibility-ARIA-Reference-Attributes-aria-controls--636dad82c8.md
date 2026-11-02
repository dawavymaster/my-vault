---
title: 'MDN — ARIA: aria-controls attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-controls
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dfacad2b6f87ee6cd285ebb811fc2bee3e1c5ed7352fca8218d0e4e876376572
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 449
---

# MDN — ARIA: aria-controls attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attribute reflection](../web-api/Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [Element: ariaControlsElements property](../web-api/Web-API-Element-ariaControlsElements--080d43359d.md) · [ElementInternals: ariaControlsElements property](../web-api/Web-API-ElementInternals-ariaControlsElements--2909cf6f7d.md) · [ARIA: aria-owns attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-owns--de5d1c397a.md) · [ARIA: combobox role](Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-controls) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-controls/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-controls/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-controls`

## Reference text

The global `aria-controls` property identifies the element (or elements) whose contents or presence are controlled by the element on which this attribute is set.

## Description

When an interactive widget or element, be it a combobox, tab, button, etc., is used to adjust or modify another element or component in a document or application, the `aria-controls` attribute can be used to programmatically associate the corresponding element or elements with the controlling element. The `aria-controls` attribute identifies the element (or elements) whose contents or presence are controlled by the element on which the attribute is set, regardless of what type of interaction initiates the impacted behavior.

A [combobox](Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md) element has `aria-controls` set to a value that refers to the element that serves as the popup. The `aria-controls` only needs to be set when the popup is visible, but it is valid and easier to program to reference an element that is not visible.

Other examples of controls include:

- The button parts of an accordion widget that toggle the visibility of their associated panel content. Each button may have an `aria-controls` specified, referencing the ID of the element containing the content associated with the invoking control.
- An element with a role of [`scrollbar`](Web-Accessibility-ARIA-Reference-Roles-scrollbar_role--cf11673ee3.md): the scrollbar requires an `aria-controls` attribute referencing the ID of the element it controls.
- A group of tabs that each display a different tab panel: each element with [`role="tab"`](Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md) has an `aria-controls` attribute referencing its associated [`tabpanel`](Web-Accessibility-ARIA-Reference-Roles-tabpanel_role--771f444a02.md).

## Example

In this tabs example, each tab controls one tabpanel:

```html
<div class="tab-interface">
  <div role="tablist" aria-label="Sample Tabs">
    <span
      role="tab"
      aria-selected="true"
      aria-controls="panel-1"
      id="tab-1"
      tabindex="0">
      First Tab
    </span>
    <span
      role="tab"
      aria-selected="false"
      aria-controls="panel-2"
      id="tab-2"
      tabindex="-1">
      Second Tab
    </span>
    <span
      role="tab"
      aria-selected="false"
      aria-controls="panel-3"
      id="tab-3"
      tabindex="-1">
      Third Tab
    </span>
  </div>
  <div id="panel-1" role="tabpanel" tabindex="0" aria-labelledby="tab-1">
    <p>Content for the first panel</p>
  </div>
  <div
    id="panel-2"
    role="tabpanel"
    tabindex="0"
    aria-labelledby="tab-2"
    class="display-none">
    <p>Content for the second panel</p>
  </div>
  <div
    id="panel-3"
    role="tabpanel"
    tabindex="0"
    aria-labelledby="tab-3"
    class="display-none">
    <p>Content for the third panel</p>
  </div>
</div>
```

> [!NOTE]
> ARIA only modifies the accessibility tree for an element, identifying how assistive technology can present the content to users. ARIA doesn't change any implicit functionality or styling.

## Values

- `id` list
  - : A space-separated list of one or more ID values referencing the elements being controlled by the current element

## Associated interfaces

- [Element.ariaControlsElements](../web-api/Web-API-Element-ariaControlsElements--080d43359d.md)
  - : The `ariaControlsElements` property is part of each element's interface.
    Its value is an array of instances of subclasses of [Element](../web-api/Web-API-Element--269bf6482f.md) that reflect the `id` references in the `aria-controls` attribute ([with some caveats](../web-api/Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md)).
- [ElementInternals.ariaControlsElements](../web-api/Web-API-ElementInternals-ariaControlsElements--2909cf6f7d.md)
  - : The `ariaControlsElements` property is part of each custom element's interface.
    Its value is an array of instances of subclasses of [Element](../web-api/Web-API-Element--269bf6482f.md) that reflect the `id` references in the `aria-controls` attribute ([with some caveats](../web-api/Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md)).

## Associated roles

Used in **ALL** roles.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-controls)

## See also

- [`aria-owns`](Web-Accessibility-ARIA-Reference-Attributes-aria-owns--de5d1c397a.md)
