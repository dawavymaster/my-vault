---
title: MDN — `<ratio>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/ratio
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 95f5142e1454ac7c9c28118b1b1100f6af66e99cdd4c67d580416f81e4d5375a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 404
---

# MDN — `<ratio>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS box sizing](Web-CSS-Guides-Box_sizing--0696515fd8.md) · [Understanding and setting aspect ratios](Web-CSS-Guides-Box_sizing-Aspect_ratios--ca21c10485.md) · [CSS containment](Web-CSS-Guides-Containment--7e7f415270.md) · [CSS container queries](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md) · [Using container size and style queries](Web-CSS-Guides-Containment-Container_size_and_style_queries--6c0ebf8f25.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/ratio) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/ratio/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/ratio/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- browser-compat: `css.types.ratio`
- spec-urls: `https://drafts.csswg.org/css-values-4/#ratio-value`

## Reference text

The **`<ratio>`** [CSS](Web-CSS--2f6ea8623d.md) [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) describes the proportional relationship between two values. It mostly represents the aspect ratio, which relates width to height. For example, the `<ratio>` is used as a value for the `aspect-ratio` media feature in [@media](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) media queries, the `aspect-ratio` size feature in [@container](Web-CSS-Reference-At-rules--container--a7e66e5148.md) container queries, and as a value for the CSS [aspect-ratio](https://developer.mozilla.org/en-US/docs/Web/CSS/aspect-ratio) property.

## Syntax

The `<ratio>` data type is a [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) followed by a forward slash ('/', Unicode `U+002F SOLIDUS`) and a second [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md). Both numbers must be positive. Spaces before and after the slash are optional. The first number represents the width, while the second represents the height. In addition a single [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) as a value is allowable.

Two ratios are compared using the quotients' numeric values. For example, 16/16 is less than 16/9 because it resolves to 1 while the second resolves to 1.7. This means a tall screen's aspect ratio is smaller than a wide screen's, and portrait images have smaller aspect ratios than landscape images.

### Common aspect ratios

| Ratio                 |                                                                              | Usage                                           |
| --------------------- | ---------------------------------------------------------------------------- | ----------------------------------------------- |
| `4/3` or `1.33333`    | [Source image: A rectangle that is three units tall and four units wide](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/ratio/ratio4_3.png)    | Traditional TV format in the twentieth century. |
| `16/9` or `1.7777778` | [Source image: A rectangle that is nine units tall and sixteen units wide](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/ratio/ratio16_9.png) | Modern "widescreen" TV format.                  |
| `185/100` or `1.85`   | [Source image: A rectangle that is 1 unit tall and 1.85 units wide](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/ratio/ratio1_1.85.png)      | The most common movie format since the 1960s.   |
| `239/100` or `2.39`   | [Source image: A rectangle that is 1 unit tall and 2.39 units wide](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/ratio/ratio1_2.39.png)      | "Widescreen," anamorphic movie format.          |

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/ratio)

## Examples

### Use in a media query

```css
@media screen and (aspect-ratio >= 16/9) {
  /* … */
}
```

### Use in a @container size query

```css
@container (aspect-ratio > 1) and (width < 20em) {
  /* … */
}
```

### Use as a CSS property value

```css
.square {
  aspect-ratio: 1 / 1;
}
.circle {
  aspect-ratio: 1;
  border-radius: 50%;
}
.portrait {
  aspect-ratio: 5 / 7;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/ratio)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/ratio)

## See also

- [`aspect-ratio`](Web-CSS-Reference-At-rules--media-aspect-ratio--606cf88f3f.md) media descriptor
- [Understanding aspect ratios](Web-CSS-Guides-Box_sizing-Aspect_ratios--ca21c10485.md)
- [CSS container queries](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md) guide
- [Using container size and style queries](Web-CSS-Guides-Containment-Container_size_and_style_queries--6c0ebf8f25.md) guide
- [CSS media queries](Web-CSS-Guides-Media_queries--5f79203313.md) module
- [CSS containment](Web-CSS-Guides-Containment--7e7f415270.md) module
- [CSS box sizing](Web-CSS-Guides-Box_sizing--0696515fd8.md) module
- [CSS values and units](Web-CSS-Guides-Values_and_units--907911575e.md) module
