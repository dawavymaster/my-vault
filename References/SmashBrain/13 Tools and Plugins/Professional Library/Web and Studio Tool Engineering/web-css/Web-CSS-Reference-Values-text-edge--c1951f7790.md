---
title: MDN — `<text-edge>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/text-edge
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 48cf4b414eed1b99206a17321d8311f158a41deec9713ef6a2bcd60736c4763f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 416
---

# MDN — `<text-edge>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [Leading](../glossary/Glossary-Leading--fbc83fecc3.md) · [`line-height` CSS property](Web-CSS-Reference-Properties-line-height--51671039c0.md) · [`text-box` CSS property](Web-CSS-Reference-Properties-text-box--d5b41919c1.md) · [`text-box-edge` CSS property](Web-CSS-Reference-Properties-text-box-edge--4bb3d722bf.md) · [`text-box-trim` CSS property](Web-CSS-Reference-Properties-text-box-trim--56d29a65b7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/text-edge) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/text-edge/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/text-edge/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- browser-compat: `css.types.text-edge`

## Reference text

The **`<text-edge>`** [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) defines keywords that specify font metrics representing specific regions on a font's block-start edge and block-end edge. Each keyword specifies a position of a font's over and/or under edge.

The `<text-edge>` values are used in the [text-box-edge](Web-CSS-Reference-Properties-text-box-edge--4bb3d722bf.md) property to specify an amount of space to trim from the block-start and block-end edge of a text element's block container.

## Syntax

The `<text-edge>` data type is composed of one or two keywords representing specific regions on a font's block-start (over) edge and/or block-end (under) edge:

- When one value is specified, the position of the font's over edge and under edge are specified using that same keyword.
- When two values are specified, the first value specifies the position of the font's over edge, and the second value specifies the position of the font's under edge.

### Values

#### Single keyword values

- `text`
  - : The font's over and under edges are its text-over baseline/text-under baseline: this includes the font's ascenders and descenders but excludes the [half-leading](../glossary/Glossary-Leading--fbc83fecc3.md) set on the text.

    > [!NOTE]
    > The amount of half-leading included on a text element can be controlled using the [line-height](Web-CSS-Reference-Properties-line-height--51671039c0.md) property.

> [!NOTE]
> The `ideographic` and `ideographic-ink` keywords are intended to specify over and under edge positions specific to [CJK language characters](https://en.wikipedia.org/wiki/CJK_characters). Currently their exact behavior is being debated and they are not supported by any browser.

#### Two keyword values

- `alphabetic`
  - : The font's under edge is its alphabetic baseline, which is the bottom of its short lower-case letters (for example, "m", "n", and "o") or capital letters.
- `cap`
  - : The font's over edge is its cap-height baseline, which is the top of its capital letters.
- `ex`
  - : The font's over edge is its x-height baseline, which is the top of its short lower-case letters.
- `text`
  - : The font's over edge is its text-over baseline (includes the font's ascenders but excludes the over edge half-leading), or its under edge is its text-under baseline (includes the font's descenders but excludes the under edge half-leading), depending on which edge the value is set for.

## Formal syntax

[MDN CSSSyntaxRaw](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/text-edge)

## Examples

See [`text-box-edge` examples](Web-CSS-Reference-Properties-text-box-edge--4bb3d722bf.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/text-edge)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/text-edge)

## See also

- [text-box](Web-CSS-Reference-Properties-text-box--d5b41919c1.md), [text-box-edge](Web-CSS-Reference-Properties-text-box-edge--4bb3d722bf.md), [text-box-trim](Web-CSS-Reference-Properties-text-box-trim--56d29a65b7.md)
- [CSS inline layout](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Inline_layout) module
