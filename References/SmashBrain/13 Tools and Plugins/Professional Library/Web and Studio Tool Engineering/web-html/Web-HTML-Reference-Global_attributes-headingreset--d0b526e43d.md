---
title: MDN — `headingreset` HTML global attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/headingreset
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: db60b4f75510675a4fda3a3a8d99fdd7fec5af2687ada304065496e0f6cd2849
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 328
upstream_status:
- experimental
---

# MDN — `headingreset` HTML global attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Boolean attribute (HTML)](../glossary/Glossary-Boolean-HTML--f99b777725.md) · [ARIA: aria-level attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-level--9c26ef0473.md) · [`<h1>–<h6>` HTML section heading elements](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) · [`<dialog>` HTML dialog element](Web-HTML-Reference-Elements-dialog--decf8a60a2.md) · [Global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md) · [`headingoffset` HTML global attribute](Web-HTML-Reference-Global_attributes-headingoffset--b7ffbd2ada.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/headingreset) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/headingreset/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/headingreset/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `html.global_attributes.headingreset`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/headingreset)

The **`headingreset`** [global attribute](Web-HTML-Reference-Global_attributes--780384c16d.md) stops the [`headingoffset`](Web-HTML-Reference-Global_attributes-headingoffset--b7ffbd2ada.md) values of ancestor elements from applying to the [heading elements](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) inside the element it is set on.

## Values

This is a [boolean attribute](../glossary/Glossary-Boolean-HTML--f99b777725.md); it takes effect when it is present. A value for it is ignored, so `headingreset`, `headingreset=""`, and `headingreset="false"` all have the same effect.

## Description

When a browser computes the [heading level](Web-HTML-Reference-Global_attributes-headingoffset--b7ffbd2ada.md) of a heading element, it walks up the ancestor chain and adds up the [`headingoffset`](Web-HTML-Reference-Global_attributes-headingoffset--b7ffbd2ada.md) values it finds. The `headingreset` attribute stops that walk: offsets set on the element itself still count, but no ancestor above it contributes an offset.

Use this attribute for content that is not part of the structure of the surrounding document, such as a [dialog](Web-HTML-Reference-Elements-dialog--decf8a60a2.md), a popover, or markup inserted from another source. Their headings then take the level of their element name.

If the element carries both `headingoffset` and `headingreset`, its own offset applies and everything above it is discarded.

## Examples

### Resetting heading levels in a dialog

In this example, the `<section>` offsets its headings by `2`, so the heading directly inside it is at level 3. The `<dialog>` element has `headingreset`, so the section's offset never reaches the heading inside the dialog, which stays at level 1:

```html
<section headingoffset="2">
  <h1>Level 3</h1>

  <dialog headingreset>
    <h1>Level 1</h1>
    <p>The offset of the section does not apply here.</p>
  </dialog>
</section>
```

### Using `headingreset` and `headingoffset` on the same element

In this example, the outer offset of `3` never reaches the heading. Only the offset on the element with `headingreset` applies, so the heading is at level 2:

```html
<div headingoffset="3">
  <div headingreset headingoffset="1">
    <h1>Level 2</h1>
  </div>
</div>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/headingreset)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/headingreset)

## See also

- [`headingoffset`](Web-HTML-Reference-Global_attributes-headingoffset--b7ffbd2ada.md) global attribute
- [`<h1>`–`<h6>`](Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) elements
- [`aria-level`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-level--9c26ef0473.md) attribute
