---
title: MDN — `<hgroup>` HTML heading group element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/hgroup
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 837b7cb3b8b5ce2b260be543a9314d306ebb967cf0728100ec01a319feff2097
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 312
---

# MDN — `<hgroup>` HTML heading group element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md) · [ARIA: group role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md) · [HTML: HyperText Markup Language](Web-HTML--861c0fcac6.md) · [Content categories](Web-HTML-Guides-Content_categories--d5aed06c6f.md) · [`<h1>–<h6>` HTML section heading elements](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) · [`<address>` HTML contact address element](Web-HTML-Reference-Elements-address--cc58e83935.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/hgroup) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/hgroup/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/hgroup/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.hgroup`

## Reference text

The **`<hgroup>`** [HTML](Web-HTML--861c0fcac6.md) element represents a heading and related content. It groups a single [`<h1>–<h6>`](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) element with one or more [`<p>`](Web-HTML-Reference-Elements-p--efd25df974.md).

[MDN InteractiveExample — HTML Demo: &lt;hgroup&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/hgroup)

```html interactive-example
<hgroup>
  <h1>Frankenstein</h1>
  <p>Or: The Modern Prometheus</p>
</hgroup>
<p>
  Victor Frankenstein, a Swiss scientist, has a great ambition: to create
  intelligent life. But when his creature first stirs, he realizes he has made a
  monster. A monster which, abandoned by his master and shunned by everyone who
  sees it, follows Dr Frankenstein to the very ends of the earth.
</p>
```

```css interactive-example
hgroup {
  text-align: right;
  padding-right: 16px;
  border-right: 10px solid #00c8d7;
}

hgroup h1 {
  margin-bottom: 0;
}

hgroup p {
  margin: 0;
  font-weight: bold;
}
```

## Attributes

This element only includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

## Usage notes

The `<hgroup>` element allows the grouping of a heading with any secondary content, such as subheadings, an alternative title, or tagline. Each of these types of content represented as a `<p>` element within the `<hgroup>`.

The `<hgroup>` itself has no impact on the document outline of a web page. Rather, the single allowed heading within the `<hgroup>` contributes to the document outline.

## Examples

```html
<!doctype html>
<title>HTML Standard</title>
<body>
  <hgroup id="document-title">
    <h1>HTML: Living Standard</h1>
    <p>Last Updated 12 July 2022</p>
  </hgroup>
  <p>Some intro to the document.</p>
  <h2>Table of contents</h2>
  <ol id="toc">
    …
  </ol>
  <h2>First section</h2>
  <p>Some intro to the first section.</p>
</body>
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/hgroup)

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
        >, heading content, palpable content.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        Zero or more [p](Web-HTML-Reference-Elements-p--efd25df974.md) elements, followed by one
        [h1](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h2](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md),
        [h3](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h4](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md),
        [h5](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), or [h6](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) element,
        followed by zero or more [p](Web-HTML-Reference-Elements-p--efd25df974.md) elements.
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
          >flow content</a
        >.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <code
          ><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-group_role--654355d62b.md"
            >group</a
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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/hgroup)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/hgroup)

## See also

- Others section-related elements: [body](Web-HTML-Reference-Elements-body--4ad1ad4015.md), [article](Web-HTML-Reference-Elements-article--4ec738c942.md), [section](Web-HTML-Reference-Elements-section--172d75b2e5.md), [aside](Web-HTML-Reference-Elements-aside--187f1b8086.md), [h1](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h2](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h3](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h4](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h5](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [h6](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md), [nav](Web-HTML-Reference-Elements-nav--d0fb363bf0.md), [header](Web-HTML-Reference-Elements-header--c3fa1c92ff.md), [footer](Web-HTML-Reference-Elements-footer--d78e1b741e.md), [address](Web-HTML-Reference-Elements-address--cc58e83935.md);
- [Sections and outlines of an HTML document](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md).
