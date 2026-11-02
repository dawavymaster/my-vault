---
title: MDN — CSS values and units
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Values_and_units
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0596454ed1cbef5212e04f8b2284da0a694488368e4dc754d4960f8eaf1e1aa8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1610
---

# MDN — CSS values and units

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) · [NaN](../glossary/Glossary-NaN--a1af109b9e.md) · [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md) · [CSS values and units](../learn_web_development/Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md) · [CSS Object Model (CSSOM)](../web-api/Web-API-CSS_Object_Model--bfdc281145.md) · [CSS value serialization](../web-api/Web-API-CSS_Object_Model-CSS_value_serialization--e303e4a90b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Values_and_units) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/values_and_units/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/values_and_units/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `['https://drafts.csswg.org/css-values-3/', 'https://drafts.csswg.org/css-values-4/', 'https://drafts.csswg.org/css-values-5/']`

## Reference text

Every CSS declaration consists of a property/value pair. The value can take various forms depending on the property, such as a single integer, keyword, function, or a combination of different items; some values have units, while others do not. Every property also accepts the CSS-wide values. The CSS values and units module defines the data types — values and units — that CSS properties accept. This module also defines the CSS value definition syntax, or formal grammar, used to define the set of valid values for every CSS property and function.

> [!NOTE]
> This page introduces a CSS module. To find an exhaustive list of all values, types, and functions defined by CSS specifications, see the [values](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values) reference page.

## Reference

### Properties

- [interpolate-size](Web-CSS-Reference-Properties-interpolate-size--bb359bfec0.md)

### Functions

- [abs()](Web-CSS-Reference-Values-abs--3fb1fd84a2.md)
- [acos()](https://developer.mozilla.org/en-US/docs/Web/CSS/acos)
- [asin()](https://developer.mozilla.org/en-US/docs/Web/CSS/asin)
- [atan()](Web-CSS-Reference-Values-atan--319c60f122.md)
- [atan2()](Web-CSS-Reference-Values-atan2--e9ef0e02d9.md)
- [attr()](Web-CSS-Reference-Values-attr--68550c2d17.md)
- [calc()](Web-CSS-Reference-Values-calc--245cca13e0.md)
- [calc-size()](Web-CSS-Reference-Values-calc-size--87d27cd3e2.md)
- [clamp()](Web-CSS-Reference-Values-clamp--d7af24e866.md)
- [cos()](Web-CSS-Reference-Values-cos--c81a2d6e82.md)
- [exp()](Web-CSS-Reference-Values-exp--8d9ba07c95.md)
- [hypot()](Web-CSS-Reference-Values-hypot--18a6d81c57.md)
- [ident()](Web-CSS-Reference-Values-ident--c6a2a30b4d.md)
- [if()](Web-CSS-Reference-Values-if--e4f2759e8b.md)
- [inherit()](Web-CSS-Reference-Values-inherit--3446314b8e.md)
- [log()](Web-CSS-Reference-Values-log--cc677d6942.md)
- [max()](Web-CSS-Reference-Values-max--d4ae5c5429.md)
- [min()](Web-CSS-Reference-Values-min--9752f840bf.md)
- [mod()](Web-CSS-Reference-Values-mod--20c33b51e3.md)
- [pow()](Web-CSS-Reference-Values-pow--440101e5d8.md)
- [progress()](Web-CSS-Reference-Values-progress--9618337e5a.md)
- [random()](Web-CSS-Reference-Values-random--1124309d31.md)
- [rem()](Web-CSS-Reference-Values-rem--e21cb9efe7.md)
- [round()](Web-CSS-Reference-Values-round--f2a8f9a672.md)
- [sibling-count()](Web-CSS-Reference-Values-sibling-count--e300b83440.md)
- [sibling-index()](Web-CSS-Reference-Values-sibling-index--2845f66b82.md)
- [sign()](Web-CSS-Reference-Values-sign--38521c2422.md)
- [sin()](Web-CSS-Reference-Values-sin--834b32da6a.md)
- [sqrt()](Web-CSS-Reference-Values-sqrt--3c45dac766.md)
- [tan()](Web-CSS-Reference-Values-tan--632120ea6e.md)
- [url()](Web-CSS-Reference-Values-url_function--0d0626b266.md)

The CSS values and units module also introduces the `calc-mix()`, `first-valid()`, `integrity()`, `random-item()`, `src()`, `type()`, and `toggle()` functions. Currently, no browsers support these features.

### Data types

- [angle-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/angle-percentage)
- [angle](Web-CSS-Reference-Values-angle--351b81e429.md)
- [`<attr-name>`](Web-CSS-Reference-Values-attr--68550c2d17.md)
- [`<attr-type>`](Web-CSS-Reference-Values-attr--68550c2d17.md)
- [&lt;calc-keyword&gt;](Web-CSS-Reference-Values-calc-keyword--f27026ea1f.md) (`e`, `pi`, `infinity`, [NaN](../glossary/Glossary-NaN--a1af109b9e.md))
- [`<calc-size-basis>`](Web-CSS-Reference-Values-calc-size--87d27cd3e2.md)
- [calc-sum](Web-CSS-Reference-Values-calc-sum--25902bb9a4.md)
- [custom-ident](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md)
- [dashed-ident](Web-CSS-Reference-Values-dashed-ident--2392119925.md)
- [dimension](https://developer.mozilla.org/en-US/docs/Web/CSS/dimension)
- [easing-function](Web-CSS-Reference-Values-easing-function--5be8c3d93f.md)
- [ident](Web-CSS-Reference-Values-ident--c6a2a30b4d.md)
- [integer](Web-CSS-Reference-Values-integer--909c18c811.md)
- [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage)
- [length](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [number](Web-CSS-Reference-Values-number--b3ba697ee0.md)
- [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
- [&lt;position&gt;](Web-CSS-Reference-Properties-position--eb23718820.md)
- [ratio](Web-CSS-Reference-Values-ratio--554db1b43f.md)
- [resolution](Web-CSS-Reference-Values-resolution--7a1bd99706.md)
- [`<rounding-strategy>`](Web-CSS-Reference-Values-round--f2a8f9a672.md) (`down`, `up`, `to-zero`)
- [string](Web-CSS-Reference-Values-string--e0166458c2.md)
- [`<syntax>`](Web-CSS-Guides-Syntax-Introduction--bff64a3652.md)
- [time-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/time-percentage)
- [time](Web-CSS-Reference-Values-time--1949f1bf15.md)
- [&lt;url&gt;](Web-CSS-Reference-Values-url_value--400b4d5840.md)
- [`<url-modifier>`](Web-CSS-Reference-Values-url_function--0d0626b266.md)

The CSS values and units module also introduces the [frequency](Web-CSS-Reference-Values-frequency--5e9dc6fd4e.md) and [frequency-percentage](Web-CSS-Reference-Values-frequency-percentage--bd7747b905.md) data types. Currently, no browsers support these features.

#### Units

- [`%` (percentage)](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
- [`cap`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`ch`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`cm`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`deg`](Web-CSS-Reference-Values-angle--351b81e429.md)
- [`dpcm`](Web-CSS-Reference-Values-resolution--7a1bd99706.md)
- [`dpi`](Web-CSS-Reference-Values-resolution--7a1bd99706.md)
- [`dppx`](Web-CSS-Reference-Values-resolution--7a1bd99706.md)
- [`dvb`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`dvh`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`dvi`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`dvmax`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`dvmin`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`dvw`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`em`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`ex`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`grad`](Web-CSS-Reference-Values-angle--351b81e429.md)
- [`Hz`](Web-CSS-Reference-Values-frequency--5e9dc6fd4e.md)
- [`ic`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`in`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`kHz`](Web-CSS-Reference-Values-frequency--5e9dc6fd4e.md)
- [`lh`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`lvb`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`lvh`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`lvi`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`lvmax`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`lvmin`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`lvw`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`mm`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`ms`](Web-CSS-Reference-Values-time--1949f1bf15.md)
- [`pc`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`pt`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`px`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`Q`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`rad`](Web-CSS-Reference-Values-angle--351b81e429.md)
- [`rcap`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`rch`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`rem`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`rex`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`ric`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`rlh`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`s`](Web-CSS-Reference-Values-time--1949f1bf15.md)
- [`svb`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`svh`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`svi`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`svmax`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`svmin`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`svw`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`turn`](Web-CSS-Reference-Values-angle--351b81e429.md)
- [`vb`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`vh`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`vi`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`vmax`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`vmin`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`vw`](Web-CSS-Reference-Values-length--3aea6e399e.md)
- [`x`](Web-CSS-Reference-Values-resolution--7a1bd99706.md)

[Flex units](Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md) (`fr`) and [container units](Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md) (`cqb`, `cqh`, `cqi`, `cqmax`, `cqmin`, `cqw`) are defined in the [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) and [CSS conditional rules](Web-CSS-Guides-Conditional_rules--99d1fddca4.md) modules, respectively.

#### Unit categorizations

- [Absolute length units](Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md) (`cm`, `in`, `mm`, `pc`, `pt`, `px`, `Q`)
- [Angle units](Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md) (`deg`, `grad`, `rad`, `turn`)
- [Default viewport units](Web-CSS-Reference-Values-length--3aea6e399e.md) (`vb` , `vh`, `vi` , `vmax`, `vmin`, `vw`)
- [Dynamic viewport units](Web-CSS-Reference-Values-length--3aea6e399e.md) (`dvb`, `dvh`, `dvi`, `dvmax`, `dvmin`, `dvw`)
- [Frequency units](Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md) (`Hz`, `kHz`)
- [Large viewport-percentage units](Web-CSS-Reference-Values-length--3aea6e399e.md) (`lvb`, `lvh`, `lvi`, `lvmax`, `lvmin`, `lvw`)
- [Local font-relative length units](Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md) (`cap`, `ch`, `em`, `ex`, `ic`, `lh`)
- [Physical units](Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md) (`cm`, `in`, `mm`, `pc`, `pt`, `Q`)
- [Relative length units](Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md) (`cap`, `ch`, `em`, `ex`, `ic`, `lh`, `rem`, `rlh`, `vb`, `vh`, `vi`, `vmax`, `vmin`, `vw`)
- [Resolution units](Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md) (`dpcm`, `dpi` , `dppx`, `x`)
- [Root font-relative length units](Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md) (`rcap`, `rch`, `rem`, `rex`, `ric`, `rlh`)
- [Small viewport-percentage unit](Web-CSS-Reference-Values-length--3aea6e399e.md) (`svb`, `svh`, `svi`, `svmax`, `svmin`, `svw`)
- [Time units](Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md) (`ms`, `s`)
- [Viewport units](Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md) (`dvh`, `dvw`, `lvh`, `lvw`, `svh`, `svw`, `vb` , `vh`, `vi` , `vmax`, `vmin`, `vw`)
- [Visual angle unit](Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md) (`px`)

### Key concepts

- [Advance measure](https://developer.mozilla.org/en-US/docs/Glossary/Advance%20measure)
- [Bracketed range notation](Web-CSS-Guides-Values_and_units-Value_definition_syntax--a8a021cc13.md)
- [Component value combinators](Web-CSS-Guides-Values_and_units-Value_definition_syntax--a8a021cc13.md)
- [CSS-wide keywords](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md)
- [Device pixel](https://developer.mozilla.org/en-US/docs/Glossary/Device%20pixel)
- [Functional notation](Web-CSS-Reference-Values-Functions--3a99218b28.md)
- [Identifier](https://developer.mozilla.org/en-US/docs/Glossary/Identifier)
- [Interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md)
- [Keyword](https://developer.mozilla.org/en-US/docs/Glossary/Keyword)
- [Math function](Web-CSS-Guides-Values_and_units-Using_math_functions--589e96956c.md)
- [Numeric data types](Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md)
- [Origin](../glossary/Glossary-Origin--63ebd9f4a6.md)
- [Pixel](https://developer.mozilla.org/en-US/docs/Glossary/Pixel)
- [Textual data types](Web-CSS-Guides-Values_and_units-Textual_data_types--cb5860f93c.md)
- [URL](https://developer.mozilla.org/en-US/docs/Glossary/URL)
- [Value definition syntax](Web-CSS-Guides-Values_and_units-Value_definition_syntax--a8a021cc13.md)

## Guides

- [CSS data types](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md)
  - : Introduction to CSS data types that define typical values accepted by CSS properties and functions.

- [Numeric data types](Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md)
  - : Overview of the numeric data types, including integers, numbers, percentages, and dimensions, along with relative and absolute dimensions, angles, and time units.

- [Textual data types](Web-CSS-Guides-Values_and_units-Textual_data_types--cb5860f93c.md)
  - : Overview of the textual data types, including pre-defined keyword values, global CSS keyword values, and URLs.

- [CSS value functions](Web-CSS-Reference-Values-Functions--3a99218b28.md)
  - : Overview of the CSS statements that invoke special data processing or calculations to return a CSS value for a CSS property.

- [Using CSS math functions](Web-CSS-Guides-Values_and_units-Using_math_functions--589e96956c.md)
  - : The CSS math functions that allow a property value to be written as a mathematical expression.

- [Value definition syntax](Web-CSS-Guides-Values_and_units-Value_definition_syntax--a8a021cc13.md)
  - : The formal grammar used to define the set of valid values for CSS properties and functions.

- [Using CSS typed arithmetic](Web-CSS-Guides-Values_and_units-Using_typed_arithmetic--d9d414adf6.md)
  - : An explanation of CSS typed arithmetic behavior and use cases enabled by it.

- [Learn: Values and units](../learn_web_development/Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md)
  - : A look at some of the most frequently used value types, what they are, and how they work.

- [CSS value serialization](../web-api/Web-API-CSS_Object_Model-CSS_value_serialization--e303e4a90b.md)
  - : How [CSSOM APIs](../web-api/Web-API-CSS_Object_Model--bfdc281145.md) serialize color and other values into standardized string representations.

## Related

- [CSS cascading and inheritance](Web-CSS-Guides-Cascade--6872787679.md) module
  - [initial](Web-CSS-Reference-Values-initial--d348bd4396.md)
  - [inherit](Web-CSS-Reference-Values-inherit--3446314b8e.md)
  - [revert](Web-CSS-Reference-Values-revert--2246e4698c.md)
  - [revert-layer](Web-CSS-Reference-Values-revert-layer--11c6f5ff4b.md)
  - [unset](Web-CSS-Reference-Values-unset--e193069961.md)
  - [all](Web-CSS-Reference-Properties-all--368d1e3bb1.md)

- [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) module
  - [&lt;flex&gt;](Web-CSS-Reference-Properties-flex--8a44a2eb92.md)
  - [Flex units](Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md) (`fr`)

- [CSS conditional rules](Web-CSS-Guides-Conditional_rules--99d1fddca4.md) module
  - [Container units](Web-CSS-Guides-Values_and_units-Numeric_data_types--e7e48be0b5.md) (`cqb`, `cqh`, `cqi`, `cqmax`, `cqmin`, `cqw`)

- [CSS colors](Web-CSS-Guides-Colors--d0bd84cf09.md) module
  - [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
  - [system-color](Web-CSS-Reference-Values-system-color--bfd4e54605.md)
  - [`color-mix()`](Web-CSS-Reference-Values-color_value-color-mix--6943b50432.md)

- [CSS images](Web-CSS-Guides-Images--ab59b643d3.md) module
  - [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image)
  - [gradient](Web-CSS-Reference-Values-gradient--e8134947df.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Values_and_units)

## See also

- [CSS syntax](Web-CSS-Guides-Syntax--364bd38e93.md) module
- [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md) module
