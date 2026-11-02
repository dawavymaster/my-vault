---
title: MDN — CSS pseudo-elements
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Pseudo-elements
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 518d34189ee0a8bab4c076b77269337a4f417c4261a0143839b55ad963c1bd49
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 659
---

# MDN — CSS pseudo-elements

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Pseudo-classes and pseudo-elements](../learn_web_development/Learn_web_development-Core-Styling_basics-Pseudo_classes_and_elem--49c81f49de.md) · [Create fancy boxes](../learn_web_development/Learn_web_development-Howto-Solve_CSS_problems-Create_fancy_boxes--7a8de8abbd.md) · [CSSPseudoElement](../web-api/Web-API-CSSPseudoElement--52374f429f.md) · [CSSPseudoElement: parent property](../web-api/Web-API-CSSPseudoElement-parent--9bad076ae4.md) · [CSSPseudoElement: pseudo() method](../web-api/Web-API-CSSPseudoElement-pseudo--0e02997014.md) · [CSS Custom Highlight API](../web-api/Web-API-CSS_Custom_Highlight_API--65cfd81756.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Pseudo-elements) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/pseudo-elements/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/pseudo-elements/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/css-pseudo/`

## Reference text

The **CSS pseudo-element** module defines abstract elements that are not directly present in the document tree. These abstract elements, called pseudo-elements, represent portions of the render tree that can be selected and styled. Pseudo-elements are used to create abstractions about the document tree beyond those provided by the document tree.

> [!NOTE]
> This page introduces a CSS module. To find an exhaustive list of all pseudo-elements defined by CSS specifications, see the [pseudo-elements](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) reference page.

Pseudo-elements are prefixed with a double colon (`::`). You add pseudo-elements to selectors (as in `p::first-line`) to target and style these faux elements.

Pseudo-elements enable targeting entities not included in HTML and sections of content that cannot be targeted otherwise without adding extra markup. Consider the placeholder of an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element. This is an abstract element and not a distinct node in the document tree. You can select this placeholder by using the [::placeholder](Web-CSS-Reference-Selectors--placeholder--604f737db2.md) pseudo-element. As another example, the [::selection](Web-CSS-Reference-Selectors--selection--16da9fd676.md) pseudo-element matches the content currently highlighted by a user, allowing you to style what is matched as the user interacts with the content and changes the selection. Similarly, the [::first-line](Web-CSS-Reference-Selectors--first-line--ac44483be4.md) pseudo-element targets the first line of an element, updating automatically if the character count of the first line changes, without having to query the element's line length.

## Reference

### Selectors

- [::after](Web-CSS-Reference-Selectors--after--632edf527e.md)
- [::before](Web-CSS-Reference-Selectors--before--6ca277e890.md)
- [::file-selector-button](https://developer.mozilla.org/en-US/docs/Web/CSS/::file-selector-button)
- [::first-letter](Web-CSS-Reference-Selectors--first-letter--b51f54cb53.md)
- [::first-line](Web-CSS-Reference-Selectors--first-line--ac44483be4.md)
- [::grammar-error](https://developer.mozilla.org/en-US/docs/Web/CSS/::grammar-error)
- [::highlight()](https://developer.mozilla.org/en-US/docs/Web/CSS/::highlight)
- [::marker](Web-CSS-Reference-Selectors--marker--63e857b3fa.md)
- [::placeholder](Web-CSS-Reference-Selectors--placeholder--604f737db2.md)
- [::search-text](Web-CSS-Reference-Selectors--search-text--19a297121d.md)
- [::selection](Web-CSS-Reference-Selectors--selection--16da9fd676.md)
- [::spelling-error](https://developer.mozilla.org/en-US/docs/Web/CSS/::spelling-error)
- [::target-text](https://developer.mozilla.org/en-US/docs/Web/CSS/::target-text)

The specification also defines the `::details-content` pseudo-element and the `::postfix` and `::prefix` sub-pseudo elements. These are not yet supported by any browser. The [::highlight()](https://developer.mozilla.org/en-US/docs/Web/CSS/::highlight) pseudo-element is included within this module, but most details are provided in the [CSS custom highlight API](../web-api/Web-API-CSS_Custom_Highlight_API--65cfd81756.md).

### Interfaces

- [CSSPseudoElement](../web-api/Web-API-CSSPseudoElement--52374f429f.md) interface
  - [CSSPseudoElement.element](https://developer.mozilla.org/en-US/docs/Web/API/CSSPseudoElement/element) property
  - [CSSPseudoElement.parent](../web-api/Web-API-CSSPseudoElement-parent--9bad076ae4.md) property
  - [CSSPseudoElement.type](https://developer.mozilla.org/en-US/docs/Web/API/CSSPseudoElement/type) property
  - [pseudo()](../web-api/Web-API-CSSPseudoElement-pseudo--0e02997014.md) method

### Terms

- [Pseudo-element](https://developer.mozilla.org/en-US/docs/Glossary/Pseudo-element) glossary term

## Guides

- [CSS pseudo-elements](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md)
  - : Alphabetical list of pseudo-elements defined by all the CSS specifications and WebVTT.

- [Learn: Pseudo-classes and pseudo-elements](../learn_web_development/Learn_web_development-Core-Styling_basics-Pseudo_classes_and_elem--49c81f49de.md)
  - : Part of CSS building blocks section on selectors. This article defines what a pseudo-element is and how it can be combined with pseudo-classes and be used for generating content with `::before` and `::after` pseudo-elements.

- [How to create fancy boxes using pseudo-elements](../learn_web_development/Learn_web_development-Howto-Solve_CSS_problems-Create_fancy_boxes--7a8de8abbd.md)
  - : Example of styling generated content using `::before` and `::after` pseudo-elements for visual effects.

## Related concepts

- [::backdrop](Web-CSS-Reference-Selectors--backdrop--aedba70b25.md)

- Web Video Text Tracks Format (WebVTT) cues:
  - [::cue](Web-CSS-Reference-Selectors--cue--e711c48982.md)
  - [::cue()](Web-CSS-Reference-Selectors--cue--e711c48982.md)

- [CSS multi-column layout](Web-CSS-Guides-Multicol_layout--8f627d03da.md) module
  - [::column](Web-CSS-Reference-Selectors--column--a24e0e2325.md)

- [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) module
  - [::scroll-button()](Web-CSS-Reference-Selectors--scroll-button--694b611c36.md)
  - [::scroll-marker](Web-CSS-Reference-Selectors--scroll-marker--f9312c90ed.md)
  - [::scroll-marker-group](Web-CSS-Reference-Selectors--scroll-marker-group--b85ef42c0e.md)
  - [:target-current](https://developer.mozilla.org/en-US/docs/Web/CSS/:target-current)

- [CSS scoping](Web-CSS-Guides-Scoping--cc160388a4.md) module
  - [:host](Web-CSS-Reference-Selectors--host--38d10f8446.md)
  - [:host()](Web-CSS-Reference-Selectors--host--38d10f8446.md)
  - [:host-context()](https://developer.mozilla.org/en-US/docs/Web/CSS/:host-context)
  - [::slotted()](Web-CSS-Reference-Selectors--slotted--f44f75f69b.md)

- [CSS shadow parts](Web-CSS-Guides-Shadow_parts--d695c26759.md) module
  - [::part](Web-CSS-Reference-Selectors--part--625ff4ec86.md)

- [CSS view transitions](Web-CSS-Guides-View_transitions--0491668556.md) module
  - [::view-transition](https://developer.mozilla.org/en-US/docs/Web/CSS/::view-transition) *[experimental]*
  - [::view-transition-image-pair()](Web-CSS-Reference-Selectors--view-transition-image-pair--103fa4689a.md) *[experimental]*
  - [::view-transition-group()](Web-CSS-Reference-Selectors--view-transition-group--da8ca977f0.md) *[experimental]*
  - [::view-transition-new()](Web-CSS-Reference-Selectors--view-transition-new--86fa2308a8.md) *[experimental]*
  - [::view-transition-old()](Web-CSS-Reference-Selectors--view-transition-old--f10fe7007a.md) *[experimental]*

- [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md)
  - [Attribute selectors](Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md)
  - [Combinators](Web-CSS-Guides-Selectors-Selectors_and_combinators--a61fcb71e4.md)
  - [Class selectors](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Class_selectors)
  - [ID selectors](Web-CSS-Reference-Selectors-ID_selectors--ed0b2e825f.md)
  - [Type selectors](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Type_selectors)
  - [Pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md)
  - [Universal selectors](Web-CSS-Reference-Selectors-Universal_selectors--3f06e8f3b1.md)

- [`placeholder`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) attribute of the `<input>` element
- [:placeholder-shown](https://developer.mozilla.org/en-US/docs/Web/CSS/:placeholder-shown) selector

- [CSS generated content](Web-CSS-Guides-Generated_content--c763742bd2.md)
  - [content](Web-CSS-Reference-Properties-content--d4510d39ad.md) property
  - [quotes](Web-CSS-Reference-Properties-quotes--6f5f37e49e.md) property

- [Text fragments](../web-uri/Web-URI-Reference-Fragment-Text_fragments--ca49874335.md)

- [AnimationEvent.pseudoElement](https://developer.mozilla.org/en-US/docs/Web/API/AnimationEvent/pseudoElement) property
- [KeyframeEffect.pseudoElement](https://developer.mozilla.org/en-US/docs/Web/API/KeyframeEffect/pseudoElement) property
- [TransitionEvent.pseudoElement](https://developer.mozilla.org/en-US/docs/Web/API/TransitionEvent/pseudoElement) property

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Pseudo-elements)

## See also

- [List of pseudo-elements](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md)
- [Specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md)
- [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md) module
- [CSS shadow-parts](Web-CSS-Guides-Shadow_parts--d695c26759.md) module
- [CSS generated content](Web-CSS-Guides-Generated_content--c763742bd2.md) module
- [CSS positioned layout](Web-CSS-Guides-Positioned_layout--463ace1036.md) module
- [CSS custom highlight API](../web-api/Web-API-CSS_Custom_Highlight_API--65cfd81756.md)
