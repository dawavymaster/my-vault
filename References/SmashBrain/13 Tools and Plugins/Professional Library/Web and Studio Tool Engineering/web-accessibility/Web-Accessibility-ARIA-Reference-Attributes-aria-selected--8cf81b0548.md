---
title: 'MDN — ARIA: aria-selected attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-selected
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f8bc2c30f1e37c35d1ed10663c0a8dd6796b9fdd52e15df9e2739aca5d998978
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 796
---

# MDN — ARIA: aria-selected attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) · [ARIA: aria-checked attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-checked--05ccf7b605.md) · [ARIA: aria-current attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-current--61596e31e2.md) · [ARIA: aria-pressed attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-pressed--61ad4942c4.md) · [ARIA: columnheader role](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-selected) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-selected/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-selected/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-selected`

## Reference text

The `aria-selected` attribute indicates the current "selected" state of various widgets.

## Description

The `aria-selected` attribute indicates the current "selected" state for [`gridcell`](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md), [`option`](Web-Accessibility-ARIA-Reference-Roles-option_role--069252ed5b.md), [`row`](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md) and [`tab`](Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md) roles.

This attribute is used to indicate which elements within single-selection and multiple-selection composite widgets are selected. If more than one element is selectable at a time, include `aria-multiselectable="true"` on the grid, listbox, tablist, or other owning role, while including `aria-selected` only on the selectable cells, options, and tabs.

For other roles, the currently selected state is set with [`aria-current`](Web-Accessibility-ARIA-Reference-Attributes-aria-current--61596e31e2.md), or possibly [`aria-checked`](Web-Accessibility-ARIA-Reference-Attributes-aria-checked--05ccf7b605.md) or [`aria-pressed`](Web-Accessibility-ARIA-Reference-Attributes-aria-pressed--61ad4942c4.md), depending on the role.

Widgets that support both `aria-selected` and `aria-current` at the same time have different meanings for each. For example, `aria-current="page"` can be used in a navigation tree to indicate which page is currently displayed, while `aria-selected="true"` indicates which page will be displayed if the user activates the `treeitem`.

### Grid

Setting `aria-selected="false"` on a focusable gridcell indicates the cell is selectable. If the grid allows more than one gridcell to be selected at a time, set `aria-multiselectable="true"` on the element with role [`grid`](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md). Setting `aria-selected` on a column or row header gridcell does not propagate the state to other cells in the column or row.

### Option

Both `aria-selected` and `aria-checked` are valid for [`option`](Web-Accessibility-ARIA-Reference-Roles-option_role--069252ed5b.md). Some user interfaces indicate selection with `aria-selected` in single-select list boxes and with `aria-checked` in multi-select list boxes.

Don't specify both `aria-selected` and `aria-checked` on `option` elements contained by the same `listbox` unless the meaning and purpose of `aria-selected` is different from the meaning and purpose of aria-checked in the user interface, the meaning and purpose of each state apparent, and the UI provides separate methods for controlling each state.

### Row

The `aria-selected` attribute is supported on `row` but not `column`. If a grid supports selection, when a cell or row is selected, the selected element has `aria-selected="true"` set.

If the grid supports column selection and a column is selected, all cells in the column have `aria-selected` set to `true`.

### Tab

In a tablist, `aria-selected` is used on a tab to indicate the currently-displayed [`tabpanel`](Web-Accessibility-ARIA-Reference-Roles-tabpanel_role--771f444a02.md).

The selected [`tab`](Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md) in a [`tablist`](Web-Accessibility-ARIA-Reference-Roles-tablist_role--ae00469b82.md) should have the attribute `aria-selected="true"` set. All inactive tabs in the tablist should have `aria-selected="false"` set. Setting the state only impacts the accessibility tree: make sure to style the active tab in a way that visual indicates it's selected state. The default value for `aria-selected` on a `tab` role is `false`.

If more than one tab is selectable at a time, include `aria-multiselectable` on the `tablist`.

## Examples

In this `tablist` example, the first `tab` is selected:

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
  <div id="panel-2" role="tabpanel" tabindex="0" aria-labelledby="tab-2" hidden>
    <p>Content for the second panel</p>
  </div>
  <div id="panel-3" role="tabpanel" tabindex="0" aria-labelledby="tab-3" hidden>
    <p>Content for the third panel</p>
  </div>
</div>
```

> [!NOTE]
> ARIA only modifies the accessibility tree for an element and how assistive technology presents the content to users. ARIA doesn't change anything about an element's function or behavior.

## Values

- `true`
  - : The selectable element is selected.
- `false`
  - : The selectable element is not selected. Implicit default for [`tab`](Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md).
- `undefined` (default)
  - : The element is not selectable.

## Associated interfaces

- [Element.ariaSelected](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaSelected)
  - : The [`ariaSelected`](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaSelected) property, part of the [Element](../web-api/Web-API-Element--269bf6482f.md) interface, reflects the value of the `aria-selected` attribute.
- [ElementInternals.ariaSelected](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaSelected)
  - : The [`ariaSelected`](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaSelected) property, part of the [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) interface, reflects the value of the `aria-selected` attribute.

## Associated roles

Used in roles:

- [`gridcell`](Web-Accessibility-ARIA-Reference-Roles-gridcell_role--9bf391e278.md)
- [`option`](Web-Accessibility-ARIA-Reference-Roles-option_role--069252ed5b.md)
- [`row`](Web-Accessibility-ARIA-Reference-Roles-row_role--28119c0489.md)
- [`tab`](Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md)

Inherited into roles:

- [`columnheader`](Web-Accessibility-ARIA-Reference-Roles-columnheader_role--ac4bf819f3.md)
- [`rowheader`](Web-Accessibility-ARIA-Reference-Roles-rowheader_role--014615a001.md)
- [`treeitem`](Web-Accessibility-ARIA-Reference-Roles-treeitem_role--078754127f.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-selected)

## See also

- [`aria-pressed`](Web-Accessibility-ARIA-Reference-Attributes-aria-pressed--61ad4942c4.md)
- [`aria-checked`](Web-Accessibility-ARIA-Reference-Attributes-aria-checked--05ccf7b605.md)
