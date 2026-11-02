---
title: MDN — `<legend>` HTML field set legend element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/legend
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7723c3e5270c5d4caaa1ba616f5f28eb71da0da39ac6d7cf0bd196fed52cf898
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 283
---

# MDN — `<legend>` HTML field set legend element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Customizable select elements](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md) · [ARIA: form role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-form_role--f2aa68441a.md) · [HTML: HyperText Markup Language](Web-HTML--861c0fcac6.md) · [Content categories](Web-HTML-Guides-Content_categories--d5aed06c6f.md) · [`<h1>–<h6>` HTML section heading elements](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) · [`<fieldset>` HTML field set element](Web-HTML-Reference-Elements-fieldset--ca0fd56182.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/legend) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/legend/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/legend/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.legend`

## Reference text

The **`<legend>`** [HTML](Web-HTML--861c0fcac6.md) element represents a caption for the content of its parent [fieldset](Web-HTML-Reference-Elements-fieldset--ca0fd56182.md).

In [customizable `<select>` elements](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md), the `<legend>` element is allowed as a child of `<optgroup>`, to provide a label that is easy to target and style. This replaces any text set in the `<optgroup>` element's `label` attribute, and it has the same semantics.

[MDN InteractiveExample — HTML Demo: &lt;legend&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/legend)

```html interactive-example
<fieldset>
  <legend>Choose your favorite monster</legend>

  <input type="radio" id="kraken" name="monster" value="K" />
  <label for="kraken">Kraken</label><br />

  <input type="radio" id="sasquatch" name="monster" value="S" />
  <label for="sasquatch">Sasquatch</label><br />

  <input type="radio" id="mothman" name="monster" value="M" />
  <label for="mothman">Mothman</label>
</fieldset>
```

```css interactive-example
legend {
  background-color: black;
  color: white;
  padding: 3px 6px;
}

input {
  margin: 0.4rem;
}
```

## Attributes

This element only includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

## Examples

See [form](Web-HTML-Reference-Elements-form--e617bd7006.md) for examples on `<legend>`.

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
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Phrasing content</a
        >
        and
        <a href="Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md">headings</a>
        (h1–h6 elements).
      </td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>None, both the starting and ending tag are mandatory.</td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>
        A [fieldset](Web-HTML-Reference-Elements-fieldset--ca0fd56182.md) whose first child is this
        <code>&#x3C;legend></code> element. In <a href="../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md">customizable select elements</a>, a <code>&#x3C;legend></code> element is permitted as a child of [optgroup](Web-HTML-Reference-Elements-optgroup--e7688841d8.md) .
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <a href="https://w3c.github.io/html-aria/#dfn-no-corresponding-role"
          >No corresponding role</a
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>No <code>role</code> permitted</td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLLegendElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLegendElement)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/legend)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/legend)

## See also

- [ARIA: Form role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-form_role--f2aa68441a.md)
