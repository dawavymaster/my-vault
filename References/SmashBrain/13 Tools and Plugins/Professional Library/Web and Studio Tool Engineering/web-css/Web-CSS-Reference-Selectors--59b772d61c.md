---
title: MDN — CSS selectors
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ab74dabca565eb3e84523913124d0c760bd4f91ebe241bd16233f0fcc72d2c48
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 326
---

# MDN — CSS selectors

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md) · [CSS nesting](Web-CSS-Guides-Nesting--06bde183d7.md) · [CSS pseudo-elements](Web-CSS-Guides-Pseudo-elements--65c0340b34.md) · [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md) · [CSS selector structure](Web-CSS-Guides-Selectors-Selector_structure--812e621b00.md) · [CSS selectors and combinators](Web-CSS-Guides-Selectors-Selectors_and_combinators--a61fcb71e4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `listing-page`
- spec-urls: `https://drafts.csswg.org/selectors/`

## Reference text

**CSS selectors** are patterns used in [CSS rules](Web-CSS-Guides-Syntax-Introduction--bff64a3652.md) to target and select specific elements for styling.

> [!NOTE]
> This page is an index of all selectors in CSS. The [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md) page introduces the module that defines some, but not all, of these selectors.

For example, to style paragraphs, you will use the `p` [type selector](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Type_selectors) to select all [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) elements and apply a style to them:

```css
/* Set font size on all <p> elements */
p {
  font-size: 12px;
  color: rebeccapurple;
}
```

## Syntax

```css
/* Select elements and apply styles */
selector {
  property: value;
}
```

## Index of selectors

- [& nesting selector](Web-CSS-Reference-Selectors-Nesting_selector--a4356351ae.md)
- [Attribute selectors](Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md)
- [Class selectors](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Class_selectors)
- [ID selectors](Web-CSS-Reference-Selectors-ID_selectors--ed0b2e825f.md)
- [Keyframe selectors](Web-CSS-Reference-Selectors-Keyframe_selectors--11635bdc40.md)
- [Namespace separator (`|`)](Web-CSS-Reference-Selectors-Namespace_separator--b415ade90d.md)
- [Pseudo-class selectors](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md)
- [Pseudo-element selectors](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md)
- [Selector list](Web-CSS-Reference-Selectors-Selector_list--074a40ebe6.md)
- [Type selectors](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Type_selectors)
- [Universal selectors](Web-CSS-Reference-Selectors-Universal_selectors--3f06e8f3b1.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors)

Check the [pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) and [pseudo-elements](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) pages for their respective specification tables.

## See also

- [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md) module
- [CSS selector structure](Web-CSS-Guides-Selectors-Selector_structure--812e621b00.md)
- [CSS combinators](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Combinators)
- [Selector list](Web-CSS-Reference-Selectors-Selector_list--074a40ebe6.md)
- [Selectors and combinators](Web-CSS-Guides-Selectors-Selectors_and_combinators--a61fcb71e4.md)
- [CSS pseudo-elements](Web-CSS-Guides-Pseudo-elements--65c0340b34.md) module
- [CSS nesting](Web-CSS-Guides-Nesting--06bde183d7.md) module
- [Specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md)
