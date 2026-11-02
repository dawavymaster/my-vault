---
title: MDN — `<noscript>` HTML noscript element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/noscript
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 440115532db88ba618acf56290496ee4d96eedbaa65a1b610d3ccd05579365b9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 394
---

# MDN — `<noscript>` HTML noscript element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md) · [Text](../web-api/Web-API-Text--2792566aeb.md) · [HTML: HyperText Markup Language](Web-HTML--861c0fcac6.md) · [Content categories](Web-HTML-Guides-Content_categories--d5aed06c6f.md) · [`<head>` HTML document metadata (header) element](Web-HTML-Reference-Elements-head--336bfe1d0c.md) · [`<link>` HTML external resource link element](Web-HTML-Reference-Elements-link--3d96bb0983.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/noscript) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/noscript/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/noscript/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.noscript`

## Reference text

The **`<noscript>`** [HTML](Web-HTML--861c0fcac6.md) element defines a section of HTML to be inserted if a script type on the page is unsupported or if scripting is currently turned off in the browser.

## Attributes

This element only includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

## Examples

```html
<noscript>
  <!-- anchor linking to external file -->
  <a href="https://www.mozilla.org/">External Link</a>
</noscript>
<p>Rocks!</p>
```

### Result with scripting enabled

Rocks!

### Result with scripting disabled

[External Link](https://www.mozilla.org/)

Rocks!

## Usage notes

The `<noscript>` element represents its children differently depending on if scripting is enabled:

- If scripting is disabled the `<noscript>` element represents its children as [HTML content](../web-api/Web-API-HTMLElement--e83df8ee38.md).
- If scripting is enabled, the `<noscript>` element represents its children as [text](../web-api/Web-API-Text--2792566aeb.md).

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
          >Metadata content</a
        >,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >flow content</a
        >,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >phrasing content</a
        >.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        When scripting is disabled and when it is a descendant of the
        [head](Web-HTML-Reference-Elements-head--336bfe1d0c.md) element: in any order, zero or more
        [link](Web-HTML-Reference-Elements-link--3d96bb0983.md) elements, zero or more
        [style](Web-HTML-Reference-Elements-style--95c6887f65.md) elements, and zero or more
        [meta](Web-HTML-Reference-Elements-meta--bd56857722.md) elements.<br />When scripting is
        disabled and when it isn't a descendant of the
        [head](Web-HTML-Reference-Elements-head--336bfe1d0c.md) element: any
        <a
          href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >transparent content</a
        >, but no <code>&#x3C;noscript></code> element must be among its
        descendants.<br />Otherwise: flow content or phrasing content.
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
        >, if there are no ancestor <code>&#x3C;noscript></code> element, or in
        a [head](Web-HTML-Reference-Elements-head--336bfe1d0c.md) element (but only for an HTML
        document), here again if there are no ancestor
        <code>&#x3C;noscript></code> element.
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
      <td>[HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/noscript)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/noscript)
