---
title: MDN — CSS generated content
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Generated_content
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 55a28c4392e13982d992d3e2c8b09127232543d914b4edb0cb011c1d932f4ca1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 448
---

# MDN — CSS generated content

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Create fancy boxes](../learn_web_development/Learn_web_development-Howto-Solve_CSS_problems-Create_fancy_boxes--7a8de8abbd.md) · [Use CSS generated content](../learn_web_development/Learn_web_development-Howto-Solve_CSS_problems-Generated_content--407ac66190.md) · [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) · [CSS images](Web-CSS-Guides-Images--ab59b643d3.md) · [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md) · [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Generated_content) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/generated_content/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/generated_content/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/css-content/`

## Reference text

The **CSS generated content** module defines how an element's content can be replaced and content can be added to a document with CSS.

Generated content can be used for content replacement, in which case the content of a DOM node is replaced with a CSS `<image>`. The CSS generated content also enables generating language-specific quotes, creating custom list item numbers and bullets, and visually adding content by generating content on select pseudo-elements as anonymous replaced elements.

## Generated content in action

```html hidden live-sample___generated_content
<div></div>
```

```css hidden live-sample___generated_content
body,
div {
  background-repeat: no-repeat;
}
body {
  background-image: linear-gradient(#3a67ab, #e8f6ff 100%);
}
div {
  position: relative;
  width: 400px;
  height: 400px;
  background-image:
    linear-gradient(
      115deg,
      transparent 48%,
      brown,
      #996600,
      brown,
      transparent 52%
    ),
    linear-gradient(
      60deg,
      transparent 48%,
      brown,
      #996600,
      brown,
      transparent 52%
    ),
    radial-gradient(
      circle 10px at 50% 50%,
      #333333 30%,
      #999999 50%,
      transparent 50%
    ),
    radial-gradient(
      circle 10px at 50% 50%,
      #333333 30%,
      #999999 50%,
      transparent 50%
    ),
    radial-gradient(circle at 50% 50%, white 30%, #eeeeee 50%, transparent 50%),
    radial-gradient(circle at 50% 50%, white 30%, #eeeeee 50%, transparent 50%),
    radial-gradient(circle at 50% 50%, white 30%, #eeeeee 50%, transparent 50%);
  background-size:
    100px 100px,
    100px 100px,
    15px 15px,
    15px 15px,
    200px 200px,
    300px 300px,
    400px 400px;
  background-position:
    95% 120px,
    5% 120px,
    46% 80px,
    54% 80px,
    50% 0,
    50% 90px,
    50% 220px;
}
div::after {
  content: "";
  border: transparent solid 4px;
  border-left: orange 30px solid;
  height: 1px;
  width: 1px;
  position: absolute;
  left: 50%;
  top: 100px;
}

div::before {
  content: "Only one <div>";
  font-size: min(6vh, 2rem);
  justify-content: center;
  display: flex;
  font-family: "Comic Sans", "Papyrus", sans-serif;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Generated_content)

The HTML for this sample is a single, empty [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) inside an otherwise empty [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md). The snowman was created with [CSS images](Web-CSS-Guides-Images--ab59b643d3.md) and [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md). The carrot nose was added using generated content: an empty box with a wide orange [left border](Web-CSS-Reference-Properties-border-left--440e8723b7.md) added to the [::before](Web-CSS-Reference-Selectors--before--6ca277e890.md) pseudo-element. The text is also generated content: "only one &lt;div>" was generated with the [content](Web-CSS-Reference-Properties-content--d4510d39ad.md) property applied to the [::after](Web-CSS-Reference-Selectors--after--632edf527e.md) pseudo-element.

Click "Play" in the example above to see or edit the code in the MDN Playground.

## Reference

### Properties

- [content](Web-CSS-Reference-Properties-content--d4510d39ad.md)
- [quotes](Web-CSS-Reference-Properties-quotes--6f5f37e49e.md)

The CSS generated content module also introduces four at-risk properties: `string-set`, `bookmark-label`, `bookmark-level`, and `bookmark-state`. Currently, no browsers support these features.

### Functions

The CSS generated content module introduces six yet-to-be implemented CSS functions including `content()`, `string()`, and `leader()`, and the three [`<target>`](Web-CSS-Reference-Properties-content--d4510d39ad.md) functions `target-counter()`, `target-counters()`, and `target-text()`.

### Data types

- [`<content-list>`](Web-CSS-Reference-Properties-content--d4510d39ad.md)
- `<content-replacement>` (see [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image))
- [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image)
- [`<counter>`](Web-CSS-Reference-Properties-content--d4510d39ad.md)
- [`<quote>`](Web-CSS-Reference-Properties-content--d4510d39ad.md)
- [`<target>`](Web-CSS-Reference-Properties-content--d4510d39ad.md)

## Guides

- ["How to" guide for generated content](../learn_web_development/Learn_web_development-Howto-Solve_CSS_problems-Generated_content--407ac66190.md)
  - : Learn how to add text or image content to a document using the [content](Web-CSS-Reference-Properties-content--d4510d39ad.md) property.

- [Create fancy boxes with generated content](../learn_web_development/Learn_web_development-Howto-Solve_CSS_problems-Create_fancy_boxes--7a8de8abbd.md)
  - : Example of styling generated content for visual effects.

## Related concepts

- [CSS pseudo-elements](Web-CSS-Guides-Pseudo-elements--65c0340b34.md) module
  - [::before](Web-CSS-Reference-Selectors--before--6ca277e890.md) pseudo-element
  - [::after](Web-CSS-Reference-Selectors--after--632edf527e.md) pseudo-element
  - [::marker](Web-CSS-Reference-Selectors--marker--63e857b3fa.md) pseudo-element

- [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md) module
  - [counter()](Web-CSS-Reference-Values-counter--8e0cf4597c.md) function
  - [counters()](Web-CSS-Reference-Values-counters--62b8039616.md) function
  - [counter-increment](Web-CSS-Reference-Properties-counter-increment--ae5a86248d.md) property
  - [counter-reset](Web-CSS-Reference-Properties-counter-reset--a1ba1b5579.md) property

- [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) module
  - [::scroll-button()](Web-CSS-Reference-Selectors--scroll-button--694b611c36.md) pseudo-element
  - [::scroll-marker](Web-CSS-Reference-Selectors--scroll-marker--f9312c90ed.md) pseudo-element
  - [:target-current](https://developer.mozilla.org/en-US/docs/Web/CSS/:target-current) pseudo-class

- [CSS values and units](Web-CSS-Guides-Values_and_units--907911575e.md) module
  - [attr()](Web-CSS-Reference-Values-attr--68550c2d17.md) function
  - [string](Web-CSS-Reference-Values-string--e0166458c2.md) data type
  - [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image) data type

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Generated_content)

## See also

- [CSS pseudo-elements](Web-CSS-Guides-Pseudo-elements--65c0340b34.md) module
- [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md) module
- [Replaced elements](https://developer.mozilla.org/en-US/docs/Glossary/Replaced%20elements)
