---
title: MDN — `<blockquote>` HTML block quotation element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/blockquote
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 34c72fba8caaa2c79009eff170146482f307345413b238f1f3ec1d7afd3c4a2f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 372
---

# MDN — `<blockquote>` HTML block quotation element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS](../glossary/Glossary-CSS--1deefa136a.md) · [ARIA: document structural roles](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md) · [`margin` CSS property](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md) · [`margin-left` CSS property](../web-css/Web-CSS-Reference-Properties-margin-left--7f340a3fd2.md) · [`margin-right` CSS property](../web-css/Web-CSS-Reference-Properties-margin-right--2a01f93b03.md) · [HTML: HyperText Markup Language](Web-HTML--861c0fcac6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/blockquote) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/blockquote/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/blockquote/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.blockquote`

## Reference text

The **`<blockquote>`** [HTML](Web-HTML--861c0fcac6.md) element indicates that the enclosed text is an extended quotation. Usually, this is rendered visually by indentation (see [Notes](#usage_notes) for how to change it). A URL for the source of the quotation may be given using the `cite` attribute, while a text representation of the source can be given using the [cite](Web-HTML-Reference-Elements-cite--0d62321336.md) element.

[MDN InteractiveExample — HTML Demo: &lt;blockquote&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/blockquote)

```html interactive-example
<div>
  <blockquote cite="https://www.huxley.net/bnw/four.html">
    <p>
      Words can be like X-rays, if you use them properly—they'll go through
      anything. You read and you're pierced.
    </p>
  </blockquote>
  <p>—Aldous Huxley, <cite>Brave New World</cite></p>
</div>
```

```css interactive-example
div:has(> blockquote) {
  background-color: #ededed;
  margin: 10px auto;
  padding: 15px;
  border-radius: 5px;
}

blockquote p::before {
  content: "\201C";
}

blockquote p::after {
  content: "\201D";
}

blockquote + p {
  text-align: right;
}
```

## Attributes

This element's attributes include the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- `cite`
  - : A URL that designates a source document or message for the information quoted. This attribute is intended to point to information explaining the context or the reference for the quote.

## Usage notes

According to the specification, attribution for the quotation, if any, must be placed outside the `<blockquote>` element.

To change the indentation applied to the quoted text, use the [CSS](../glossary/Glossary-CSS--1deefa136a.md) [margin-left](../web-css/Web-CSS-Reference-Properties-margin-left--7f340a3fd2.md) and/or [margin-right](../web-css/Web-CSS-Reference-Properties-margin-right--2a01f93b03.md) properties, or the [margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md) shorthand property.

To include shorter quotes inline rather than in a separate block, use the [q](Web-HTML-Reference-Elements-q--7e021ee412.md) (Quotation) element.

## Examples

This example demonstrates the use of the `<blockquote>` element to quote a passage from [RFC 1149](https://www.rfc-editor.org/rfc/rfc1149.html), _A Standard for the Transmission of IP Datagrams on Avian Carriers_.

```html
<blockquote cite="https://datatracker.ietf.org/doc/html/rfc1149">
  <p>
    Avian carriers can provide high delay, low throughput, and low altitude
    service. The connection topology is limited to a single point-to-point path
    for each carrier, used with standard carriers, but many carriers can be used
    without significant interference with each other, outside early spring. This
    is because of the 3D ether space available to the carriers, in contrast to
    the 1D ether used by IEEE802.3. The carriers have an intrinsic collision
    avoidance system, which increases availability.
  </p>
</blockquote>
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/blockquote)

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
        >, sectioning root, palpable content.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Flow content</a
        >.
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
        <code>
          <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-structural_roles--00f00fa109.md"
            >blockquote</a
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
      <td>[HTMLQuoteElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLQuoteElement)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/blockquote)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/blockquote)

## See also

- The [q](Web-HTML-Reference-Elements-q--7e021ee412.md) element for inline quotations.
- The [cite](Web-HTML-Reference-Elements-cite--0d62321336.md) element for source citations.
- [The blockquote element](https://heydonworks.com/article/the-blockquote-element/) via heydonworks.com (2024)
