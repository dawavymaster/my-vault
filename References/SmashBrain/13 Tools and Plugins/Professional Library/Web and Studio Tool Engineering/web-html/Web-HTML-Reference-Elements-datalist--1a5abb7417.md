---
title: MDN — `<datalist>` HTML data list element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/datalist
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6a1cb411a87c91f209512e9ca7ceb45bd3a82280a49e797425d58e61d0191e0b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 737
---

# MDN — `<datalist>` HTML data list element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: listbox role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md) · [HTML: HyperText Markup Language](Web-HTML--861c0fcac6.md) · [Content categories](Web-HTML-Guides-Content_categories--d5aed06c6f.md) · [`<input>` HTML input element](Web-HTML-Reference-Elements-input--468e218f3a.md) · [`<input type="color">` HTML attribute value](Web-HTML-Reference-Elements-input-color--1d5881e49e.md) · [`<input type="date">` HTML attribute value](Web-HTML-Reference-Elements-input-date--7151c95cc1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/datalist) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/datalist/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/datalist/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.datalist`

## Reference text

The **`<datalist>`** [HTML](Web-HTML--861c0fcac6.md) element contains a set of [option](Web-HTML-Reference-Elements-option--fc17878b99.md) elements that represent the permissible or recommended options available to choose from within other controls.

[MDN InteractiveExample — HTML Demo: &lt;datalist&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/datalist)

```html interactive-example
<label for="ice-cream-choice">Choose a flavor:</label>
<input list="ice-cream-flavors" id="ice-cream-choice" name="ice-cream-choice" />

<datalist id="ice-cream-flavors">
  <option value="Chocolate"></option>
  <option value="Coconut"></option>
  <option value="Mint"></option>
  <option value="Strawberry"></option>
  <option value="Vanilla"></option>
</datalist>
```

```css interactive-example
label {
  display: block;
  margin-bottom: 10px;
}
```

## Attributes

This element has no other attributes than the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md), common to all elements.

## Usage notes

To bind the `<datalist>` element to the control, we give it a unique identifier in the [`id`](Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) attribute, and then add the [`list`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute to the [input](Web-HTML-Reference-Elements-input--468e218f3a.md) element with the same identifier as value.
Only certain types of [input](Web-HTML-Reference-Elements-input--468e218f3a.md) support this behavior, and it can also vary from browser to browser.

Each `<option>` element should have a `value` attribute, which represents a suggestion to be entered into the input. It can also have a `label` attribute, or, missing that, some text content, which may be displayed by the browser instead of `value` (Firefox), or in addition to `value` (Chrome and Safari, as supplemental text). The exact content of the drop-down menu depends on the browser, but when clicked, content entered into control field will always come from the `value` attribute.

> [!NOTE]
> `<datalist>` is not a replacement for [select](Web-HTML-Reference-Elements-select--5496a62684.md). A `<datalist>` does not represent an input itself; it is a list of suggested values for an associated control. The control can still accept any value that passes validation, even if it is not in this suggestion list.

## Accessibility

When deciding to use the `<datalist>` element, here are some accessibility issues to be mindful of:

- The font size of the data list's options does not zoom, always remaining the same size. The contents of the autosuggest do not grow or shrink when the rest of the contents are zoomed in or out.
- As targeting the list of options with CSS is very limited to non-existent, rendering cannot be styled for high-contrast mode.
- Some screen reader/browser combinations, including NVDA and Firefox, do not announce the contents of the autosuggest popup.

## Examples

### Textual types

Recommended values in types [text](Web-HTML-Reference-Elements-input-text--c1b113d6dd.md), [search](Web-HTML-Reference-Elements-input-search--99eaf97e4b.md), [url](Web-HTML-Reference-Elements-input-url--05e02f204a.md), [tel](Web-HTML-Reference-Elements-input-tel--6ea42513f0.md), [email](Web-HTML-Reference-Elements-input-email--fecb80ac4a.md) and [number](Web-HTML-Reference-Elements-input-number--8d2a0c8992.md), are displayed in a drop-down menu when user clicks or double-clicks on the control.
Typically the right side of a control will also have an arrow pointing to the presence of predefined values.

```html
<label for="myBrowser">Choose a browser from this list:</label>
<input list="browsers" id="myBrowser" name="myBrowser" />
<datalist id="browsers">
  <option value="Chrome"></option>
  <option value="Firefox"></option>
  <option value="Opera"></option>
  <option value="Safari"></option>
  <option value="Microsoft Edge"></option>
</datalist>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/datalist)

### Date and Time types

The types [month](Web-HTML-Reference-Elements-input-month--aac761fc8f.md), [week](Web-HTML-Reference-Elements-input-week--0fe8b03d83.md), [date](Web-HTML-Reference-Elements-input-date--7151c95cc1.md), [time](Web-HTML-Reference-Elements-input-time--377fc4fbeb.md) and [datetime-local](Web-HTML-Reference-Elements-input-datetime-local--f36cc14d83.md) can show an interface that allows a convenient selection of a date and time.
Predefined values can be shown there, allowing the user to quickly fill the control value.

> [!NOTE]
> When these types are not supported, a basic `text` type will be rendered instead, creating a text field. That field will correctly recognize recommended values and display them to the user in a drop-down menu.

```html
<input type="time" list="popularHours" />
<datalist id="popularHours">
  <option value="12:00"></option>
  <option value="13:00"></option>
  <option value="14:00"></option>
</datalist>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/datalist)

### Range type

When `value` attributes are included on `<option>` elements provided for a datalist associated with a [range](Web-HTML-Reference-Elements-input-range--60f4d792b3.md) input type, they will be shown as a series of tick marks that the user can easily select.

```html
<label for="tick">Tip amount:</label>
<input type="range" list="tickmarks" min="0" max="100" id="tick" name="tick" />
<datalist id="tickmarks">
  <option value="0" label="0%"></option>
  <option value="10" label="Minimum Tip"></option>
  <option value="20" label="Standard"></option>
  <option value="30" label="Generous"></option>
  <option value="50" label="Very Generous"></option>
</datalist>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/datalist)

> [!NOTE]
> The `label` attribute is intended to provide labels for tick marks, as defined in the [HTML Standard](https://html.spec.whatwg.org/multipage/input.html#range-state-(type=range)). However, current browser support varies; labels might not be displayed visually or as tooltips.

### Color type

The [color](Web-HTML-Reference-Elements-input-color--1d5881e49e.md) type can show predefined colors in a browser-provided interface.

```html
<label for="colors">Pick a color (preferably a red tone):</label>
<input type="color" list="redColors" id="colors" />
<datalist id="redColors">
  <option value="#800000"></option>
  <option value="#8B0000"></option>
  <option value="#A52A2A"></option>
  <option value="#DC143C"></option>
</datalist>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/datalist)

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
        >.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        Either
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >phrasing content</a
        >
        or zero or more [option](Web-HTML-Reference-Elements-option--fc17878b99.md) elements.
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
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-listbox_role--9f68c0cd3c.md"
          >listbox</a
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>No <code>role</code> permitted</td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLDataListElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDataListElement)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/datalist)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/datalist)

## See also

- The [input](Web-HTML-Reference-Elements-input--468e218f3a.md) element, and more specifically its [`list`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute;
- The [option](Web-HTML-Reference-Elements-option--fc17878b99.md) element.
