---
title: MDN — `<option>` HTML option element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/option
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 77834accdf8381a12c0620e788163656daa3f2718e03265c5fee4d000549fa82
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 571
---

# MDN — `<option>` HTML option element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Advanced form styling](../learn_web_development/Learn_web_development-Extensions-Forms-Advanced_form_styling--9a06c8b0e3.md) · [Customizable select elements](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md) · [HTMLOptionElement](../web-api/Web-API-HTMLOptionElement--4ba0b7c600.md) · [ARIA: option role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-option_role--069252ed5b.md) · [`background-color` CSS property](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md) · [`font-size` CSS property](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/option) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/option/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/option/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.option`

## Reference text

The **`<option>`** [HTML](Web-HTML--861c0fcac6.md) element is used to define an item contained in a [select](Web-HTML-Reference-Elements-select--5496a62684.md), an [optgroup](Web-HTML-Reference-Elements-optgroup--e7688841d8.md), or a [datalist](Web-HTML-Reference-Elements-datalist--1a5abb7417.md) element. As such, `<option>` can represent menu items in popups and other lists of items in an HTML document.

[MDN InteractiveExample — HTML Demo: &lt;option&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/option)

```html interactive-example
<label for="pet-select">Choose a pet:</label>

<select id="pet-select">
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

- [`disabled`](Web-HTML-Reference-Attributes-disabled--91db9ec82b.md)
  - : If this Boolean attribute is set, this option is not checkable. Often browsers gray out such control and it won't receive any browsing event, like mouse clicks or focus-related ones. If this attribute is not set, the element can still be disabled if one of its ancestors is a disabled [optgroup](Web-HTML-Reference-Elements-optgroup--e7688841d8.md) element.
- `label`
  - : This attribute is text for the label indicating the meaning of the option. If the `label` attribute isn't defined, its value is that of the element text content.
- `selected`
  - : If present, this Boolean attribute indicates that the option is initially selected. If the `<option>` element is the descendant of a [select](Web-HTML-Reference-Elements-select--5496a62684.md) element whose [`multiple`](Web-HTML-Reference-Elements-select--5496a62684.md) attribute is not set, only one single `<option>` of this [select](Web-HTML-Reference-Elements-select--5496a62684.md) element may have the `selected` attribute.
- `value`
  - : The content of this attribute represents the value to be submitted with the form, should this option be selected. If this attribute is omitted, the value is taken from the text content of the option element.

## Styling with CSS

Styling `<option>` elements has historically been highly limited. [Customizable select elements](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md) explains newer features that enable their full customization, just like any regular DOM element.

### Legacy option styling

In browsers that don't support the modern customization features (or legacy codebases where they can't be used), the styling available on `<option>` elements depends on the browser and operating system. Depending on the operating system, the [font-size](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) of the owning `<select>` is respected in Firefox and Chromium. Chromium may additionally allow [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color), [background-color](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md), [font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/font-family), [font-variant](../web-css/Web-CSS-Reference-Properties-font-variant--9504f1f345.md), and [text-align](../web-css/Web-CSS-Reference-Properties-text-align--b67fb403b7.md) to be set.

You can find more details about legacy `<option>` styling in [our guide to advanced form styling](../learn_web_development/Learn_web_development-Extensions-Forms-Advanced_form_styling--9a06c8b0e3.md).

## Examples

See [select](Web-HTML-Reference-Elements-select--5496a62684.md) for examples.

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Content categories</a
        >
      </th>
      <td>None.</td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        In traditional <code>&lt;select&gt;</code> elements, only text content is permitted, possibly with escaped characters (like
        <code>&#x26;eacute;</code>). In <a href="../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md">customizable select elements</a>, <code>&lt;option&gt;</code> elements can have any arbitrary content.
      </td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>
        The start tag is mandatory. The end tag is optional if this element is
        immediately followed by another <code>&#x3C;option></code> element or an
        [optgroup](Web-HTML-Reference-Elements-optgroup--e7688841d8.md), or if the parent element has no
        more content.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>
        A [select](Web-HTML-Reference-Elements-select--5496a62684.md), an
        [optgroup](Web-HTML-Reference-Elements-optgroup--e7688841d8.md) or a
        [datalist](Web-HTML-Reference-Elements-datalist--1a5abb7417.md) element.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-option_role--069252ed5b.md"><code>option</code></a></td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>No <code>role</code> permitted</td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLOptionElement](../web-api/Web-API-HTMLOptionElement--4ba0b7c600.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/option)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/option)

## See also

- Other form-related elements: [form](Web-HTML-Reference-Elements-form--e617bd7006.md), [legend](Web-HTML-Reference-Elements-legend--d0798a6b1c.md), [label](Web-HTML-Reference-Elements-label--70bed8b2b6.md), [button](Web-HTML-Reference-Elements-button--7f37a65258.md), [select](Web-HTML-Reference-Elements-select--5496a62684.md), [datalist](Web-HTML-Reference-Elements-datalist--1a5abb7417.md), [optgroup](Web-HTML-Reference-Elements-optgroup--e7688841d8.md), [fieldset](Web-HTML-Reference-Elements-fieldset--ca0fd56182.md), [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md), [input](Web-HTML-Reference-Elements-input--468e218f3a.md), [output](Web-HTML-Reference-Elements-output--98bf6df187.md), [progress](Web-HTML-Reference-Elements-progress--49b10a16ad.md) and [meter](Web-HTML-Reference-Elements-meter--b17168a103.md).
- [Customizable select elements](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md)
