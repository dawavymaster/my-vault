---
title: MDN — `<dt>` HTML description term element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dt
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b0acaa4549b2d026f66b40dbf0366908ce0d8e44a2158ae74ec9132c025a3763
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 332
---

# MDN — `<dt>` HTML description term element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md) · [ARIA: listitem role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-listitem_role--22b27d1b6b.md) · [HTML: HyperText Markup Language](Web-HTML--861c0fcac6.md) · [Content categories](Web-HTML-Guides-Content_categories--d5aed06c6f.md) · [`<dd>` HTML description details element](Web-HTML-Reference-Elements-dd--411cf2fab6.md) · [`<div>` HTML content division element](Web-HTML-Reference-Elements-div--54711d13fa.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dt) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/dt/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/dt/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.dt`

## Reference text

The **`<dt>`** [HTML](Web-HTML--861c0fcac6.md) element specifies a term in a description or definition list, and as such must be used inside a [dl](Web-HTML-Reference-Elements-dl--762f20a7df.md) element. It is usually followed by a [dd](Web-HTML-Reference-Elements-dd--411cf2fab6.md) element; however, multiple `<dt>` elements in a row indicate several terms that are all defined by the immediate next [dd](Web-HTML-Reference-Elements-dd--411cf2fab6.md) element.

The subsequent [dd](Web-HTML-Reference-Elements-dd--411cf2fab6.md) (**Description Details**) element provides the definition or other related text associated with the term specified using `<dt>`.

[MDN InteractiveExample — HTML Demo: &lt;dt&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dt)

```html interactive-example
<p>Please use the following paint colors for the new house:</p>

<dl>
  <dt>Denim (semigloss finish)</dt>
  <dd>Ceiling</dd>

  <dt>Denim (eggshell finish)</dt>
  <dt>Evening Sky (eggshell finish)</dt>
  <dd>Layered on the walls</dd>
</dl>
```

```css interactive-example
p,
dl {
  font:
    1rem "Fira Sans",
    sans-serif;
}

dl > dt {
  font-weight: normal;
  font-style: oblique;
}

dd {
  margin-bottom: 1rem;
}
```

## Attributes

This element only includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

## Examples

For examples, see the [examples provided for the `<dl>` element](Web-HTML-Reference-Elements-dl--762f20a7df.md).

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
          >Flow content</a
        >, but with no [header](Web-HTML-Reference-Elements-header--c3fa1c92ff.md),
        [footer](Web-HTML-Reference-Elements-footer--d78e1b741e.md), sectioning content or heading content
        descendants.
      </td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>
        The start tag is required. The end tag may be omitted if this element is
        immediately followed by another <code>&#x3C;dt></code> element or a
        [dd](Web-HTML-Reference-Elements-dd--411cf2fab6.md) element, or if there is no more content in
        the parent element.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>
        A [dl](Web-HTML-Reference-Elements-dl--762f20a7df.md) or (in [WHATWG](https://developer.mozilla.org/en-US/docs/Glossary/WHATWG) HTML,
        [W3C](https://developer.mozilla.org/en-US/docs/Glossary/W3C) HTML 5.2 and later) a
        [div](Web-HTML-Reference-Elements-div--54711d13fa.md) that is a child of a
        [dl](Web-HTML-Reference-Elements-dl--762f20a7df.md).<br />This element can be used before a
        [dd](Web-HTML-Reference-Elements-dd--411cf2fab6.md) or another <code>&lt;dt&gt;</code>
        element.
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
        <code
          ><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-listitem_role--22b27d1b6b.md"
            >listitem</a
          ></code
        >
      </td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>
        [HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md) Up to Gecko 1.9.2 (Firefox 4)
        inclusive, Firefox implements the
        [HTMLSpanElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSpanElement) interface for this element.
      </td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dt)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dt)

## See also

- [dl](Web-HTML-Reference-Elements-dl--762f20a7df.md)
- [dd](Web-HTML-Reference-Elements-dd--411cf2fab6.md)
