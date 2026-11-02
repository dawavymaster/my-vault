---
title: MDN — `<br>` HTML line break element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/br
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9db928755948b5abff5147481679d5137557ae218d0e5332da15d2e1e43dfb87
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 513
---

# MDN — `<br>` HTML line break element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: presentation role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md) · [CSS: Cascading Style Sheets](../web-css/Web-CSS--2f6ea8623d.md) · [`line-height` CSS property](../web-css/Web-CSS-Reference-Properties-line-height--51671039c0.md) · [`margin` CSS property](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md) · [HTML: HyperText Markup Language](Web-HTML--861c0fcac6.md) · [Content categories](Web-HTML-Guides-Content_categories--d5aed06c6f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/br) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/br/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/br/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.br`

## Reference text

The **`<br>`** [HTML](Web-HTML--861c0fcac6.md) element produces a line break in text (carriage-return). It is useful for writing a poem or an address, where the division of lines is significant.

[MDN InteractiveExample — HTML Demo: &lt;br&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/br)

```html interactive-example
<p>
  O'er all the hilltops<br />
  Is quiet now,<br />
  In all the treetops<br />
  Hearest thou<br />
  Hardly a breath;<br />
  The birds are asleep in the trees:<br />
  Wait, soon like these<br />
  Thou too shalt rest.
</p>
```

```css interactive-example
p {
  font-size: 1rem;
  font-family: sans-serif;
  margin: 20px;
}
```

As you can see from the above example, a `<br>` element is included at each point where we want the text to break. The text after the `<br>` begins again at the start of the next line of the text block.

> [!NOTE]
> Do not use `<br>` to create margins between paragraphs; wrap them in [p](Web-HTML-Reference-Elements-p--efd25df974.md) elements and use the [CSS](../web-css/Web-CSS--2f6ea8623d.md) [margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md) property to control their size.

## Attributes

This element's attributes include the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

### Deprecated attributes

- `clear` *[deprecated]*
  - : Indicates where to begin the next line after the break.

## Styling with CSS

The `<br>` element has a single, well-defined purpose — to create a line break in a block of text. As such, it has no dimensions or visual output of its own, and there is very little you can do to style it.

You can set a [margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md) on `<br>` elements themselves to increase the spacing between the lines of text in the block, but this is a bad practice — you should use the [line-height](../web-css/Web-CSS-Reference-Properties-line-height--51671039c0.md) property that was designed for that purpose.

## Accessibility

Creating separate paragraphs of text using `<br>` is not only bad practice, it is problematic for people who navigate with the aid of screen reading technology. Screen readers may announce the presence of the element, but not any content contained within `<br>`s. This can be a confusing and frustrating experience for the person using the screen reader.

Use `<p>` elements, and use CSS properties like [margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md) to control their spacing.

## Examples

### Basic br

In the following example we use `<br>` elements to create line breaks between the different lines of a postal address:

```html
Mozilla<br />
331 E. Evelyn Avenue<br />
Mountain View, CA<br />
94041<br />
USA<br />
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/br)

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
      <td>None; it is a [void element](https://developer.mozilla.org/en-US/docs/Glossary/void%20element).</td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>
        Must have a start tag and must not have an end tag. In XHTML documents,
        write this element as <code>&#x3C;br /></code>.
      </td>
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
        <a href="https://w3c.github.io/html-aria/#dfn-no-corresponding-role"
          >No corresponding role</a
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>
        <a href="https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Roles/none_role"><code>none</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-presentation_role--c25032e803.md"><code>presentation</code></a>
      </td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLBRElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLBRElement)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/br)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/br)

## See also

- [address](Web-HTML-Reference-Elements-address--cc58e83935.md) element
- [p](Web-HTML-Reference-Elements-p--efd25df974.md) element
- [wbr](Web-HTML-Reference-Elements-wbr--1562e44e71.md) element
