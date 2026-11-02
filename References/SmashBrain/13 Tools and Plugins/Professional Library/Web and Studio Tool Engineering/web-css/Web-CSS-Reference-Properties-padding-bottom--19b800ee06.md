---
title: MDN — `padding-bottom` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-bottom
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a1b9780b92521cd9ae3eb09b49633ce750b5a3d2e16b442dedc80209f952a70b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 204
---

# MDN — `padding-bottom` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) · [Introduction to the CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) · [Layout and the containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md) · [`padding` CSS property](Web-CSS-Reference-Properties-padding--304cfc6ba6.md) · [`padding-block` CSS property](Web-CSS-Reference-Properties-padding-block--74f249264c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-bottom) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/padding-bottom/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/padding-bottom/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.padding-bottom`

## Reference text

The **`padding-bottom`** [CSS](Web-CSS--2f6ea8623d.md) property sets the height of the [padding area](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) on the bottom of an element.

[MDN InteractiveExample — CSS Demo: padding-bottom](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-bottom)

```css interactive-example-choice
padding-bottom: 1em;
```

```css interactive-example-choice
padding-bottom: 10%;
```

```css interactive-example-choice
padding-bottom: 20px;
```

```css interactive-example-choice
padding-bottom: 1ch;
```

```css interactive-example-choice
padding-bottom: 0;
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

[Source image: The effect of the CSS padding-bottom property on the element box](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-bottom/padding-bottom.svg)

> [!NOTE]
> The [padding](Web-CSS-Reference-Properties-padding--304cfc6ba6.md) property can be used to set paddings on all four sides of an element with a single declaration.

## Syntax

```css
/* <length> values */
padding-bottom: 0.5em;
padding-bottom: 0;
padding-bottom: 2cm;

/* <percentage> value */
padding-bottom: 10%;

/* Global values */
padding-bottom: inherit;
padding-bottom: initial;
padding-bottom: revert;
padding-bottom: revert-layer;
padding-bottom: unset;
```

The `padding-bottom` property is specified as a single value chosen from the list below. Unlike margins, negative values are not allowed for padding.

### Values

- [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - : The size of the padding as a fixed value. Must be non-negative.
- [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : The size of the padding as a percentage, relative to the inline size (_width_ in a horizontal language, defined by [writing-mode](Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md)) of the [containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md). Must be non-negative.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-bottom)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-bottom)

## Examples

### Setting padding bottom with pixels and percentages

```css
.content {
  padding-bottom: 5%;
}
.side-box {
  padding-bottom: 10px;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-bottom)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/padding-bottom)

## See also

- [padding-top](Web-CSS-Reference-Properties-padding-top--ed942fb9ca.md), [padding-right](Web-CSS-Reference-Properties-padding-right--b9df97082f.md), and [padding-left](Web-CSS-Reference-Properties-padding-left--372154fb8f.md)
- [padding](Web-CSS-Reference-Properties-padding--304cfc6ba6.md) shorthand
- [padding-block-start](Web-CSS-Reference-Properties-padding-block-start--e69f15182f.md), [padding-block-end](Web-CSS-Reference-Properties-padding-block-end--2e70bc85dc.md), [padding-inline-start](Web-CSS-Reference-Properties-padding-inline-start--422fd31bc2.md), and [padding-inline-end](Web-CSS-Reference-Properties-padding-inline-end--aab9eb0d11.md)
- [padding-block](Web-CSS-Reference-Properties-padding-block--74f249264c.md) and [padding-inline](Web-CSS-Reference-Properties-padding-inline--4d65b6e447.md) shorthands
- [Introduction to the CSS box model](Web-CSS-Guides-Box_model-Introduction--10bf19c076.md) guide
- [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) module
