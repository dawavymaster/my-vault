---
title: MDN — Numeric data types
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Values_and_units/Numeric_data_types
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3cc3c5d154cdb28c09cf57d6d3346d8ab0ff0ee605a14b11491c0ebe3b391ccf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1777
---

# MDN — Numeric data types

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Flow relative values](../glossary/Glossary-Flow_relative_values--0640865cb8.md) · [Viewport](../glossary/Glossary-Viewport--80a2af57d9.md) · [CSS values and units](../learn_web_development/Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md) · [CSS containment](Web-CSS-Guides-Containment--7e7f415270.md) · [CSS container queries](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md) · [CSS values and units](Web-CSS-Guides-Values_and_units--907911575e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Values_and_units/Numeric_data_types) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/values_and_units/numeric_data_types/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/values_and_units/numeric_data_types/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`
- spec-urls: `https://drafts.csswg.org/css-values/`

## Reference text

Every CSS declaration consists of a property/value pair. The value can include various data types depending on the property, such as a single number, keyword, function, or a combination of different types; some values have units, while others do not. Numeric data types include [&lt;integer&gt;](Web-CSS-Reference-Values-integer--909c18c811.md), [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md), [&lt;dimension&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/dimension), and [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) values. This guide is an overview of numeric data types. Refer to the page for each value type for more detailed information.

## Integers

An integer is one or more decimal digits, `0` through `9`, such as `1024` or `-55`. An integer may be preceded by a `+` or `-` symbol, with no space between the symbol and the integer.

## Numbers

A [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) represents a real number, which may or may not have a decimal point with a fractional component, for example `0.255`, `128` or `-1.2`. Numbers may also be preceded by a `+` or `-` symbol.

## Dimensions

A [&lt;dimension&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/dimension) is a `<number>` with a unit attached to it, for example `45deg`, `100ms`, or `10px`. The attached unit identifier is case insensitive. There is never a space or any other characters between the number and the unit identifier: i.e., `1 cm` is not valid.

CSS uses dimensions to specify:

- [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) (Distance units)
- [angle](Web-CSS-Reference-Values-angle--351b81e429.md)
- [&lt;time&gt;](Web-CSS-Reference-Values-time--1949f1bf15.md)
- [&lt;frequency&gt;](Web-CSS-Reference-Values-frequency--5e9dc6fd4e.md)
- [&lt;flex&gt;](Web-CSS-Reference-Properties-flex--8a44a2eb92.md)
- [resolution](Web-CSS-Reference-Values-resolution--7a1bd99706.md)

These are all covered in subsections below.

### Distance units

Where a distance unit, also known as a length, is allowed as a value for a property, this is described as the [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) type. There are two types of lengths in CSS: relative and absolute. Relative length units specify a length in relation to something else.

There are two types of relative lengths: font-relative lengths and viewport-percentage lengths. These both come in two types. Font-relative length units are either local font-relative or root font-relative. Viewport percentage lengths are either relative to the viewport height or width size or, as defined in the [CSS Containment module](Web-CSS-Guides-Containment--7e7f415270.md), relative to a [container](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md).

#### Local font-relative lengths

Local font-relative lengths are relative to the "local" font size or line height, specifying a length in relation to a computed size of a feature of the [element](../web-html/Web-HTML-Reference-Elements--6f3a470c29.md) itself, or relative to the element's inherited value in the case of a circular reference, such as the `em` value for a [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) property or a `lh` value for a [line-height](Web-CSS-Reference-Properties-line-height--51671039c0.md) property.
For example, `em` is relative to the font size on the element and `ex` is relative to the x-height of the element's font.

| Unit  | Relative to                                                                                                                            |
| ----- | -------------------------------------------------------------------------------------------------------------------------------------- |
| `cap` | Cap height (the nominal height of capital letters) of the element's font.                                                              |
| `ch`  | Average character advance of a narrow glyph in the element's font, as represented by the "0" (ZERO, U+0030) glyph.                     |
| `em`  | Font size of the element's font.                                                                                                       |
| `ex`  | x-height of the element's font.                                                                                                        |
| `ic`  | Average character advance of a full-width glyph in the element's font, as represented by the "水" (CJK water ideograph, U+6C34) glyph. |
| `lh`  | Line height of the element.                                                                                                            |

#### Root font-relative lengths

Root font-relative lengths specify a length in relation to the element's [root element](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:root) ancestor, such as [HTML](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md) or [SVG](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md).
For example, `rem` is relative to the font size on the root element and `rex` is the x-height of the root element's font.

| Unit   | Relative to                                                                                                                                 |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------- |
| `rcap` | Cap height (the nominal height of capital letters) of the root element's font.                                                              |
| `rch`  | Average character advance of a narrow glyph in the root element's font, as represented by the "0" (ZERO, U+0030) glyph.                     |
| `rem`  | Font size of the root element's font.                                                                                                       |
| `rex`  | x-height of the root element's font.                                                                                                        |
| `ric`  | Average character advance of a full-width glyph in the root element's font, as represented by the "水" (CJK water ideograph, U+6C34) glyph. |
| `rlh`  | Line height of the root element.                                                                                                            |

#### Viewport units

Viewport unit lengths specify a length relative to the dimensions of the [viewport](../glossary/Glossary-Viewport--80a2af57d9.md).
For example, `vw` is relative to the width of the viewport and `vh` is relative to the height of the viewport.

| Unit   | Relative to                                                                                                |
| ------ | ---------------------------------------------------------------------------------------------------------- |
| `dvh`  | 1% of the [dynamic](Web-CSS-Reference-Values-length--3aea6e399e.md) viewport's height. |
| `dvw`  | 1% of the [dynamic](Web-CSS-Reference-Values-length--3aea6e399e.md) viewport's width.  |
| `lvh`  | 1% of the [large](Web-CSS-Reference-Values-length--3aea6e399e.md) viewport's height.     |
| `lvw`  | 1% of the [large](Web-CSS-Reference-Values-length--3aea6e399e.md) viewport's width.      |
| `svh`  | 1% of the [small](Web-CSS-Reference-Values-length--3aea6e399e.md) viewport's height.     |
| `svw`  | 1% of the [small](Web-CSS-Reference-Values-length--3aea6e399e.md) viewport's width.      |
| `vb`   | 1% of viewport's size in the root element's [block axis](../glossary/Glossary-Flow_relative_values--0640865cb8.md).       |
| `vh`   | 1% of viewport's height.                                                                                   |
| `vi`   | 1% of viewport's size in the root element's [inline axis](../glossary/Glossary-Flow_relative_values--0640865cb8.md).      |
| `vmax` | 1% of viewport's larger dimension.                                                                         |
| `vmin` | 1% of viewport's smaller dimension.                                                                        |
| `vw`   | 1% of viewport's width.                                                                                    |

#### Container units

Container query length units specify a length relative to the dimensions of a [query container](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md).
For example, `cqw` is relative to the width of the query container and `cqh` is relative to the height of the query container.

| Unit    | Relative to                           |
| ------- | ------------------------------------- |
| `cqb`   | 1% of a query container's block size  |
| `cqh`   | 1% of a query container's height      |
| `cqi`   | 1% of a query container's inline size |
| `cqmax` | The larger value of `cqi` or `cqb`    |
| `cqmin` | The smaller value of `cqi` or `cqb`   |
| `cqw`   | 1% of a query container's width       |

### Absolute length units

Absolute length units are fixed to a physical length: either an inch or a centimeter. Many of these units are therefore more useful when the output is a fixed size media, such as print. For example, `mm` is a physical millimeter, 1/10th of a centimeter.

| Unit | Name                | Equivalent to       |
| ---- | ------------------- | ------------------- |
| `cm` | Centimeters         | 1cm = 96px/2.54     |
| `in` | Inches              | 1in = 2.54cm = 96px |
| `mm` | Millimeters         | 1mm = 1/10th of 1cm |
| `pc` | Picas               | 1pc = 1/6th of 1in  |
| `pt` | Points              | 1pt = 1/72th of 1in |
| `px` | Pixels              | 1px = 1/96th of 1in |
| `Q`  | Quarter-millimeters | 1Q = 1/40th of 1cm  |

When including a length value, if the length is `0`, the unit identifier is not required. Otherwise, the unit identifier is required, is case insensitive, and must come immediately after the numeric part of the value, with no space in-between.

#### Angle units

Angle values are represented by the type [angle](Web-CSS-Reference-Values-angle--351b81e429.md) and accept the following values:

| Unit   | Name     | Description                              |
| ------ | -------- | ---------------------------------------- |
| `deg`  | Degrees  | There are 360 degrees in a full circle.  |
| `grad` | Gradians | There are 400 gradians in a full circle. |
| `rad`  | Radians  | There are 2π radians in a full circle.   |
| `turn` | Turns    | There is 1 turn in a full circle.        |

#### Time units

Time values are represented by the type [&lt;time&gt;](Web-CSS-Reference-Values-time--1949f1bf15.md). When including a time value, the unit identifier — the `s` or `ms` — is required. It accepts the following values.

| Unit | Name         | Description                               |
| ---- | ------------ | ----------------------------------------- |
| `ms` | Milliseconds | There are 1,000 milliseconds in a second. |
| `s`  | Seconds      |                                           |

#### Frequency units

Frequency values are represented by the type [&lt;frequency&gt;](Web-CSS-Reference-Values-frequency--5e9dc6fd4e.md). It accepts the following values.

| Unit  | Name      | Description                                      |
| ----- | --------- | ------------------------------------------------ |
| `Hz`  | Hertz     | Represents the number of occurrences per second. |
| `kHz` | KiloHertz | A kiloHertz is 1000 Hertz.                       |

`1Hz`, which can also be written as `1hz` or `1HZ`, is one cycle per second.

#### Flex units

Flex units are represented by the type [&lt;flex&gt;](Web-CSS-Reference-Properties-flex--8a44a2eb92.md). It accepts the following value.

| Unit | Name | Description                                          |
| ---- | ---- | ---------------------------------------------------- |
| `fr` | Flex | Represents a flexible length within a grid container |

#### Resolution units

Resolution units are represented by the type [resolution](Web-CSS-Reference-Values-resolution--7a1bd99706.md). They represent the size of a single dot in a graphical representation, such as a screen, by indicating how many of these dots fit in a CSS inch, centimeter, or pixel. It accepts the following values:

| Unit        | Description          |
| ----------- | -------------------- |
| `dpcm`      | Dots per centimeter. |
| `dpi`       | Dots per inch.       |
| `dppx`, `x` | Dots per px unit.    |

### Percentages

A [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) is a type that represents a fraction of some other value.

Percentage values are always relative to another quantity, for example a length. Each property that allows percentages also defines the quantity to which the percentage refers. This quantity can be a value of another property of the same element, the value of a property of an ancestor element, a measurement of a containing block, or something else.

As an example, if you specify the [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md) of a box as a percentage, it refers to the percentage of the box's parent's computed width:

```css
.box {
  width: 50%;
}
```

## Mixing percentages and dimensions

Some properties accept a dimension that could be either one of two types, for example a `<length>` **or** a `<percentage>`. In this case the allowed value is detailed in the specification as a combination unit, e.g., [&lt;length-percentage&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage). Other possible combinations are as follows:

- [&lt;frequency-percentage&gt;](Web-CSS-Reference-Values-frequency-percentage--bd7747b905.md)
- [&lt;angle-percentage&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/angle-percentage)
- [&lt;time-percentage&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/time-percentage)

## Special data types (defined in other specs)

- [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
- [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image)
- [&lt;position&gt;](Web-CSS-Reference-Properties-position--eb23718820.md)

### Color

The [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) value specifies the color of an element feature (e.g., its background color), and is defined in the [CSS Color Module](https://drafts.csswg.org/css-color-3/).

### Image

The [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image) value specifies all the different types of image that can be used in CSS, and is defined in the [CSS Image Values and Replaced Content Module](https://drafts.csswg.org/css-images-4/).

### Position

The [&lt;position&gt;](Web-CSS-Reference-Properties-position--eb23718820.md) type defines 2D positioning of an object inside a positioning area, for example a background image inside a container. This type is interpreted as a [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md) and therefore specified in the [CSS Backgrounds and Borders specification](https://drafts.csswg.org/css-backgrounds/).

## Functional notation

- [calc()](Web-CSS-Reference-Values-calc--245cca13e0.md)
- [min()](Web-CSS-Reference-Values-min--9752f840bf.md)
- [max()](Web-CSS-Reference-Values-max--d4ae5c5429.md)
- [minmax()](Web-CSS-Reference-Values-minmax--532afaf700.md)
- [clamp()](Web-CSS-Reference-Values-clamp--d7af24e866.md)
- [attr()](Web-CSS-Reference-Values-attr--68550c2d17.md)

[Functional notation](Web-CSS-Reference-Values-Functions--3a99218b28.md) is a type of value that can represent more complex types or invoke special processing by CSS. The syntax starts with the name of the function immediately followed by a left parenthesis `(` followed by the argument(s) to the notation followed by a right parenthesis `)`. Functions can take multiple arguments, which are formatted similarly to a CSS property value.

White space is allowed, but optional inside the parentheses. (But see notes regarding whitespace within pages for `min()`, `max()`, `minmax()`, and `clamp()` functions.)

Some legacy functional notations, such as legacy syntax for `rgb()`, `rgba()`, `hsl()`, and `hsla()`, used commas, but commas are generally only used to separate items in a list. If a comma is used to separate arguments, white space is optional before and after the comma.

The spec also defines the `toggle()` function. It has not been implemented anywhere yet.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Values_and_units/Numeric_data_types)

## See also

- [Textual data types](Web-CSS-Guides-Values_and_units-Textual_data_types--cb5860f93c.md)
- [CSS data types](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md)
- [CSS values and units](Web-CSS-Guides-Values_and_units--907911575e.md) module
- [Learn: Values and units](../learn_web_development/Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md)
