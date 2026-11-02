---
title: 'MDN — ARIA: aria-multiselectable attribute'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-multiselectable
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6ff344b4c7bdeca43394c13ad9ec8cdfcdcb056acd96758e232f18cd16abab36
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 730
---

# MDN — ARIA: aria-multiselectable attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) · [ARIA: aria-selected attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md) · [ARIA: grid role](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md) · [ARIA: listbox role](Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md) · [ARIA: tablist role](Web-Accessibility-ARIA-Reference-Roles-tablist_role--ae00469b82.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-multiselectable) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-multiselectable/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/reference/attributes/aria-multiselectable/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `aria-attribute`
- spec-urls: `https://w3c.github.io/aria/#aria-multiselectable`

## Reference text

The `aria-multiselectable` attribute indicates that the user may select more than one item from the current selectable descendants.

## Description

The default behavior of selection lists, such as [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md), is to be able to choose only one item or option. By default or by convention, when a user is presented with list from which they must select an item, they assume they can only select a single item unless otherwise notified. The `aria-multiselectable` attribute is the way to inform assistive technology users that they may select more than one item from the current selectable items if they so choose. Lists and trees are examples of roles that might allow users to select more than one item at a time.

> [!NOTE]
> When allowing for multiple selections, inform the user that multiple values are allowed and provide directions on how to provide multiple values, such as "to select more than one value, keep the control key pressed during selection."

### Used with `aria-selected`

When the user does select one or more items, remember to set the selected descendants as selected with [`aria-selected="true"`](Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md), and selectable descendants that are not selected have `aria-selected="false"` set. If an element is not selectable, omit the `aria-selected` attribute altogether as its presence informs the user the item is selectable.

If a tree, grid, tab list, or list box supports selection of more than one node, the element with role [`grid`](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md), [`listbox`](Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md), [`tablist`](Web-Accessibility-ARIA-Reference-Roles-tablist_role--ae00469b82.md), or [`tree`](Web-Accessibility-ARIA-Reference-Roles-tree_role--3049698292.md) has `aria-multiselectable` set to `true`. Otherwise, `aria-multiselectable` is either set to `false` or the default value of false is implied.

## Example

```html
<p id="colorOptions">Choose the colors for your flag.</p>
<ul
  tabindex="0"
  role="listbox"
  aria-labelledby="colorOptions"
  aria-multiselectable="true">
  <li id="red" role="option" aria-selected="false">Red</li>
  <li id="orange" role="option" aria-selected="false">Orange</li>
  <li id="yellow" role="option" aria-selected="false">Yellow</li>
  <li id="green" role="option" aria-selected="false">Green</li>
  <li id="blue" role="option" aria-selected="false">Blue</li>
  <li id="purple" role="option" aria-selected="false">Purple</li>
  <li id="magenta" role="option" aria-selected="false">Hot pink</li>
  <li id="lightpink" role="option" aria-selected="true">Light pink</li>
  <li id="white" role="option" aria-selected="true">White</li>
  <li id="lightblue" role="option" aria-selected="true">Light blue</li>
  <li id="black" role="option" aria-selected="false">Black</li>
  <li id="brown" role="option" aria-selected="false">Brown</li>
</ul>
```

This listbox supports multiple selection so we set the element with role `listbox` with `aria-multiselectable="true"`. All selected options have `aria-selected` set to `true`. All options that are not selected but are selectable have `aria-selected` set to false. Had we included options that were disabled or otherwise not selectable, we would have omitted the `aria-selected` attribute altogether. Including the attribute, even with no value or explicitly set to `false` indicates to assistive technology users that the item is selectable.

The first rule of ARIA use is "if you can use a native feature with the semantics and behavior you require already built in, instead of repurposing an element and **adding** an ARIA role, state or property to make it accessible, then do so." Instead of creating an unordered list requiring [`tabindex`](../web-html/Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md), ARIA and JavaScript to turn text into selectable options, we could have used a native multiselect: the [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element has a Boolean [`multiple`](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) attribute. If included, the user can select multiple options. If not, only a single option can be selected.

```html
<label for="flagcolors"> Choose the colors for your flag. </label>
<select multiple id="flagcolors">
  <option value="red">Red</option>
  <option value="orange">Orange</option>
  <option value="yellow">Yellow</option>
  <option value="green">Green</option>
  <option value="blue">Blue</option>
  <option value="purple">Purple</option>
  <option value="magenta">Hot pink</option>
  <option value="lightpink" selected>Light pink</option>
  <option value="white" selected>White</option>
  <option value="lightblue" selected>Light blue</option>
  <option value="black">Black</option>
  <option value="brown">Brown</option>
</select>
```

This HTML `<select>` version is accessible and interactive, and needs no ARIA or JavaScript to function.

If the above isn't stylable to your liking, you can also create a list of selectable options with HTML checkboxes, which is also semantic, focusable, and infinitely stylable with CSS:

```html
<fieldset>
  <legend>Choose the colors for your flag.</legend>
  <ul>
    <li>
      <label><input type="checkbox" name="fc" value="red" />Red</label>
    </li>
    <li>
      <label><input type="checkbox" name="fc" value="orange" />Orange</label>
    </li>
    <li>
      <label><input type="checkbox" name="fc" value="yellow" />Yellow</label>
    </li>
    <li>
      <label><input type="checkbox" name="fc" value="green" />Green</label>
    </li>
    <li>
      <label><input type="checkbox" name="fc" value="blue" />Blue</label>
    </li>
    <li>
      <label><input type="checkbox" name="fc" value="purple" />Purple</label>
    </li>
    <li>
      <label><input type="checkbox" name="fc" value="magenta" />Hot pink</label>
    </li>
    <li>
      <label
        ><input type="checkbox" name="fc" value="lightpink" checked />Light
        pink</label
      >
    </li>
    <li>
      <label
        ><input type="checkbox" name="fc" value="white" checked />White</label
      >
    </li>
    <li>
      <label
        ><input type="checkbox" name="fc" value="lightblue" checked />Light
        blue</label
      >
    </li>
    <li>
      <label><input type="checkbox" name="fc" value="black" />Black</label>
    </li>
    <li>
      <label><input type="checkbox" name="fc" value="brown" />Brown</label>
    </li>
  </ul>
</fieldset>
```

Instead of `aria-selected="true"`, include the [`checked`](../web-html/Web-HTML-Reference-Elements-input-checkbox--64e2970395.md) attribute. The browser does the rest.

## Values

- `true`
  - : More than one item in the widget may be selected at a time
- `false`
  - : Only one item can be selected

## Associated interfaces

- [Element.ariaMultiSelectable](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaMultiSelectable)
  - : The [`ariaMultiSelectable`](https://developer.mozilla.org/en-US/docs/Web/API/Element/ariaMultiSelectable) property, part of the [Element](../web-api/Web-API-Element--269bf6482f.md) interface, reflects the value of the `aria-multiselectable` attribute.
- [ElementInternals.ariaMultiSelectable](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaMultiSelectable)
  - : The [`ariaMultiSelectable`](https://developer.mozilla.org/en-US/docs/Web/API/ElementInternals/ariaMultiSelectable) property, part of the [ElementInternals](../web-api/Web-API-ElementInternals--16e3c71127.md) interface, reflects the value of the `aria-multiselectable` attribute.

## Associated roles

Used in roles:

- [`grid`](Web-Accessibility-ARIA-Reference-Roles-grid_role--d968c0cc6b.md)
- [`listbox`](Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md)
- [`tablist`](Web-Accessibility-ARIA-Reference-Roles-tablist_role--ae00469b82.md)
- [`tree`](Web-Accessibility-ARIA-Reference-Roles-tree_role--3049698292.md)

Inherited into roles:

- [`treegrid`](Web-Accessibility-ARIA-Reference-Roles-treegrid_role--ef6a9d10e6.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-multiselectable)

## See also

- HTML [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element
- HTML [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) element
- HTML [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element
- [multiple](../web-html/Web-HTML-Reference-Attributes-multiple--a55acaabc7.md) attribute
- [`aria-selected`](Web-Accessibility-ARIA-Reference-Attributes-aria-selected--8cf81b0548.md)
