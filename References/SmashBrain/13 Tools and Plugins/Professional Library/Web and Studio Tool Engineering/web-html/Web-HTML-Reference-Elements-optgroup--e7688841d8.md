---
title: MDN — `<optgroup>` HTML option group element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/optgroup
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2b440f97b06aeeae290794082fc5ed4d7d916f597fbc609d59cb41709e7ee7e5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 362
---

# MDN — `<optgroup>` HTML option group element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Customizable select elements](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md) · [ARIA: group role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md) · [HTML: HyperText Markup Language](Web-HTML--861c0fcac6.md) · [Content categories](Web-HTML-Guides-Content_categories--d5aed06c6f.md) · [`disabled` HTML attribute](Web-HTML-Reference-Attributes-disabled--91db9ec82b.md) · [`<button>` HTML button element](Web-HTML-Reference-Elements-button--7f37a65258.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/optgroup) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/optgroup/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/optgroup/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.optgroup`

## Reference text

The **`<optgroup>`** [HTML](Web-HTML--861c0fcac6.md) element creates a grouping of options within a [select](Web-HTML-Reference-Elements-select--5496a62684.md) element.

[MDN InteractiveExample — HTML Demo: &lt;optgroup&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/optgroup)

```html interactive-example
<label for="dino-select">Choose a dinosaur:</label>
<select id="dino-select">
  <optgroup label="Theropods">
    <option>Tyrannosaurus</option>
    <option>Velociraptor</option>
    <option>Deinonychus</option>
  </optgroup>
  <optgroup label="Sauropods">
    <option>Diplodocus</option>
    <option>Saltasaurus</option>
    <option>Apatosaurus</option>
  </optgroup>
</select>
```

```css interactive-example
label {
  display: block;
  margin-bottom: 10px;
}
```

## Attributes

This element includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- [`disabled`](Web-HTML-Reference-Attributes-disabled--91db9ec82b.md)
  - : If this Boolean attribute is set, none of the items in this option group is selectable. Often browsers gray out such control and it won't receive any browsing events, like mouse clicks or focus-related ones.
- `label`
  - : The name of the group of options, which the browser can use when labeling the options in the user interface. This attribute is mandatory if this element is used.

## Usage notes

Optgroup elements may not be nested.

In [customizable `<select>` elements](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md), the [legend](Web-HTML-Reference-Elements-legend--d0798a6b1c.md) element is allowed as a child of `<optgroup>`, to provide a label that is easy to target and style. This replaces any text set in the `<optgroup>` element's `label` attribute, and it has the same semantics.

## Examples

```html
<select>
  <optgroup label="Group 1">
    <option>Option 1.1</option>
  </optgroup>
  <optgroup label="Group 2">
    <option>Option 2.1</option>
    <option>Option 2.2</option>
  </optgroup>
  <optgroup label="Group 3" disabled>
    <option>Option 3.1</option>
    <option>Option 3.2</option>
    <option>Option 3.3</option>
  </optgroup>
</select>
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/optgroup)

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
      <td>Zero or more [option](Web-HTML-Reference-Elements-option--fc17878b99.md) elements. In <a href="../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md">customizable select elements</a>, a [legend](Web-HTML-Reference-Elements-legend--d0798a6b1c.md) element is permitted as a child of <code>&lt;optgroup&gt;</code>.</td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>
        The start tag is mandatory. The end tag is optional if this element is
        immediately followed by another <code>&#x3C;optgroup></code> element, or
        if the parent element has no more content.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>A [select](Web-HTML-Reference-Elements-select--5496a62684.md) element.</td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md"><code>group</code></a></td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>No <code>role</code> permitted</td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLOptGroupElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLOptGroupElement)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/optgroup)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/optgroup)

## See also

- Other form-related elements: [form](Web-HTML-Reference-Elements-form--e617bd7006.md), [legend](Web-HTML-Reference-Elements-legend--d0798a6b1c.md), [label](Web-HTML-Reference-Elements-label--70bed8b2b6.md), [button](Web-HTML-Reference-Elements-button--7f37a65258.md), [select](Web-HTML-Reference-Elements-select--5496a62684.md), [datalist](Web-HTML-Reference-Elements-datalist--1a5abb7417.md), [option](Web-HTML-Reference-Elements-option--fc17878b99.md), [fieldset](Web-HTML-Reference-Elements-fieldset--ca0fd56182.md), [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md), [input](Web-HTML-Reference-Elements-input--468e218f3a.md), [output](Web-HTML-Reference-Elements-output--98bf6df187.md), [progress](Web-HTML-Reference-Elements-progress--49b10a16ad.md) and [meter](Web-HTML-Reference-Elements-meter--b17168a103.md).
- [Customizable select elements](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md)
