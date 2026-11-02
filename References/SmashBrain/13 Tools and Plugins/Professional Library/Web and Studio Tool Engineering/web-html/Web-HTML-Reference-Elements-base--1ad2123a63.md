---
title: MDN — `<base>` HTML document base URL element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/base
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 04b439a18525f9b587f10ced33bcc687efa9a07f3b8f3e38b7bf5dfbf41441f3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 566
---

# MDN — `<base>` HTML document base URL element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Node: baseURI property](../web-api/Web-API-Node-baseURI--386fa301b5.md) · [HTML: HyperText Markup Language](Web-HTML--861c0fcac6.md) · [Content categories](Web-HTML-Guides-Content_categories--d5aed06c6f.md) · [`<a>` HTML anchor element](Web-HTML-Reference-Elements-a--07936cb586.md) · [`<area>` HTML image map area element](Web-HTML-Reference-Elements-area--c7ff5b173a.md) · [`<form>` HTML form element](Web-HTML-Reference-Elements-form--e617bd7006.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/base) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/base/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/base/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.base`

## Reference text

The **`<base>`** [HTML](Web-HTML--861c0fcac6.md) element specifies the base URL to use for all _relative_ URLs in a document. There can be only one `<base>` element in a document.

A document's used base URL can be accessed by scripts with [Node.baseURI](../web-api/Web-API-Node-baseURI--386fa301b5.md). If the document has no `<base>` elements, then `baseURI` defaults to [location.href](https://developer.mozilla.org/en-US/docs/Web/API/location/href).

## Attributes

This element's attributes include the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

> [!WARNING]
> A `<base>` element must have an `href` attribute, a `target` attribute, or both.
> If at least one of these attributes are specified, the `<base>` element **must** come before other elements with attribute values that are URLs, such as a [link](Web-HTML-Reference-Elements-link--3d96bb0983.md)'s `href` attribute.

- `href`
  - : The base URL to be used throughout the document for relative URLs.
    Absolute and relative URLs are allowed.
    [`data:`](../web-uri/Web-URI-Reference-Schemes-data--70936cbe8a.md) and [`javascript:`](../web-uri/Web-URI-Reference-Schemes-javascript--32a967a624.md) URLs are not allowed.
- `target`
  - : A **keyword** or **author-defined name** of the default [browsing context](https://developer.mozilla.org/en-US/docs/Glossary/browsing%20context) to show the results of navigation from [a](Web-HTML-Reference-Elements-a--07936cb586.md), [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md), or [form](Web-HTML-Reference-Elements-form--e617bd7006.md) elements without explicit `target` attributes. The following keywords have special meanings:
    - `_self` (default): Show the result in the current browsing context.
    - `_blank`: Show the result in a new, unnamed browsing context.
    - `_parent`: Show the result in the parent browsing context of the current one, if the current page is inside a frame. If there is no parent, acts the same as `_self`.
    - `_top`: Show the result in the topmost browsing context (the browsing context that is an ancestor of the current one and has no parent). If there is no parent, acts the same as `_self`.

## Usage notes

### Multiple \<base> elements

If multiple `<base>` elements are used, only the first `href` and first `target` are obeyed — all others are ignored.

### In-page anchors

Links pointing to a fragment in the document — e.g., `<a href="#some-id">` — are resolved with the `<base>`, triggering an HTTP request to the base URL with the fragment attached.

For example, given `<base href="https://example.com/">` and this link: `<a href="#anchor">To anchor</a>`. The link points to `https://example.com/#anchor`.

### target may not contain ASCII newline, tab, or <

If the [`target`](#target) attribute contains an ASCII newline, tab, or the `<` character, the value is reset to `_blank`.
This is to prevent dangling markup injection attacks, a script-less attack in which an unclosed `target` attribute is injected into the page so that any text that follows is captured until the browser reaches a character that closes the attribute.

### Open Graph

[Open Graph](https://ogp.me/) tags do not acknowledge `<base>`, and should always have full absolute URLs. For example:

```html
<meta property="og:image" content="https://example.com/thumbnail.jpg" />
```

## Examples

```html
<base href="https://www.example.com/" />
<base target="_blank" />
<base target="_top" href="https://example.com/" />
```

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Content categories</a>
      </th>
      <td>Metadata content.</td>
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
        A [head](Web-HTML-Reference-Elements-head--336bfe1d0c.md) that doesn't contain another <code>&lt;base&gt;</code> element.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <a href="https://w3c.github.io/html-aria/#dfn-no-corresponding-role">No corresponding role</a>
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>No <code>role</code> permitted</td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLBaseElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLBaseElement)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/base)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/base)
