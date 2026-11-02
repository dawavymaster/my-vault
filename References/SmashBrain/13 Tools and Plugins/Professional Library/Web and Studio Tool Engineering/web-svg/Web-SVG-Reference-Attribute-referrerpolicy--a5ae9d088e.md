---
title: MDN — referrerpolicy
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/referrerpolicy
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b626d03799f73c7d86a3a7ea752b47d89fa165985127162e46efee938af90ffd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 317
---

# MDN — referrerpolicy

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [Referer header](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) · [Referrer-Policy header](../web-http/Web-HTTP-Reference-Headers-Referrer-Policy--6128b453ab.md) · [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md) · [<a>](Web-SVG-Reference-Element-a--808a2fe716.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/referrerpolicy) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/referrerpolicy/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/referrerpolicy/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.elements.a.referrerpolicy`

## Reference text

The **`referrerpolicy`** attribute indicates which referrer information to send when fetching resources or navigating using an SVG `<a>` element's link. You can use this attribute with the following SVG elements:

- [a](Web-SVG-Reference-Element-a--808a2fe716.md)

## Example

```html
<svg viewBox="0 0 150 20" xmlns="http://www.w3.org/2000/svg">
  <a href="https://example.com" referrerpolicy="origin">
    <text x="5" y="15">Website</text>
  </a>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/referrerpolicy)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code>no-referrer</code> | <code>no-referrer-when-downgrade</code> |
        <code>origin</code> | <code>origin-when-cross-origin</code> |
        <code>same-origin</code> | <code>strict-origin</code> |
        <code>strict-origin-when-cross-origin</code> | <code>unsafe-url</code>
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>strict-origin-when-cross-origin</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>No</td>
    </tr>
  </tbody>
</table>

- `no-referrer`
  - : The [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) header will not be sent.
- `no-referrer-when-downgrade`
  - : Sends the full URL ([origin](../glossary/Glossary-Origin--63ebd9f4a6.md), path, and query string) when the protocol security level is the same or better (HTTP→HTTP, HTTP→HTTPS, HTTPS→HTTPS), but sends no header to a less secure destination (HTTPS→HTTP).
- `origin`
  - : The [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) header will only send the [origin](../glossary/Glossary-Origin--63ebd9f4a6.md) of the URL. For example, a document at `https://example.com/page.html` will send `https://example.com/` as the referrer.
- `origin-when-cross-origin`
  - : Sends the full URL when performing a [same-origin](https://developer.mozilla.org/en-US/docs/Glossary/Same-origin_policy) request, but only sends the [origin](../glossary/Glossary-Origin--63ebd9f4a6.md) for cross-origin requests, and sends no header to a less secure destination (HTTPS→HTTP).
- `same-origin`
  - : Only sends the full URL to a [same-origin](https://developer.mozilla.org/en-US/docs/Glossary/Same-origin_policy) request, but sends no header for cross-origin requests.
- `strict-origin`
  - : Sends only the [origin](../glossary/Glossary-Origin--63ebd9f4a6.md) when the protocol security level stays the same, but sends no header to a less secure destination.
- `strict-origin-when-cross-origin`
  - : Default value. Sends the full URL when performing a [same-origin](https://developer.mozilla.org/en-US/docs/Glossary/Same-origin_policy) request, but only sends the [origin](../glossary/Glossary-Origin--63ebd9f4a6.md) for cross-origin requests, and sends no [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) header to a less secure destination.
- `unsafe-url`
  - : Sends the full URL when performing any task regardless of security.
    > [!WARNING]
    > This policy will potentially leak private information when navigating from HTTPS to HTTP.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/referrerpolicy)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/referrerpolicy)

## See also

- [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md)
- [Referrer-Policy](../web-http/Web-HTTP-Reference-Headers-Referrer-Policy--6128b453ab.md) header
- [SVGAElement.referrerPolicy](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement/referrerPolicy)
