---
title: MDN — rel
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/rel
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5943169a3cd4ab3506242550f6a866690831d50793ebde87b4b776529320695c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 336
---

# MDN — rel

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<a>` HTML anchor element](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) · [Referer header](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) · [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md) · [<a>](Web-SVG-Reference-Element-a--808a2fe716.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/rel) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/rel/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/rel/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.elements.a.rel`

## Reference text

The **`rel`** attribute defines a unique space-separated list of values that define a relationship between a linked resource and the current document. These keywords carry a semantic meaning. You can use this attribute with the following SVG elements:

- [a](Web-SVG-Reference-Element-a--808a2fe716.md)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>Space-separated list of keywords</td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td>None</td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>No</td>
    </tr>
  </tbody>
</table>

The `rel` attribute takes a space-separated list of keywords as a value. Common keywords include:

- `alternate`
  - : Provides an alternate representation of the linked document.
- `author`
  - : Provides a link to the author of the document.
- `bookmark`
  - : Provides a permanent URL to use for bookmarking the section the linking element is most closely associated with.
- `external`
  - : Indicates that the referenced document is not part of the current site.
- `help`
  - : Links to a context-sensitive help document.
- `license`
  - : Links to the copyright license covering the current document.
- `nofollow`
  - : Links to an unendorsed document, or tells the search engine not to follow this link.
- `noopener`
  - : Opens the link without providing the target context access to the document (`window.opener`).
- `noreferrer`
  - : Opens the link without providing the target the [Referer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) header.
- `opener`
  - : The opposite of `noopener`. Opens the link providing the target context access to the document (`window.opener`).
- `privacy-policy`
  - : Indicates that the referenced document is the Privacy policy of the current site.
- `search`
  - : Indicates that the referenced document includes an interface specifically for searching the document.
- `tag`
  - : Gives a tag (identifier) that applies to the current document.
- `terms-of-service`
  - : Indicates that the referenced document contains agreements between the current document's provider and the potential users.
- `prev`
  - : Indicates that the document is a part of a series, and the linked reference links to the previous document.
- `next`
  - : The opposite of `prev`. Indicates that the document is a part of a series, and the linked reference links to the next document.

## Example

```html
<svg viewBox="0 0 150 20" xmlns="http://www.w3.org/2000/svg">
  <a href="https://example.com" rel="external noopener">
    <text x="5" y="15">Website</text>
  </a>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/rel)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/rel)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/rel)

## See also

- [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md)
- [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md)
- [SVGAElement.rel](https://developer.mozilla.org/en-US/docs/Web/API/SVGAElement/rel)
