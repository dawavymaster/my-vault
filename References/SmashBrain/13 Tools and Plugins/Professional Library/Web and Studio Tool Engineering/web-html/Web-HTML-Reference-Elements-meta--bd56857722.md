---
title: MDN — `<meta>` HTML metadata element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3a04a138ba6cda9b339cf58bd7d27326db66a51a58cb5470a89255590cbc9ffc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 869
---

# MDN — `<meta>` HTML metadata element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [What's in the head? Web page metadata](../learn_web_development/Learn_web_development-Core-Structuring_content-Webpage_metadata--974c723f31.md) · [HTMLMetaElement](../web-api/Web-API-HTMLMetaElement--6c3ed3fe25.md) · [Using media queries](../web-css/Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md) · [HTML: HyperText Markup Language](Web-HTML--861c0fcac6.md) · [Content categories](Web-HTML-Guides-Content_categories--d5aed06c6f.md) · [`<base>` HTML document base URL element](Web-HTML-Reference-Elements-base--1ad2123a63.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/meta/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/meta/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.meta`

## Reference text

The **`<meta>`** [HTML](Web-HTML--861c0fcac6.md) element represents [metadata](https://developer.mozilla.org/en-US/docs/Glossary/Metadata) that cannot be represented by other meta-related elements, such as [base](Web-HTML-Reference-Elements-base--1ad2123a63.md), [link](Web-HTML-Reference-Elements-link--3d96bb0983.md), [script](Web-HTML-Reference-Elements-script--95b9671d49.md), [style](Web-HTML-Reference-Elements-style--95c6887f65.md), or [title](Web-HTML-Reference-Elements-title--b784dd339b.md).

The type of metadata provided by the `<meta>` element can be one of the following:

- If the [`name`](Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md) attribute is set, the `<meta>` element provides _document-level metadata_ that applies to the whole page.
- If the [`http-equiv`](Web-HTML-Reference-Elements-meta-http-equiv--26638353b8.md) attribute is set, the `<meta>` element acts as a _pragma directive_ to simulate directives that could otherwise be given by an HTTP header.
- If the [`charset`](#charset) attribute is set, the `<meta>` element is a _charset declaration_, giving the character encoding in which the document is encoded.
- If the [`itemprop`](Web-HTML-Reference-Global_attributes-itemprop--d22ddd1dfb.md) attribute is set, the `<meta>` element provides _user-defined metadata_.

## Attributes

This element includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

> [!NOTE]
> The [`name`](Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md) attribute has a specific meaning for the `<meta>` element.
> The [`itemprop`](Web-HTML-Reference-Global_attributes-itemprop--d22ddd1dfb.md) attribute must not be set on a `<meta>` element that includes a [`name`](Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md), [`http-equiv`](Web-HTML-Reference-Elements-meta-http-equiv--26638353b8.md), or [`charset`](#charset) attribute.

- `charset`
  - : This attribute declares the document's character encoding. If the attribute is present, its value must be an ASCII case-insensitive match for the string `"utf-8"`, because UTF-8 is the only valid encoding for HTML5 documents. `<meta>` elements which declare a character encoding must be located entirely within the first 1024 bytes of the document.
- [`content`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/content)
  - : This attribute contains the value for the [`http-equiv`](Web-HTML-Reference-Elements-meta-http-equiv--26638353b8.md) or [`name`](Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md) attribute, depending on which is used.
- [`http-equiv`](Web-HTML-Reference-Elements-meta-http-equiv--26638353b8.md)
  - : Defines a pragma directive, which are instructions for the browser for processing the document.
    The attribute's name is short for `http-equivalent` because the allowed values are names of equivalent HTTP headers.
- `media`
  - : The `media` attribute defines which media the theme color defined in the `content` attribute should be applied to.
    Its value is a [media query](../web-css/Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md), which defaults to `all` if the attribute is missing.
    This attribute is only relevant when the element's [`name`](Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md) attribute is set to [`theme-color`](Web-HTML-Reference-Elements-meta-name-theme-color--7147e235c5.md).
    Otherwise, it has no effect, and should not be included.
- [`name`](Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md)
  - : The `name` and `content` attributes can be used together to provide document metadata in terms of name-value pairs, with the `name` attribute giving the metadata name, and the `content` attribute giving the value.

## Examples

### Setting a meta description

The following `<meta>` tag provides a `description` as metadata for the web page:

```html
<meta
  name="description"
  content="The HTML reference describes all elements and attributes of HTML, including global attributes that apply to all elements." />
```

### Setting a page redirect

The following example uses `http-equiv="refresh"` to direct the browser to perform a redirect.
The `content="3;url=https://www.mozilla.org"` attribute will redirect page to `https://www.mozilla.org` after 3 seconds:

```html
<meta http-equiv="refresh" content="3;url=https://www.mozilla.org" />
```

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <th>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Content categories</a
        >
      </th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Metadata content</a
        >. If the <a href="Web-HTML-Reference-Global_attributes-itemprop--d22ddd1dfb.md"><code>itemprop</code></a> attribute is present:
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >flow content</a
        >,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >phrasing content</a
        >.
      </td>
    </tr>
    <tr>
      <th>Permitted content</th>
      <td>None; it is a [void element](https://developer.mozilla.org/en-US/docs/Glossary/void%20element).</td>
    </tr>
    <tr>
      <th>Tag omission</th>
      <td>Must have a start tag and must not have an end tag.</td>
    </tr>
    <tr>
      <th>Permitted parents</th>
      <td>
        <ul>
          <li>
            <code>&#x3C;meta charset></code>,
            <code>&#x3C;meta http-equiv></code>: a
            [head](Web-HTML-Reference-Elements-head--336bfe1d0c.md) element. If the
            <a href="Web-HTML-Reference-Elements-meta-http-equiv--26638353b8.md"><code>http-equiv</code></a> is not an
            encoding declaration, it can also be inside a
            [noscript](Web-HTML-Reference-Elements-noscript--18c4c531f6.md) element, itself inside a
            <code>&#x3C;head></code> element.
          </li>
          <li>
            <code>&#x3C;meta name></code>: any element that accepts
            <a
              href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
              >metadata content</a
            >.
          </li>
          <li>
            <code>&#x3C;meta itemprop></code>: any element that accepts
            <a
              href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
              >metadata content</a
            >
            or
            <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
              >flow content</a
            >.
          </li>
        </ul>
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
      <th>DOM interface</th>
      <td>[HTMLMetaElement](../web-api/Web-API-HTMLMetaElement--6c3ed3fe25.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/meta)

## See also

- [Standard metadata names](Web-HTML-Reference-Elements-meta-name--f2484bd4ac.md)
- [Learn: `<meta>`](../learn_web_development/Learn_web_development-Core-Structuring_content-Webpage_metadata--974c723f31.md)
