---
title: MDN — autofocus
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/autofocus
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a505634809a2a71f108e3a1e9f2df1413ee6f4d2937ea8777864cb5feffd8393
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 279
---

# MDN — autofocus

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Boolean attribute (HTML)](../glossary/Glossary-Boolean-HTML--f99b777725.md) · [`autofocus` HTML global attribute](../web-html/Web-HTML-Reference-Global_attributes-autofocus--f795b457e4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/autofocus) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/autofocus/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/autofocus/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.global_attributes.autofocus`

## Reference text

The **`autofocus`** global SVG attribute defines a focusable element to be focused after it's connected to a document. The attribute has no effect if the element is not already focusable.

The `autofocus` attribute has an HTML counterpart: [`autofocus`](../web-html/Web-HTML-Reference-Global_attributes-autofocus--f795b457e4.md). No more than one element in the document may have the `autofocus` attribute. If applied to multiple elements, the first one will receive focus.

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code><a href="../glossary/Glossary-Boolean-HTML--f99b777725.md">boolean attribute</a></code>
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td>(none)</td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>No</td>
    </tr>
  </tbody>
</table>

For a description of the values, please refer to the [HTML `autofocus`](../web-html/Web-HTML-Reference-Global_attributes-autofocus--f795b457e4.md) attribute.

## Accessibility concerns

Automatically focusing an SVG can confuse visually-impaired people using screen-reading technology and people with cognitive impairments. When autofocus is assigned, screen-readers "teleport" their user to the focusable element without warning them beforehand.

Use careful consideration for accessibility when applying the `autofocus` attribute. Automatically focusing on an element can cause the page to scroll on load. The focus can also cause dynamic keyboards to display on some touch devices. While a screen reader will announce the [accessible name](https://developer.mozilla.org/en-US/docs/Glossary/accessible%20name) of the element receiving focus, the screen reader will not announce anything before the element that may provide more context, and the sighted user on a small device will equally miss the context created by the preceding content.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/autofocus)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/autofocus)

## See also

- SVG [tabindex](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/tabindex) attribute
- HTML [`autofocus`](../web-html/Web-HTML-Reference-Global_attributes-autofocus--f795b457e4.md) attribute
- [SVGElement.autofocus](https://developer.mozilla.org/en-US/docs/Web/API/SVGElement/autofocus)
