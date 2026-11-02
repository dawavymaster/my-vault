---
title: MDN — `<hr>` HTML thematic break (horizontal rule) element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/hr
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 33d4f132452e11f438139bc3f13634668d175e7fb46bad836d77782d82b0a310
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 500
---

# MDN — `<hr>` HTML thematic break (horizontal rule) element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: presentation role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md) · [ARIA: separator role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-separator_role--a80d5b2f28.md) · [`border-color` CSS property](../web-css/Web-CSS-Reference-Properties-border-color--f1fc4640ec.md) · [`border-style` CSS property](../web-css/Web-CSS-Reference-Properties-border-style--d125c3721e.md) · [HTML: HyperText Markup Language](Web-HTML--861c0fcac6.md) · [Content categories](Web-HTML-Guides-Content_categories--d5aed06c6f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/hr) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/hr/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/hr/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.hr`

## Reference text

The **`<hr>`** [HTML](Web-HTML--861c0fcac6.md) element represents a thematic break between elements: for example, a change of scene in a story, or a shift of topic within a section.

[MDN InteractiveExample — HTML Demo: &lt;hr&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/hr)

```html interactive-example
<p>§1: The first rule of Fight Club is: You do not talk about Fight Club.</p>

<hr />

<p>§2: The second rule of Fight Club is: Always bring cupcakes.</p>
```

```css interactive-example
hr {
  border: none;
  border-top: 3px double #333333;
  color: #333333;
  overflow: visible;
  text-align: center;
  height: 5px;
}

hr::after {
  background: white;
  content: "§";
  padding: 0 4px;
  position: relative;
  top: -13px;
}
```

## Attributes

This element's attributes include the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- `align` *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Sets the alignment of the rule on the page. If no value is specified, the default value is `left`.
- `color` *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Sets the color of the rule through color name or hexadecimal value.
- `noshade` *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Sets the rule to have no shading.
- `size` *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Sets the height, in pixels, of the rule.
- `width` *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Sets the length of the rule on the page through a pixel or percentage value.

## Usage notes

Historically, the `<hr>` element has always been presented as a horizontal rule or line. While it may still be displayed as a horizontal rule in visual browsers, this element is now defined in semantic terms, rather than presentational terms. Therefore, if you wish to draw a horizontal line, you should do so by adding a border to an existing element using CSS.

The `border-*` properties (for example, [border-style](../web-css/Web-CSS-Reference-Properties-border-style--d125c3721e.md) and [border-color](../web-css/Web-CSS-Reference-Properties-border-color--f1fc4640ec.md)) allow you to significantly customize a line's appearance, whether you are customizing an `<hr>` element or a border drawn on a different element.

## Example

### Thematic break between paragraphs

The following example adds a thematic break between paragraph-level elements.

#### HTML

```html
<article>
  <p>
    This is the first paragraph of text. This is the first paragraph of text.
    This is the first paragraph of text. This is the first paragraph of text.
  </p>
  <hr />
  <p>
    This is the second paragraph of text. This is the second paragraph of text.
    This is the second paragraph of text. This is the second paragraph of text.
  </p>
</article>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/hr)

### Thematic break between list items

The `<hr>` tag can be placed within a list item for visual separation, to create a separator between sections of a list.

#### HTML

```html
<ul>
  <li>Cut</li>
  <li>Copy</li>
  <li>Paste</li>
  <li role="presentation"><hr /></li>
  <li>Delete</li>
</ul>
```

```css hidden
ul {
  list-style-type: none;
  display: flex;
  flex-direction: column;
  gap: 0.25rem;
  width: 100px;
  margin: 0.75rem;
  padding: 0.75rem;
  border: 1px solid lightgrey;
}
hr {
  margin-block: 0.2rem;
  color: lightgrey;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/hr)

### Thematic break between select options

The `<hr>` element is allowed inside a `<select>` element to create a visual separator between `<option>` elements.

#### HTML

```html
<select>
  <option value="">--Choose an option--</option>
  <hr />
  <option value="option1">Option 1</option>
  <option value="option2">Option 2</option>
  <hr />
  <option value="option3">Option 3</option>
  <option value="option4">Option 4</option>
</select>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/hr)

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
        >.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>None; it is a [void element](https://developer.mozilla.org/en-US/docs/Glossary/void%20element).</td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>Must have a start tag and must not have an end tag.</td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>
        <ul>
          <li>Any element that accepts <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">flow content</a></li>
          <li><a href="Web-HTML-Reference-Elements-select--5496a62684.md"><code>&lt;select></code></a> element</li>
        </ul>
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-separator_role--a80d5b2f28.md"><code>separator</code></a></td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md"><code>presentation</code></a> or <a href="https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/none_role"><code>none</code></a>
      </td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLHRElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLHRElement)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/hr)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/hr)

## See also

- [p](Web-HTML-Reference-Elements-p--efd25df974.md)
- [`<hr>` in `<select>`](Web-HTML-Reference-Elements-select--5496a62684.md)
