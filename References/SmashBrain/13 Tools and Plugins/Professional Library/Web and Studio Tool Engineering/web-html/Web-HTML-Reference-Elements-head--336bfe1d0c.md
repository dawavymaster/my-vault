---
title: MDN — `<head>` HTML document metadata (header) element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/head
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b4493a0c5d0f4532b089106698f8fdf73f6091e019284d8bbb7186f5d7cef676
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 340
---

# MDN — `<head>` HTML document metadata (header) element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML: HyperText Markup Language](Web-HTML--861c0fcac6.md) · [Content categories](Web-HTML-Guides-Content_categories--d5aed06c6f.md) · [`<base>` HTML document base URL element](Web-HTML-Reference-Elements-base--1ad2123a63.md) · [`<header>` HTML header element](Web-HTML-Reference-Elements-header--c3fa1c92ff.md) · [`<html>` HTML document root element](Web-HTML-Reference-Elements-html--8e0215d858.md) · [`<iframe>` HTML inline frame element](Web-HTML-Reference-Elements-iframe--10294105bd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/head) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/head/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/head/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.head`

## Reference text

The **`<head>`** [HTML](Web-HTML--861c0fcac6.md) element contains machine-readable information ([metadata](https://developer.mozilla.org/en-US/docs/Glossary/metadata)) about the document, like its [title](Web-HTML-Reference-Elements-title--b784dd339b.md), [scripts](Web-HTML-Reference-Elements-script--95b9671d49.md), and [style sheets](Web-HTML-Reference-Elements-style--95c6887f65.md). There can be only one `<head>` element in an HTML document.

> [!NOTE]
> `<head>` primarily holds information for machine processing, not human-readability. For human-visible information, like top-level headings and listed authors, see the [header](Web-HTML-Reference-Elements-header--c3fa1c92ff.md) element.

## Attributes

This element includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- `profile` *[deprecated]*
  - : The [URI](https://developer.mozilla.org/en-US/docs/Glossary/URI)s of one or more metadata profiles, separated by [white space](https://developer.mozilla.org/en-US/docs/Glossary/whitespace).

## Examples

```html
<!doctype html>
<html lang="en-US">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width" />
    <title>Document title</title>
  </head>
</html>
```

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
        <p>
          If the document is an [iframe](Web-HTML-Reference-Elements-iframe--10294105bd.md)
          <a href="Web-HTML-Reference-Elements-iframe--10294105bd.md"><code>srcdoc</code></a> document, or if title
          information is available from a higher level protocol (like the
          subject line in HTML email), zero or more elements of metadata
          content.
        </p>
        <p>
          Otherwise, one or more elements of metadata content where exactly one
          is a [title](Web-HTML-Reference-Elements-title--b784dd339b.md) element.
        </p>
      </td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>
        The start tag may be omitted if the first thing inside the
        <code>&#x3C;head></code> element is an element.<br />The end tag may be
        omitted if the first thing following the
        <code>&#x3C;head></code> element is not a space character or a comment.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>An [html](Web-HTML-Reference-Elements-html--8e0215d858.md) element, as its first child.</td>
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
      <td>[HTMLHeadElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLHeadElement)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/head)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/head)

## See also

- Elements that can be used inside the `<head>`:
  - [title](Web-HTML-Reference-Elements-title--b784dd339b.md)
  - [base](Web-HTML-Reference-Elements-base--1ad2123a63.md)
  - [link](Web-HTML-Reference-Elements-link--3d96bb0983.md)
  - [style](Web-HTML-Reference-Elements-style--95c6887f65.md)
  - [meta](Web-HTML-Reference-Elements-meta--bd56857722.md)
  - [script](Web-HTML-Reference-Elements-script--95b9671d49.md)
  - [noscript](Web-HTML-Reference-Elements-noscript--18c4c531f6.md)
  - [template](Web-HTML-Reference-Elements-template--d459404402.md)
