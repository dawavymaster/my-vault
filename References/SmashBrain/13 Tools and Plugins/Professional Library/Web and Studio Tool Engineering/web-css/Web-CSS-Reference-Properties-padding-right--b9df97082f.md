---
title: MDN — `padding-right` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-right
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7083cc99541712a8ddc5d9afadfb4d5e69c503cc71d3b32b03d531b057e05ecf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 189
---

# MDN — `padding-right` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) · [Introduction to the CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) · [Layout and the containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md) · [`padding` CSS property](Web-CSS-Reference-Properties-padding--304cfc6ba6.md) · [`padding-block` CSS property](Web-CSS-Reference-Properties-padding-block--74f249264c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-right) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/padding-right/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/padding-right/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.padding-right`

## Reference text

The **`padding-right`** [CSS](Web-CSS--2f6ea8623d.md) property sets the width of the [padding area](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) on the right of an element.

[MDN InteractiveExample — CSS Demo: padding-right](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-right)

```css interactive-example-choice
padding-right: 1.5em;
```

```css interactive-example-choice
padding-right: 10%;
```

```css interactive-example-choice
padding-right: 20px;
```

```css interactive-example-choice
padding-right: 1ch;
```

```css interactive-example-choice
padding-right: 0;
```

```html interactive-example
<section id="default-example">
  <div class="transition-all" id="example-element">
    <div class="box">
      Far out in the uncharted backwaters of the unfashionable end of the
      western spiral arm of the Galaxy lies a small unregarded yellow sun.
    </div>
  </div>
</section>
```

```css interactive-example
#example-element {
  border: 10px solid #ffc129;
  overflow: hidden;
  text-align: left;
}

.box {
  border: dashed 1px;
}
```

An element's padding area is the space between its content and its border.

> [!NOTE]
> The [padding](Web-CSS-Reference-Properties-padding--304cfc6ba6.md) property can be used to set paddings on all four sides of an element with a single declaration.

## Syntax

```css
/* <length> values */
padding-right: 0.5em;
padding-right: 0;
padding-right: 2cm;

/* <percentage> value */
padding-right: 10%;

/* Global values */
padding-right: inherit;
padding-right: initial;
padding-right: revert;
padding-right: revert-layer;
padding-right: unset;
```

The `padding-right` property is specified as a single value chosen from the list below. Unlike margins, negative values are not allowed for padding.

### Values

- [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - : The size of the padding as a fixed value. Must be non-negative.
- [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : The size of the padding as a percentage, relative to the inline size (_width_ in a horizontal language, defined by [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md)) of the [containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md). Must be non-negative.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-right)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-right)

## Examples

### Setting right padding using pixels and percentages

```css
.content {
  padding-right: 5%;
}
.side-box {
  padding-right: 10px;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-right)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-right)

## See also

- [padding-top](Web-CSS-Reference-Properties-padding-top--ed942fb9ca.md), [padding-bottom](Web-CSS-Reference-Properties-padding-bottom--19b800ee06.md), and [padding-left](Web-CSS-Reference-Properties-padding-left--372154fb8f.md)
- [padding](Web-CSS-Reference-Properties-padding--304cfc6ba6.md) shorthand
- [padding-block-start](Web-CSS-Reference-Properties-padding-block-start--e69f15182f.md), [padding-block-end](Web-CSS-Reference-Properties-padding-block-end--2e70bc85dc.md), [padding-inline-start](Web-CSS-Reference-Properties-padding-inline-start--422fd31bc2.md), and [padding-inline-end](Web-CSS-Reference-Properties-padding-inline-end--aab9eb0d11.md)
- [padding-block](Web-CSS-Reference-Properties-padding-block--74f249264c.md) and [padding-inline](Web-CSS-Reference-Properties-padding-inline--4d65b6e447.md) shorthands
- [Introduction to the CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) guide
- [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) module
