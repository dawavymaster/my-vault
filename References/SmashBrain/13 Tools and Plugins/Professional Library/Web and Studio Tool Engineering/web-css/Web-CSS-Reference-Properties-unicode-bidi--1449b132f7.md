---
title: MDN — `unicode-bidi` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/unicode-bidi
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4f46e0a2cd57baab196880954ef305789cf6940f9391e0643e48e2b7ed34ebef
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 379
---

# MDN — `unicode-bidi` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Handling different text directions](../learn_web_development/Learn_web_development-Core-Styling_basics-Handling_different_text--9acfe4775f.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`all` CSS property](Web-CSS-Reference-Properties-all--368d1e3bb1.md) · [`direction` CSS property](Web-CSS-Reference-Properties-direction--2b4002ad01.md) · [unicode-bidi](../web-svg/Web-SVG-Reference-Attribute-unicode-bidi--bcbc10537e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/unicode-bidi) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/unicode-bidi/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/unicode-bidi/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.unicode-bidi`

## Reference text

The **`unicode-bidi`** [CSS](Web-CSS--2f6ea8623d.md) property, together with the [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md) property, determines how bidirectional text in a document is handled. For example, if a block of content contains both left-to-right and right-to-left text, the user-agent uses a complex Unicode algorithm to decide how to display the text. The `unicode-bidi` property overrides this algorithm and allows the developer to control the text embedding.

[MDN InteractiveExample — CSS Demo: unicode-bidi](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/unicode-bidi)

```css interactive-example-choice
unicode-bidi: normal;
```

```css interactive-example-choice
unicode-bidi: bidi-override;
```

```css interactive-example-choice
unicode-bidi: plaintext;
```

```css interactive-example-choice
unicode-bidi: isolate-override;
```

```html interactive-example
<section class="default-example" id="default-example">
  <p class="transition-all" id="example-element">
    בְּרֵאשִׁ֖ית בָּרָ֣א אֱלֹהִ֑ים אֵ֥ת הַשָּׁמַ֖יִם וְאֵ֥ת הָאָֽרֶץ.
  </p>
</section>
```

The `unicode-bidi` and [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md) properties are the only properties that are not affected by the [all](Web-CSS-Reference-Properties-all--368d1e3bb1.md) shorthand.

> [!WARNING]
> This property is intended for Document Type Definition (DTD) designers. Web designers and similar authors **should not** override it.

## Syntax

```css
/* Keyword values */
unicode-bidi: normal;
unicode-bidi: embed;
unicode-bidi: isolate;
unicode-bidi: bidi-override;
unicode-bidi: isolate-override;
unicode-bidi: plaintext;

/* Global values */
unicode-bidi: inherit;
unicode-bidi: initial;
unicode-bidi: revert;
unicode-bidi: revert-layer;
unicode-bidi: unset;
```

### Values

- `normal`
  - : The element does not offer an additional level of embedding with respect to the bidirectional algorithm. For inline elements, implicit reordering works across element boundaries.
- `embed`
  - : If the element is inline, this value opens an additional level of embedding with respect to the bidirectional algorithm. The direction of this embedding level is given by the [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md) property.
- `bidi-override`
  - : For inline elements this creates an override. For block container elements this creates an override for inline-level descendants not within another block container element. This means that inside the element, reordering is strictly in sequence according to the [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md) property; the implicit part of the bidirectional algorithm is ignored.
- `isolate`
  - : This keyword indicates that the element's container directionality should be calculated without considering the content of this element. The element is therefore _isolated_ from its siblings. When applying its bidirectional-resolution algorithm, its container element treats it as one or several `U+FFFC Object Replacement Character`, i.e., like an image.
- `isolate-override`
  - : This keyword applies the isolation behavior of the `isolate` keyword to the surrounding content and the override behavior of the `bidi-override` keyword to the inner content.
- `plaintext`
  - : This keyword makes the elements directionality calculated without considering its parent bidirectional state or the value of the [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md) property. The directionality is calculated using the P2 and P3 rules of the Unicode Bidirectional Algorithm.
    This value allows the display of data that is already formatted using a tool following the Unicode Bidirectional Algorithm.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/unicode-bidi)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/unicode-bidi)

## Examples

### CSS

```css
.bible-quote {
  direction: rtl;
  unicode-bidi: embed;
}
```

### HTML

```html
<div class="bible-quote">A line of text</div>
<div>Another line of text</div>
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/unicode-bidi)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/unicode-bidi)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/unicode-bidi)

## See also

- [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md)
- SVG [unicode-bidi](../web-svg/Web-SVG-Reference-Attribute-unicode-bidi--bcbc10537e.md) attribute
- [Handling different text directions](../learn_web_development/Learn_web_development-Core-Styling_basics-Handling_different_text--9acfe4775f.md)
