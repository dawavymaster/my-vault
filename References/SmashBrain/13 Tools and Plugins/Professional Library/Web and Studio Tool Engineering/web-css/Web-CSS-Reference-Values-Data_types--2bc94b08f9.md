---
title: MDN — CSS data types
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/Data_types
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e33e2c2748af0408d9bdf3638e6b7edeb1fe37d5ead25fb146a86ab38856a023
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1149
---

# MDN — CSS data types

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS values and units](../learn_web_development/Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md) · [CSS borders and box decorations](Web-CSS-Guides-Borders_and_box_decorations--5d55fa2ffa.md) · [Using CSS custom properties (variables)](Web-CSS-Guides-Cascading_variables-Using_custom_properties--46efc5bf2c.md) · [CSS colors](Web-CSS-Guides-Colors--d0bd84cf09.md) · [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) · [CSS images](Web-CSS-Guides-Images--ab59b643d3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/Data_types) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/data_types/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/data_types/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`
- spec-urls: `https://drafts.csswg.org/css-values/`

## Reference text

**CSS data types** define typical values (including keywords and units) accepted by CSS properties and functions. They are a special kind of [component value type](https://drafts.csswg.org/css-values/#component-types).

The most commonly-used types are defined in the [CSS Values and Units](Web-CSS-Guides-Values_and_units--907911575e.md) module. This module also defines [functional notations](Web-CSS-Reference-Values-Functions--3a99218b28.md), which allow for more complex types or processing. Other types are defined in the specifications to which they apply.

Below you will find a reference to the types that you are most likely to come across, however it is not a comprehensive reference for all types defined in every CSS specification.

## Syntax

In formal CSS syntax, data types are denoted by a keyword placed between the angle brackets `<` and `>`. They don't correspond to any tangible CSS code entity.

## Textual data types

These types include keywords and identifiers as well as strings, and URLs.

- Pre-defined keywords
  - : Keywords with a pre-defined meaning, for example, the value of `collapse` for the [border-collapse](https://developer.mozilla.org/en-US/docs/Web/CSS/border-collapse) property.
- CSS-wide keywords
  - : All properties, including custom properties, accept the CSS-wide keywords:
    - [initial](Web-CSS-Reference-Values-initial--d348bd4396.md)
      - : The value specified as the property's initial value.
    - [inherit](Web-CSS-Reference-Values-inherit--3446314b8e.md)
      - : The computed value of the property on the element's parent.
    - [revert](Web-CSS-Reference-Values-revert--2246e4698c.md)
      - : Rolls back the cascade to the value of the earlier origin.
    - [revert-layer](Web-CSS-Reference-Values-revert-layer--11c6f5ff4b.md)
      - : Rolls back the cascade to the value of the earlier [cascade layer](Web-CSS-Reference-At-rules--layer--f3dc42e736.md).
    - [revert-rule](Web-CSS-Reference-Values-revert-rule--71a08961e3.md)
      - : Rolls back the cascade to the value of an earlier matching style rule.
    - [unset](Web-CSS-Reference-Values-unset--e193069961.md)
      - : Acts as `inherit` or `initial` depending on whether the property is inherited or not.
- [&lt;custom-ident&gt;](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md)
  - : A user-defined identifier, for example the name assigned using the [grid-area](Web-CSS-Reference-Properties-grid-area--189e2de461.md) property.
- [&lt;dashed-ident&gt;](Web-CSS-Reference-Values-dashed-ident--2392119925.md)
  - : A `<custom-ident>` with the additional restriction that it must start with two dashes, for example, with [CSS Custom Properties](Web-CSS-Guides-Cascading_variables-Using_custom_properties--46efc5bf2c.md).
- [&lt;string&gt;](Web-CSS-Reference-Values-string--e0166458c2.md)
  - : A quoted string, such as used for a value of the [content](Web-CSS-Reference-Properties-content--d4510d39ad.md) property.
- [&lt;url&gt;](Web-CSS-Reference-Values-url_value--400b4d5840.md)
  - : A pointer to a resource, for example as the value of [background-image](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md).

## Numeric data types

These data types are used to indicate quantities, indexes, and positions. The majority of these are defined in the CSS values and units module, however additional types are described in other modules where they are specific to that specification alone — for example the `fr` unit in the [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) module.

- [&lt;integer&gt;](Web-CSS-Reference-Values-integer--909c18c811.md)
  - : One or more decimal units 0 through 9, optionally preceded by `-` or `+`.
- [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md)
  - : Real numbers which may also have a fractional component, for example `1` or `1.34`.
- [&lt;dimension&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/dimension)
  - : A number with a unit attached to it, for example `90deg`, `50ms`, or `15em`. This type includes distances ([&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md)), durations ([&lt;time&gt;](Web-CSS-Reference-Values-time--1949f1bf15.md)), frequencies ([&lt;frequency&gt;](Web-CSS-Reference-Values-frequency--5e9dc6fd4e.md)), resolutions ([resolution](Web-CSS-Reference-Values-resolution--7a1bd99706.md)), and other quantities.
- [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : A number with a percentage sign attached to it, for example `10%`.
- [&lt;ratio&gt;](Web-CSS-Reference-Values-ratio--554db1b43f.md)
  - : A ratio, written with the syntax `<number> / <number>`.
- [&lt;flex&gt;](Web-CSS-Reference-Properties-flex--8a44a2eb92.md)
  - : A flexible length introduced for [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md), written as a `<number>` with the `fr` unit attached and used for grid track sizing.

## Quantities

These [&lt;dimension&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/dimension) types are used to specify distance and other quantities.

- [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - : Lengths are a `<dimension>` and refer to distances.
- [angle](Web-CSS-Reference-Values-angle--351b81e429.md)
  - : Angles are used in properties such as [linear-gradient()](Web-CSS-Reference-Values-gradient-linear-gradient--2618c5cd59.md) and are a `<dimension>` with one of `deg`, `grad`, `rad`, or `turn` units attached.
- [&lt;time&gt;](Web-CSS-Reference-Values-time--1949f1bf15.md)
  - : Duration units are a `<dimension>` with an `s` or `ms` unit.
- [&lt;frequency&gt;](Web-CSS-Reference-Values-frequency--5e9dc6fd4e.md)
  - : Frequencies are a `<dimension>` with a `Hz` or `kHz` unit attached.
- [resolution](Web-CSS-Reference-Values-resolution--7a1bd99706.md)
  - : Is a `<dimension>` with a unit identifier of `dpi`, `dpcm`, `dppx`, or `x`.

## Combinations of types

Some CSS properties can take a [&lt;dimension&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/dimension) or a [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) value. In this case the percentage value will be resolved to a quantity that matches the allowable dimension. Properties which can accept a percentage in addition to a dimension will use one of the types listed below.

- [&lt;length-percentage&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage)
  - : A type that can accept a length or a percentage as a value.
- [&lt;frequency-percentage&gt;](Web-CSS-Reference-Values-frequency-percentage--bd7747b905.md)
  - : A type that can accept a frequency or a percentage as a value.
- [&lt;angle-percentage&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/angle-percentage)
  - : A type that can accept an angle or a percentage as a value.
- [&lt;time-percentage&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/time-percentage)
  - : A type that can accept a time or a percentage as a value.

## Color

The [CSS color](Web-CSS-Guides-Colors--d0bd84cf09.md) module defines the [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) data type, and other types which relate to color in CSS.

- [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
  - : Specified as a keyword or a numerical color value.
- [&lt;alpha-value&gt;](Web-CSS-Reference-Values-alpha-value--18d41c1f1b.md)
  - : Specifies the transparency of a color. May be a `<number>`, in which case 0 is fully transparent and 1 is fully opaque, or a `<percentage>`, in which case 0% is fully transparent and 100% fully opaque.
- [hue](Web-CSS-Reference-Values-hue--ef87b32ae2.md)
  - : Specifies the `<angle>`, with a unit identifier of `deg`, `grad`, `rad`, or `turn`, or unitless `<number>` interpreted as `deg`, of the [color wheel](https://developer.mozilla.org/en-US/docs/Glossary/color%20wheel) specific to the `<absolute-color-functions>` of which it is a component.

## Images

The [CSS images](Web-CSS-Guides-Images--ab59b643d3.md) module defines the data types which deal with images, including gradients.

- [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image)
  - : A URL reference to an image or a color gradient.
- `<color-stop-list>`
  - : A list of two or more color stops with optional transition information using a color hint.
- `<linear-color-stop>`
  - : A `<color>` and a `<length-percentage>` to indicate the color stop for this part of the gradient.
- `<linear-color-hint>`
  - : A `<length-percentage>` to indicate how the color interpolates.
- `<ending-shape>`
  - : Used for radial gradients; can have a keyword value of `circle` or `ellipse`.
- `<size>`
  - : Determines the size of the radial gradient's ending shape. This accepts a value of a keyword or a `<length>` but not a percentage.

## 2D positioning

The [&lt;position&gt;](Web-CSS-Reference-Properties-position--eb23718820.md) data type is interpreted as defined for the [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md) property.

- [&lt;position&gt;](Web-CSS-Reference-Properties-position--eb23718820.md)
  - : Defines the position of an object area. Accepts a keyword value such as `top` or `left`, or a `<length-percentage>`.

## Calculation data types

These data types are used in [CSS math function](Web-CSS-Reference-Values-Functions--3a99218b28.md) calculations.

- [&lt;calc-sum&gt;](Web-CSS-Reference-Values-calc-sum--25902bb9a4.md)
  - : A calculation which is a sequence of calculation values interspersed with addition (`+`) and subtraction (`-`) operators. This data type requires both values to have units.
- [&lt;calc-product&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/calc-product)
  - : A calculation which is a sequence of calculation values interspersed with multiplication (`*`) and division (`/`) operators. When multiplying, one value must be unitless. When dividing, the second value must be unitless.
- [&lt;calc-value&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/calc-value)
  - : Defines accepted values for calculations, values such as [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md), [&lt;dimension&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/dimension), [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md), [&lt;calc-keyword&gt;](Web-CSS-Reference-Values-calc-keyword--f27026ea1f.md) or nested [&lt;calc-sum&gt;](Web-CSS-Reference-Values-calc-sum--25902bb9a4.md) calculations.
- [&lt;calc-keyword&gt;](Web-CSS-Reference-Values-calc-keyword--f27026ea1f.md)
  - : Defines a number of CSS keywords representing numeric constants such as `e` and `π`, that can be used in CSS math functions.

## Shape data types

The [CSS shapes](Web-CSS-Guides-Shapes--b96986f24d.md) and [CSS borders and box decorations](Web-CSS-Guides-Borders_and_box_decorations--5d55fa2ffa.md) modules define shape data types:

- [&lt;basic-shape&gt;](Web-CSS-Reference-Values-basic-shape--66ab761de4.md)
  - : Describes shape functions used in the [clip-path](Web-CSS-Reference-Properties-clip-path--9a10446fa0.md), [shape-outside](Web-CSS-Reference-Properties-shape-outside--261add7bfb.md), and [offset-path](Web-CSS-Reference-Properties-offset-path--b984c67869.md) properties.
- [&lt;corner-shape-value&gt;](Web-CSS-Reference-Values-corner-shape-value--6a8aa4ece5.md)
  - : Describes the shape of a container corner. It is used by the [corner-shape](Web-CSS-Reference-Properties-corner-shape--80cc968935.md) shorthand property and its [constituent properties](Web-CSS-Reference-Properties-corner-shape--80cc968935.md) to specify the shape applied to affected container corners.

## Alphabetical index of data types

- [absolute-size](Web-CSS-Reference-Values-absolute-size--c81f89cf57.md)
- [alpha-value](Web-CSS-Reference-Values-alpha-value--18d41c1f1b.md)
- [angle](Web-CSS-Reference-Values-angle--351b81e429.md)
- [angle-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/angle-percentage)
- [axis](Web-CSS-Reference-Values-axis--13e9fdd1da.md)
- [baseline-position](Web-CSS-Reference-Values-baseline-position--4e5055ca2f.md)
- [basic-shape](Web-CSS-Reference-Values-basic-shape--66ab761de4.md)
- [blend-mode](Web-CSS-Reference-Values-blend-mode--9efaac4242.md)
- [box-edge](Web-CSS-Reference-Values-box-edge--682fba4562.md)
- [calc-keyword](Web-CSS-Reference-Values-calc-keyword--f27026ea1f.md)
- [calc-sum](Web-CSS-Reference-Values-calc-sum--25902bb9a4.md)
- [&lt;color&gt;](Web-CSS-Reference-Values-color_value--d48afe8bad.md)
- [color-interpolation-method](Web-CSS-Reference-Values-color-interpolation-method--09d4da12bb.md)
- [content-distribution](Web-CSS-Reference-Values-content-distribution--4b45d53a60.md)
- [content-position](Web-CSS-Reference-Values-content-position--856d07f934.md)
- [corner-shape-value](Web-CSS-Reference-Values-corner-shape-value--6a8aa4ece5.md) *[experimental]*
- [custom-ident](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md)
- [dashed-function](Web-CSS-Reference-Values-dashed-function--8ca26bc1f5.md) *[experimental]*
- [dashed-ident](Web-CSS-Reference-Values-dashed-ident--2392119925.md)
- [dimension](https://developer.mozilla.org/en-US/docs/Web/CSS/dimension)
- [display-box](Web-CSS-Reference-Values-display-box--2e587b0fe3.md)
- [display-inside](Web-CSS-Reference-Values-display-inside--6487ff3002.md)
- [display-internal](Web-CSS-Reference-Values-display-internal--571fcfcd70.md)
- [display-legacy](Web-CSS-Reference-Values-display-legacy--bd8d1ae772.md)
- [display-listitem](https://developer.mozilla.org/en-US/docs/Web/CSS/display-listitem)
- [display-outside](Web-CSS-Reference-Values-display-outside--f15554de45.md)
- [easing-function](Web-CSS-Reference-Values-easing-function--5be8c3d93f.md)
- [filter-function](Web-CSS-Reference-Values-filter-function--616cecbe21.md)
- [&lt;flex&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/flex_value)
- [frequency](Web-CSS-Reference-Values-frequency--5e9dc6fd4e.md)
- [frequency-percentage](Web-CSS-Reference-Values-frequency-percentage--bd7747b905.md)
- [generic-family](Web-CSS-Reference-Values-generic-family--c7d07243e6.md)
- [gradient](Web-CSS-Reference-Values-gradient--e8134947df.md)
- [hex-color](Web-CSS-Reference-Values-hex-color--920ca3fa55.md)
- [hue](Web-CSS-Reference-Values-hue--ef87b32ae2.md)
- [hue-interpolation-method](Web-CSS-Reference-Values-hue-interpolation-method--d83b1781e1.md)
- [ident](Web-CSS-Reference-Values-ident--c6a2a30b4d.md)
- [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image)
- [integer](Web-CSS-Reference-Values-integer--909c18c811.md)
- [length](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage)
- [line-style](Web-CSS-Reference-Values-line-style--96012eb5b5.md)
- [line-width](Web-CSS-Reference-Values-line-width--a2541619d9.md)
- [named-color](Web-CSS-Reference-Values-named-color--b3c5a26326.md)
- [number](Web-CSS-Reference-Values-number--b3ba697ee0.md)
- [&lt;overflow&gt;](Web-CSS-Reference-Values-overflow_value--a8f3913c01.md)
- [overflow-position](Web-CSS-Reference-Values-overflow-position--a90b252077.md)
- [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
- [&lt;position&gt;](Web-CSS-Reference-Values-position_value--924226a8db.md)
- [&lt;position-area&gt;](Web-CSS-Reference-Values-position-area_value--82c26edf35.md)
- [ratio](Web-CSS-Reference-Values-ratio--554db1b43f.md)
- [relative-size](Web-CSS-Reference-Values-relative-size--c3773eabaa.md)
- [resolution](Web-CSS-Reference-Values-resolution--7a1bd99706.md)
- [self-position](Web-CSS-Reference-Values-self-position--ead081a742.md)
- [shape](https://developer.mozilla.org/en-US/docs/Web/CSS/shape) *[deprecated]*
- [string](Web-CSS-Reference-Values-string--e0166458c2.md)
- [system-color](Web-CSS-Reference-Values-system-color--bfd4e54605.md)
- [text-edge](Web-CSS-Reference-Values-text-edge--c1951f7790.md)
- [time](Web-CSS-Reference-Values-time--1949f1bf15.md)
- [timeline-range-name](Web-CSS-Reference-Values-timeline-range-name--65e16fa8c0.md)
- [time-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/time-percentage)
- [transform-function](Web-CSS-Reference-Values-transform-function--b633cc70ef.md)
- [&lt;url&gt;](Web-CSS-Reference-Values-url_value--400b4d5840.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/Data_types)

## See also

- [CSS values and units](Web-CSS-Guides-Values_and_units--907911575e.md) module
- [Learn: Values and units](../learn_web_development/Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md)
- [CSS functional notation](Web-CSS-Reference-Values-Functions--3a99218b28.md)
