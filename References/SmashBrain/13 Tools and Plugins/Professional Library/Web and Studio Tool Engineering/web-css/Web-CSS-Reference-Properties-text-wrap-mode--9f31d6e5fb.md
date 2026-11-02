---
title: MDN — `text-wrap-mode` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-wrap-mode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 578dde492feb33bcf15921c9698d8b60129a547ec06fd72141529e881ecd2a9e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 437
---

# MDN — `text-wrap-mode` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) · [CSS text](Web-CSS-Guides-Text--f85f254c2a.md) · [`hyphens` CSS property](Web-CSS-Reference-Properties-hyphens--589522cf6e.md) · [`overflow-inline` CSS property](Web-CSS-Reference-Properties-overflow-inline--e119afdb57.md) · [`text-wrap` CSS property](Web-CSS-Reference-Properties-text-wrap--90eeea27c1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-wrap-mode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/text-wrap-mode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/text-wrap-mode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.text-wrap-mode`

## Reference text

The **`text-wrap-mode`** [CSS](Web-CSS--2f6ea8623d.md) property controls whether the text inside an element is wrapped.

[MDN InteractiveExample — CSS Demo: text-wrap-mode](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-wrap-mode)

```css interactive-example-choice
text-wrap-mode: wrap;
```

```css interactive-example-choice
text-wrap-mode: nowrap;
```

```html interactive-example
<section class="default-example" id="default-example">
  <div class="whole-content-wrapper">
    <p>Edit the text in the box:</p>
    <div class="transition-all" id="example-element">
      <p contenteditable>
        You can edit this lorem ipsum dolor sit amet consectetur adipisicing
        elit. Voluptatem aut cum eum id quos est text.
      </p>
    </div>
  </div>
</section>
```

```css interactive-example
.whole-content-wrapper {
  display: flex;
  flex-direction: column;
  align-items: center;
  width: 100%;
}

#example-element {
  border: 1px solid #c5c5c5;
  width: 250px;
}
```

## Syntax

```css
/* Keyword values */
text-wrap-mode: wrap;
text-wrap-mode: nowrap;

/* Global values */
text-wrap-mode: inherit;
text-wrap-mode: initial;
text-wrap-mode: revert;
text-wrap-mode: revert-layer;
text-wrap-mode: unset;
```

## Values

The `text-wrap-mode` property is specified as one of the following keyword values:

- `wrap`
  - : Text is wrapped across lines at appropriate characters (for example spaces, in languages like English that use space separators) to minimize overflow. This is the default value.
- `nowrap`
  - : Text does not wrap across lines. It will overflow its containing element rather than breaking onto a new line.

## Description

The `text-wrap-mode` property can be used to control text wrapping inside an element. The different values provide alternate ways of wrapping the content of a block element, specifying whether lines may wrap at unforced soft wrap opportunities (`wrap`), or not (`nowrap`).

When set to `nowrap`, text will overflow rather than break onto multiple lines. As the [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow) property defaults to `visible`, when content is larger than the container's inline-size, it will overflow in the inline direction. To enable scrolling in the inline direction, instead of overflow, set the [overflow-inline](Web-CSS-Reference-Properties-overflow-inline--e119afdb57.md) property to `auto` or `scroll`. To ensure the container at least as wide as the longest word, set the [min-inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/min-inline-size) to [min-content](https://developer.mozilla.org/en-US/docs/Web/CSS/min-content).

When set to `wrap`, content flows onto new lines as necessary, wrapping at word break opportunities, such as [wbr](../web-html/Web-HTML-Reference-Elements-wbr--1562e44e71.md) and hyphens, and other language-specific soft-wrap opportunities. The property does not prevent non-breakable pieces of content from overflowing in the inline direction if larger than the container's inline-size.

The `text-wrap-mode` is part of two shorthand properties. The `text-wrap-mode`, along with the [white-space-collapse](Web-CSS-Reference-Properties-white-space-collapse--f06f3cf402.md) property, can be declared using the [white-space](Web-CSS-Reference-Properties-white-space--5c79ebd1a5.md) shorthand. It can also be set and reset, along with the [text-wrap-style](Web-CSS-Reference-Properties-text-wrap-style--30d8bd753e.md) property, using the [text-wrap](Web-CSS-Reference-Properties-text-wrap--90eeea27c1.md) shorthand.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-wrap-mode)

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-wrap-mode)

## Examples

### Basic usage

In this example, we compare the effect of the `text-wrap-mode` property's two values.

#### HTML

We include two [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements that are the same except for their class names.

```html
<div class="wrap">CSS IS AWESOME</div>
<div class="nowrap">CSS IS AWESOME</div>
```

#### CSS

We apply the same styles to both containers, limiting their width.

```css
div {
  font-family: "Arial", sans-serif;
  font-weight: bold;
  font-size: 4rem;
  box-sizing: border-box;
  border: 0.25rem solid black;
  padding: 0 4px;
  width: 14rem;
  margin: 1rem;
}
```

We give the examples different `text-wrap-mode` values:

```css
.wrap {
  text-wrap-mode: wrap;
}
.nowrap {
  text-wrap-mode: nowrap;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-wrap-mode)

In the `wrap` example, the content flows over to the next line so that it fits in the box. "Awesome" is wider than the containing box, and contains no soft break opportunities, so it overflows.

In the `nowrap` example, the content does **not** flow to the next line as the content has been specifically set to not wrap, so it is all on one line, overflowing the container.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-wrap-mode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/text-wrap-mode)

## See also

- [text-wrap](Web-CSS-Reference-Properties-text-wrap--90eeea27c1.md)
- [text-wrap-style](Web-CSS-Reference-Properties-text-wrap-style--30d8bd753e.md)
- [hyphens](Web-CSS-Reference-Properties-hyphens--589522cf6e.md)
- [white-space](Web-CSS-Reference-Properties-white-space--5c79ebd1a5.md)
- [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow)
- [CSS text](Web-CSS-Guides-Text--f85f254c2a.md) module
- [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) module
