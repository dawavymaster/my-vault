---
title: MDN — `<position>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/position_value
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 516bc605c64c05ccf1ae53a631fa4527e7d69f8c939c718ace3cfd37f2d3d785
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 353
---

# MDN — `<position>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS values and units](../learn_web_development/Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS values and units](Web-CSS-Guides-Values_and_units--907911575e.md) · [`background-position` CSS property](Web-CSS-Reference-Properties-background-position--996f99cb33.md) · [`mask-position` CSS property](Web-CSS-Reference-Properties-mask-position--95ae8a9aee.md) · [`object-position` CSS property](Web-CSS-Reference-Properties-object-position--befd35a627.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/position_value) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/position_value/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/position_value/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- browser-compat: `css.types.position`

## Reference text

The **`<position>`** [CSS](Web-CSS--2f6ea8623d.md) [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) denotes a two-dimensional coordinate used to set a location relative to an element box. It is used in the [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md), [object-position](Web-CSS-Reference-Properties-object-position--befd35a627.md), [mask-position](Web-CSS-Reference-Properties-mask-position--95ae8a9aee.md) [offset-position](Web-CSS-Reference-Properties-offset-position--10d76e87bc.md), [offset-anchor](Web-CSS-Reference-Properties-offset-anchor--0c8f89a2d7.md) and [transform-origin](Web-CSS-Reference-Properties-transform-origin--61efa842a8.md) properties.

> [!NOTE]
> The final position described by the `<position>` value does not need to be inside the element's box.

## Syntax

[Source image: Grid showing placement of various values. 0 0 is the top left corner. The four values, right, right center, center left 100%, and top 50% left 100%, are all equivalent, being on the right edge in the middle vertically. The two values, top 75px left 100px and left 100px top 75px, are the same. Bottom left 25% is the same as top 100% left 25%.](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/position_value/position_type.png)

The `<position>` data type is specified with one or two keywords, with optional offsets.

The keyword values are `center`, `top`, `right`, `bottom`, and `left`. Each keyword represents either an edge of the element's box or the center line between two edges. Depending on the context, `center` represents either the center between the left and right edges, or the center between the top and bottom edges.

If specified, an offset can be either a relative [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) value or an absolute [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) value. Positive values are offset towards the right or the bottom, whichever is appropriate. Negative values are offset in the opposite directions.

If only a single offset value is specified, it defines the x-coordinate, with the value for the other axis defaulting to `center`.

```css
/* 1-value syntax */
keyword                  /* Either the horizontal or vertical position; the other axis defaults to center */
value                    /* The position on the x-axis; the y-axis defaults to 50% */

/* 2-value syntax */
keyword keyword          /* A keyword for each direction (the order is irrelevant) */
keyword value            /* A keyword for horizontal position, value for vertical position */
value keyword            /* A value for horizontal position, keyword for vertical position */
value value              /* A value for each direction (horizontal then vertical) */

/* 4-value syntax */
keyword value keyword value /* Each value is an offset from the keyword that precedes it */
```

> [!NOTE]
> The [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md) property also accepts a three-value syntax. This is not allowed in other properties that use `<position>`.

## Interpolation

When animated, a point's abscissa and ordinate values are interpolated independently. However, because the speed of the interpolation is determined by a single [easing function](Web-CSS-Reference-Values-easing-function--5be8c3d93f.md) for both coordinates, the point will move in a straight line.

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/position_value)

## Examples

### Valid positions

```plain example-good
center
left
center top

right 8.5%
bottom 12vmin right -6px

10% 20%
8rem 14px
```

### Invalid positions

```plain example-bad
left right
bottom top
10px 15px 20px 15px
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/position_value)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/position_value)

## See also

- [CSS values and units](Web-CSS-Guides-Values_and_units--907911575e.md) module
- [Learn: CSS Values and units](../learn_web_development/Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md)
- [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md)
- [radial-gradient()](Web-CSS-Reference-Values-gradient-radial-gradient--a004b97013.md)
- [conic-gradient()](Web-CSS-Reference-Values-gradient-conic-gradient--45c4b20f8d.md)
