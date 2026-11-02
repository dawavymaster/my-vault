---
title: MDN — `<small>` HTML side comment element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/small
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8ade845c363d24953814b69a51661ae5292b4c1620bd5cf8b5cf0465931ea9b6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 306
---

# MDN — `<small>` HTML side comment element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md) · [ARIA: generic role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-generic_role--8294a24774.md) · [HTML: HyperText Markup Language](Web-HTML--861c0fcac6.md) · [Content categories](Web-HTML-Guides-Content_categories--d5aed06c6f.md) · [`<b>` HTML bring attention to element](Web-HTML-Reference-Elements-b--2011e44237.md) · [`<i>` HTML idiomatic text element](Web-HTML-Reference-Elements-i--9ee99add9f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/small) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/small/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/small/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.small`

## Reference text

The **`<small>`** [HTML](Web-HTML--861c0fcac6.md) element represents side-comments and small print, like copyright and legal text, independent of its styled presentation. By default, it renders text within it one font-size smaller, such as from `small` to `x-small`.

[MDN InteractiveExample — HTML Demo: &lt;small&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/small)

```html interactive-example
<p>
  MDN Web Docs is a learning platform for Web technologies and the software that
  powers the Web.
</p>

<hr />

<p>
  <small
    >The content is licensed under a Creative Commons Attribution-ShareAlike 2.5
    Generic License.</small
  >
</p>
```

```css interactive-example
small {
  font-size: 0.7em;
}
```

## Attributes

This element only includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

## Examples

### Basic usage

```html
<p>
  This is the first sentence.
  <small>This whole sentence is in small letters.</small>
</p>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/small)

### CSS alternative

```html
<p>
  This is the first sentence.
  <span class="small">This whole sentence is in small letters.</span>
</p>
```

```css
.small {
  font-size: 0.8em;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/small)

## Notes

Although the `<small>` element, like the [b](Web-HTML-Reference-Elements-b--2011e44237.md) and [i](Web-HTML-Reference-Elements-i--9ee99add9f.md) elements, may be perceived to violate the principle of separation between structure and presentation, all three are valid in HTML. Authors are encouraged to use their best judgment when determining whether to use `<small>` or CSS.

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
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Phrasing content</a
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>None; must have both a start tag and an end tag.</td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>
        Any element that accepts
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >phrasing content</a
        >, or any element that accepts
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >flow content</a
        >.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <code
          ><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-generic_role--8294a24774.md"
            >generic</a
          ></code
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>Any</td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/small)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/small)

## See also

- [b](Web-HTML-Reference-Elements-b--2011e44237.md)
- [sub](Web-HTML-Reference-Elements-sub--107e6b3ef8.md) and [sup](Web-HTML-Reference-Elements-sup--00a10e9fd8.md)
- [font](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/font)
- [style](Web-HTML-Reference-Elements-style--95c6887f65.md)
