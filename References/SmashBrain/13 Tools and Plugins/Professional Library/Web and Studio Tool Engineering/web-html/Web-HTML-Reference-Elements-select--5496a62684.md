---
title: MDN — `<select>` HTML select element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/select
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2858db61d31aa1fe0a85a8695361db704b402bcae265e0aa93bf63a3e1b25187
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2382
---

# MDN — `<select>` HTML select element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WAI-ARIA basics](../learn_web_development/Learn_web_development-Core-Accessibility-WAI-ARIA_basics--b06bdb44ec.md) · [The box model](../learn_web_development/Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md) · [Advanced form styling](../learn_web_development/Learn_web_development-Extensions-Forms-Advanced_form_styling--9a06c8b0e3.md) · [Customizable select elements](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md) · [Customizable select listboxes](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select_listbo--8bc5900bf5.md) · [Other form controls](../learn_web_development/Learn_web_development-Extensions-Forms-Other_form_controls--1d09748074.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/select) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/select/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/select/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.select`

## Reference text

The **`<select>`** [HTML](Web-HTML--861c0fcac6.md) element represents a control that provides a menu of options.

[MDN InteractiveExample — HTML Demo: &lt;select&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/select)

```html interactive-example
<label for="pet-select">Choose a pet:</label>

<select name="pets" id="pet-select">
  <option value="">--Please choose an option--</option>
  <option value="dog">Dog</option>
  <option value="cat">Cat</option>
  <option value="hamster">Hamster</option>
  <option value="parrot">Parrot</option>
  <option value="spider">Spider</option>
  <option value="goldfish">Goldfish</option>
</select>
```

```css interactive-example
label {
  font-family: sans-serif;
  font-size: 1rem;
  padding-right: 10px;
}

select {
  font-size: 0.9rem;
  padding: 2px 5px;
}
```

## Attributes

This element includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- [`autocomplete`](Web-HTML-Reference-Attributes-autocomplete--34152da029.md)
  - : A string providing a hint for a [user agent's](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) autocomplete feature. See [The HTML autocomplete attribute](Web-HTML-Reference-Attributes-autocomplete--34152da029.md) for a complete list of values and details on how to use autocomplete.
- `autofocus`
  - : This Boolean attribute lets you specify that a form control should have input focus when the page loads. Only one form element in a document can have the `autofocus` attribute.
- [`disabled`](Web-HTML-Reference-Attributes-disabled--91db9ec82b.md)
  - : This Boolean attribute indicates that the user cannot interact with the control. If this attribute is not specified, the control inherits its setting from the containing element, for example [fieldset](Web-HTML-Reference-Elements-fieldset--ca0fd56182.md); if there is no containing element with the `disabled` attribute set, then the control is enabled.
- [`form`](Web-HTML-Reference-Attributes-form--7852e01183.md)
  - : The [form](Web-HTML-Reference-Elements-form--e617bd7006.md) element to associate the `<select>` with (its _form owner_). The value of this attribute must be the [`id`](Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) of a `<form>` in the same document. (If this attribute is not set, the `<select>` is associated with its ancestor `<form>` element, if any.)

    This attribute lets you associate `<select>` elements to `<form>`s anywhere in the document, not just inside a `<form>`. It can also override an ancestor `<form>` element.

- [`multiple`](Web-HTML-Reference-Attributes-multiple--a55acaabc7.md)
  - : This Boolean attribute indicates that zero or more options can be selected in the list. If it is not specified, then only one option can be selected at a time. Multiple selected options are submitted using the [URLSearchParams](../web-api/Web-API-URLSearchParams--796a7aa970.md) array convention, i.e., `name=value1&name=value2`. If `multiple` is specified, `size` defaults to `4` instead of `1`.
- `name`
  - : This attribute is used to specify the name of the control.
- [`required`](Web-HTML-Reference-Attributes-required--f011ed4fd1.md)
  - : This Boolean attribute indicates that the user must select at least one option before the form can be submitted. The `<select>` has no selected options if it has no options, `multiple` is specified and the user deselects all options, the select's value is programmatically set to `""`, or only the _placeholder label option_ is selected. Any option other than the placeholder label option is considered valid, even if its value is also empty.

    The placeholder label option is the text shown in the box before the user makes a choice, like the "--Please choose an option--" in the [Try it](#try_it) demo above. Semantically, it is considered equivalent to the [`placeholder`](Web-HTML-Reference-Attributes-placeholder--bb64f5569b.md) attribute and is not considered an actual option. It is defined as the first option in the options list which is a direct child of the `<select>` (not inside an `<optgroup>`) and has an empty string as its value. It is only relevant when the `size` is `1` and `multiple` is not specified; in all other cases, such an `<option>` is just a regular option due to the way the `<select>` is rendered.

- [`size`](Web-HTML-Reference-Attributes-size--bbfb12b4a4.md)
  - : Specifies the number of options to display in the closed state as a positive integer. If the attribute is not specified, the default value is `1`, unless the `multiple` attribute is specified, in which case the default value is `4`. If the value is greater than `1` or the `multiple` attribute is present, browsers render a scrolling list box that has the specified number of rows visible; otherwise the options render as a drop-down list. For backwards compatibility, the [size](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/size) property always returns `0` as the default value.

## Usage notes

Typically, like other form controls, a `<select>` element is associated with a [label](Web-HTML-Reference-Elements-label--70bed8b2b6.md) for accessibility purposes, as well as a `name` attribute to represent the name of the associated data point submitted to the server. Each menu option is defined by an [option](Web-HTML-Reference-Elements-option--fc17878b99.md) element nested inside the `<select>`.

Each `<option>` element should have a [`value`](Web-HTML-Reference-Elements-option--fc17878b99.md) attribute containing the data value to submit to the server when that option is selected. If no `value` attribute is included, the value defaults to the text contained inside the element. You can include a [`selected`](Web-HTML-Reference-Elements-option--fc17878b99.md) attribute on an `<option>` element to make it selected by default when the page first loads. If no `selected` attribute is specified, the first `<option>` element will be selected by default.

A `<select>` element is represented in JavaScript by an [HTMLSelectElement](../web-api/Web-API-HTMLSelectElement--eeb1de120f.md) object, and this object has a [value](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/value) property which contains the value of the selected `<option>`.

You can further nest [option](Web-HTML-Reference-Elements-option--fc17878b99.md) elements inside [optgroup](Web-HTML-Reference-Elements-optgroup--e7688841d8.md) elements to create separate groups of options inside the dropdown. You can also include [hr](Web-HTML-Reference-Elements-hr--77f78e7360.md) elements to create separators that add visual breaks between options.

For further examples, see [The native form widgets: Drop-down content](../learn_web_development/Learn_web_development-Extensions-Forms-Other_form_controls--1d09748074.md).

### Options inside wrapper elements

The `<select>` element builds its list of options from all `<option>` descendants, not just its direct children.
This means that options can be wrapped in other elements, such as [div](Web-HTML-Reference-Elements-div--54711d13fa.md) elements, and they will still appear as selectable options in the dropdown and be included in form submission.
Wrapper elements are useful for styling in [customizable select elements](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md) but have no effect on the select's behavior: they don't create groups, labels, or separators.
To group options under a heading, use an [optgroup](Web-HTML-Reference-Elements-optgroup--e7688841d8.md); an [option](Web-HTML-Reference-Elements-option--fc17878b99.md) counts as part of an `<optgroup>` if the group is an ancestor, so wrapper elements may also be used inside a group without breaking the association.

> [!NOTE]
> Browsers with modern parsing behavior preserve all elements written inside a `<select>` in the DOM — including wrapper elements, [button](Web-HTML-Reference-Elements-button--7f37a65258.md), and [selectedcontent](Web-HTML-Reference-Elements-selectedcontent--a2fcf6420d.md).
> Older browsers instead remove non-permitted elements while parsing, keeping only the `<option>`, `<optgroup>`, and `<hr>` structure.
> As a result, styling, markup, or scripting that depends on the removed elements will not work on older browsers.

### Selecting multiple options

A `<select>` element with the [`multiple`](Web-HTML-Reference-Attributes-multiple--a55acaabc7.md) attribute lets the user choose zero or more options. How the control is rendered depends on the [`size`](#size) attribute:

- If the `multiple` attribute is set, browsers show a scrolling list box, unless the `size` is set to `1`. When `size` is omitted, the list box is four options tall, even if there are fewer options.
- If `size` is `1`, supporting browsers display a drop-down that lets the user select more than one option when the control is active. If exactly one option is selected, the selected option is displayed, otherwise, the control displays the count of its selected options as a single-line list box. Browsers that don't support these features display a multiple option menu list within a control that is the height of a single-line box.

When using the `multiple` attribute, always inform users that more than one option can be selected.

The following example uses `<select multiple size="1">` to create a drop-down that allows multiple selections:

```html
<label for="flavors">Choose one or more ice cream flavors:</label>
<select id="flavors" name="flavors" multiple size="1">
  <option value="chocolate">Chocolate</option>
  <option value="strawberry">Strawberry</option>
  <option value="vanilla">Vanilla</option>
</select>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/select)

#### Selecting options in a list box

On a desktop computer, there are a number of ways to select multiple options in a `<select>` element with a `multiple` attribute and a `size` attribute greater than `1`.

Mouse users can hold the <kbd>Ctrl</kbd> (<kbd>Command</kbd> on macOS) or <kbd>Shift</kbd> key (depending on what makes sense for your operating system) and then click multiple options to select/deselect them.

> [!NOTE]
> The keyboard mechanisms described below are not standardized and depend on the browser and operating system.
>
> For example, Firefox on macOS additionally supports using <kbd>Ctrl</kbd>, while Safari on macOS does not support using <kbd>Space</kbd> for non-contiguous selection.

Keyboard users can select multiple contiguous items by:

- Focusing on the `<select>` element (e.g., using <kbd>Tab</kbd>).
- Selecting an item at the top or bottom of the range they want to select using the <kbd>Up</kbd> and <kbd>Down</kbd> cursor keys to go up and down the options.
- Holding down the <kbd>Shift</kbd> key and then using the <kbd>Up</kbd> and <kbd>Down</kbd> cursor keys to increase or decrease the range of items selected.

Keyboard users can select multiple non-contiguous items by:

- Focusing on the `<select>` element (e.g., using <kbd>Tab</kbd>).
- Holding down the <kbd>Ctrl</kbd> key (<kbd>Command</kbd> on macOS) then using the <kbd>Up</kbd> and <kbd>Down</kbd> cursor keys to change the "focused" select option, i.e., the one that will be selected if you choose to do so. The "focused" select option is highlighted with a dotted outline, in the same way as a keyboard-focused link.
- Pressing <kbd>Space</kbd> to select/deselect "focused" select options.

## Styling with CSS

The `<select>` element has historically been difficult to style effectively with CSS.
The following guides contain information about features that enable fully customizable select elements:

- [Customizable select elements](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md)
- [Customizable select listboxes](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select_listbo--8bc5900bf5.md)

### Legacy select styling

In browsers that don't support the modern customization features (or legacy codebases where they can't be used), you are limited to manipulating the [box model](../learn_web_development/Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md), the [displayed font](../web-css/Web-CSS-Guides-Fonts--8c2bae9eac.md), etc. You can also use the [appearance](../web-css/Web-CSS-Reference-Properties-appearance--57c927fd1b.md) property to remove the default system `appearance`.

It is however, hard to get a consistent result across browsers with traditional `<select>` elements. If you want to get full control, you should consider using a library with good facilities for styling form widgets, or try rolling your own dropdown menu using non-semantic elements, JavaScript, and [WAI-ARIA](../learn_web_development/Learn_web_development-Core-Accessibility-WAI-ARIA_basics--b06bdb44ec.md) to provide semantics.

You can use the [:open](../web-css/Web-CSS-Reference-Selectors--open--2f985f79c4.md) pseudo-class to style `<select>` elements in the open state, that is, when the drop-down options list is displayed. This doesn't apply to multi-line `<select>` elements (those with the [`multiple`](Web-HTML-Reference-Attributes-multiple--a55acaabc7.md) attribute set) — they tend to render as a scrolling list box rather than a drop-down, so don't have an open state.

For more information on legacy `<select>` styling, see:

- [Styling HTML forms](../learn_web_development/Learn_web_development-Extensions-Forms-Styling_web_forms--8ecc4ebd0f.md)
- [Advanced styling for HTML forms](../learn_web_development/Learn_web_development-Extensions-Forms-Advanced_form_styling--9a06c8b0e3.md)
- The [field-sizing](../web-css/Web-CSS-Reference-Properties-field-sizing--21437a07df.md) property, which controls how `<select>` elements are sized in relation to their contained options.

## Accessibility

The `<hr>` within a `<select>` should be considered purely decorative, as they are currently not exposed within the accessibility tree and therefore not exposed to assistive technologies.

Setting `size="1"` on a multiple select (i.e., `<select multiple size="1">`) renders a drop-down that lets users select multiple options. Some browsers don't expand the option list when the control is active, displaying multiple options in a menu list the height of a single-line box. This harms usability. When including a multiple-select, inform users they can select more than one option, even when multiple options are displayed.

## Examples

### Basic select

The following example creates a three-value dropdown menu. The second option includes the `selected` attribute, making that option selected by default.

```html
<select name="choice">
  <option value="first">First Value</option>
  <option value="second" selected>Second Value</option>
  <option value="third">Third Value</option>
</select>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/select)

### Select with grouping options

The following example creates a dropdown menu with grouping using [optgroup](Web-HTML-Reference-Elements-optgroup--e7688841d8.md) and [hr](Web-HTML-Reference-Elements-hr--77f78e7360.md) to make it easier for the user to understand the content in the dropdown.

```html
<label for="hr-select">Your favorite food</label> <br />

<select name="foods" id="hr-select">
  <option value="">Choose a food</option>
  <hr />
  <optgroup label="Fruit">
    <option value="apple">Apples</option>
    <option value="banana">Bananas</option>
    <option value="cherry">Cherries</option>
    <option value="damson">Damsons</option>
  </optgroup>
  <hr />
  <optgroup label="Vegetables">
    <option value="artichoke">Artichokes</option>
    <option value="broccoli">Broccoli</option>
    <option value="cabbage">Cabbages</option>
  </optgroup>
  <hr />
  <optgroup label="Meat">
    <option value="beef">Beef</option>
    <option value="chicken">Chicken</option>
    <option value="pork">Pork</option>
  </optgroup>
  <hr />
  <optgroup label="Fish">
    <option value="cod">Cod</option>
    <option value="haddock">Haddock</option>
    <option value="salmon">Salmon</option>
    <option value="turbot">Turbot</option>
  </optgroup>
</select>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/select)

### Advanced select with multiple features

The following example is more complex, showing off more features you can use on a `<select>` element:

- The `multiple` attribute enables selecting more than one option.
- The `size` attribute is set to `4`, which means 4 lines are displayed at a time. Users can scroll to view all the options.
- Two [optgroup](Web-HTML-Reference-Elements-optgroup--e7688841d8.md) elements are included, creating two visual groupings, generally with the group name being bolded and nested options being indented.
- The `disabled` attribute is included on the "Hamster" option, making that option not selectable.

```html
<label>
  Please choose one or more pets:
  <select name="pets" multiple size="4">
    <optgroup label="4-legged pets">
      <option value="dog">Dog</option>
      <option value="cat">Cat</option>
      <option value="hamster" disabled>Hamster</option>
    </optgroup>
    <optgroup label="Flying pets">
      <option value="parrot">Parrot</option>
      <option value="macaw">Macaw</option>
      <option value="albatross">Albatross</option>
    </optgroup>
  </select>
</label>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/select)

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Content categories</a
        >
      </th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Flow content</a
        >,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >phrasing content</a
        >,
        <a
          href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >interactive content</a
        >,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >listed</a
        >,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >labelable</a
        >,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >resettable</a
        >, and
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >submittable</a
        >
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >form-associated</a
        > element
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        <ul>
          <li>[option](Web-HTML-Reference-Elements-option--fc17878b99.md), [optgroup](Web-HTML-Reference-Elements-optgroup--e7688841d8.md), or [hr](Web-HTML-Reference-Elements-hr--77f78e7360.md) elements, optionally preceded by a [button](Web-HTML-Reference-Elements-button--7f37a65258.md) element with a nested [selectedcontent](Web-HTML-Reference-Elements-selectedcontent--a2fcf6420d.md) element if a dropdown box.</li>
          <li>[div](Web-HTML-Reference-Elements-div--54711d13fa.md), [script](Web-HTML-Reference-Elements-script--95b9671d49.md), [template](Web-HTML-Reference-Elements-template--d459404402.md), and [noscript](Web-HTML-Reference-Elements-noscript--18c4c531f6.md) elements.</li>
        </ul>
      </td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>None, both the starting and ending tag are mandatory.</td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>
        Any element that accepts
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >phrasing content</a
        >.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md"><code>combobox</code></a> with <strong>no</strong>
        <code>multiple</code> attribute and <strong>no</strong>
        <code>size</code> attribute greater than 1, otherwise
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md"><code>listbox</code></a>.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menu_role--536fefa13d.md"><code>menu</code></a> with <strong>no</strong>
        <code>multiple</code> attribute and <strong>no</strong>
        <code>size</code> attribute greater than 1, otherwise <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md"><code>combobox</code></a>
        is permitted but not recommended.
      </td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLSelectElement](../web-api/Web-API-HTMLSelectElement--eeb1de120f.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/select)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/select)

## See also

- The [option](Web-HTML-Reference-Elements-option--fc17878b99.md) element
- The [optgroup](Web-HTML-Reference-Elements-optgroup--e7688841d8.md) element
- [Customizable select elements](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md)
- Events fired by `<select>`: [change](../web-api/Web-API-HTMLElement-change_event--3e16bb6ca6.md), [input](../web-api/Web-API-Element-input_event--250b05ab6d.md)
