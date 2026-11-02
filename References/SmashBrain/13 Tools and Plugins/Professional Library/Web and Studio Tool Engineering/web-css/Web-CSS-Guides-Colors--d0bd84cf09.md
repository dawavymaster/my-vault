---
title: MDN — CSS colors
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Colors
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 12ef0cdc664b12af4b8da51e67d90dbac6496222b705fb4ef0b9a2a46366174f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 879
---

# MDN — CSS colors

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) · [RGB](../glossary/Glossary-RGB--2c5cf715e5.md) · [CSS Object Model (CSSOM)](../web-api/Web-API-CSS_Object_Model--bfdc281145.md) · [CSS value serialization](../web-api/Web-API-CSS_Object_Model-CSS_value_serialization--e303e4a90b.md) · [Applying styles and colors](../web-api/Web-API-Canvas_API-Tutorial-Applying_styles_and_colors--05746c1d8a.md) · [Web Accessibility: Understanding Colors and Luminance](../web-accessibility/Web-Accessibility-Guides-Colors_and_Luminance--79b0eeda70.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Colors) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/colors/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/colors/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `['https://drafts.csswg.org/css-color/', 'https://drafts.csswg.org/css-color-5/']`

## Reference text

The **CSS colors** module defines colors, color types, color blending, opacity, and how you can apply these colors and effects to HTML content.

While this module has only two CSS properties, [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) and [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity), over 20 CSS and SVG properties, CSS images, at-rules, and @media rules depend on these two properties.

## Colors in action

The color syntax converter below shows the values of the currently selected color in [red-green-blue](Web-CSS-Reference-Values-color_value-rgb--decfe8417b.md) (RGB), [hexadecimal](Web-CSS-Reference-Values-hex-color--920ca3fa55.md) (HEX), [hue, saturation, and lightness](Web-CSS-Reference-Values-color_value-hsl--83fe495589.md) (HSL), and [hue, whiteness, and blackness](Web-CSS-Reference-Values-color_value-hwb--244577e662.md) (HWB) CSS color formats. All the RGB, HEX, HSL, and HWB color values here, while written differently, represent the same color value.

[Interactive GitHub sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Colors)

Selecting a color via the [color picker](../web-html/Web-HTML-Reference-Elements-input-color--1d5881e49e.md) and an opacity via the [slider](../web-html/Web-HTML-Reference-Elements-input-range--60f4d792b3.md) updates the RGB, HEX, HSL, and HWB values. When you choose a new color or opacity value, the color of the background and the slider update via the CSS properties [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) and [accent-color](Web-CSS-Reference-Properties-accent-color--ff9fe4f908.md), respectively.

To see the code for this color syntax converter, [view the source on GitHub](https://github.com/mdn/css-examples/blob/main/modules/colors.html).

## Reference

### Properties

- [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
- [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity)

### At-rules and descriptors

The CSS colors module also introduces the [@color-profile](Web-CSS-Reference-At-rules--color-profile--0090a14d5c.md) at-rule, along with its `components`, `rendering-intent` and `src` descriptors. Currently, no browsers support these features.

### Functions

- Color functions:
  - [`rgb()`](Web-CSS-Reference-Values-color_value-rgb--decfe8417b.md)
  - [`hsl()`](Web-CSS-Reference-Values-color_value-hsl--83fe495589.md)
  - [`hwb()`](Web-CSS-Reference-Values-color_value-hwb--244577e662.md)
  - [`lab()`](Web-CSS-Reference-Values-color_value-lab--5306e7d65c.md)
  - [`lch()`](Web-CSS-Reference-Values-color_value-lch--d2e8f46bd9.md)
  - [`oklab()`](Web-CSS-Reference-Values-color_value-oklab--b89e3584e5.md)
  - [`oklch()`](Web-CSS-Reference-Values-color_value-oklch--6989f29d70.md)
  - [`color()`](Web-CSS-Reference-Values-color_value-color--0937e8fd34.md)
- [`alpha()`](Web-CSS-Reference-Values-color_value-alpha--1437aa9e45.md)
- [`color-mix()`](Web-CSS-Reference-Values-color_value-color-mix--6943b50432.md)
- [`contrast-color()`](Web-CSS-Reference-Values-color_value-contrast-color--b32b6c6a07.md)
- [light-dark()](Web-CSS-Reference-Values-color_value-light-dark--51d5172439.md)

The CSS color modules also introduce the [device-cmyk()](Web-CSS-Reference-Values-color_value-device-cmyk--b17d23adae.md) function. Currently, no browsers support this feature.

### Data types

- [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
- [`<color-function>`](#functions)
- [hex-color](Web-CSS-Reference-Values-hex-color--920ca3fa55.md)
- [named-color](Web-CSS-Reference-Values-named-color--b3c5a26326.md)
- [alpha-value](Web-CSS-Reference-Values-alpha-value--18d41c1f1b.md)
- [hue](Web-CSS-Reference-Values-hue--ef87b32ae2.md)
- [system-color](Web-CSS-Reference-Values-system-color--bfd4e54605.md)
- [`<colorspace-params>`](Web-CSS-Reference-Values-color_value-color--0937e8fd34.md)

### Glossary terms and keywords

- [Color space](https://developer.mozilla.org/en-US/docs/Glossary/Color%20space)
- [`currentColor`](Web-CSS-Reference-Values-color_value--d48afe8bad.md)
- [Interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md)
- [RGB](../glossary/Glossary-RGB--2c5cf715e5.md)
- [`transparent`](Web-CSS-Reference-Values-named-color--b3c5a26326.md)

### Interfaces

The CSS color module also introduces the `CSSColorProfileRule` interface. Currently, no browsers support this feature.

## Guides

- [Applying color to HTML elements using CSS](Web-CSS-Guides-Colors-Applying_color--16154875a8.md)
  - : A guide to using CSS to apply color to a variety of types of content, including all CSS properties that accept `<color>` as a value.
- [CSS color values](Web-CSS-Guides-Colors-Color_values--e6ea0167ca.md)
  - : An overview of color spaces and the different `<color>` functional notations available in CSS.
- [Using color wisely](Web-CSS-Guides-Colors-Using_color_wisely--cefbe30807.md)
  - : Color theory and resources, including finding the right colors to create an accessible color palette, contrast, and printing in color.
- [Using relative colors](Web-CSS-Guides-Colors-Using_relative_colors--b82cdf33ee.md)
  - : This article explains relative CSS color syntax, shows what the different options are, and looks at some illustrative examples.
- [Understanding color and luminance](../web-accessibility/Web-Accessibility-Guides-Colors_and_Luminance--79b0eeda70.md)
  - : Color perception and using colors with color insensitive (color blind) users, reduced vision users and users with vestibular disorders or other neurological disorders in mind.
- [WCAG 1.4.1: Color contrast](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable-Color_con--47d06bfbd1.md)
  - : Explanation of contrast requirements between background and foreground content to ensure legibility.
- [CSS value serialization](../web-api/Web-API-CSS_Object_Model-CSS_value_serialization--e303e4a90b.md)
  - : How [CSSOM APIs](../web-api/Web-API-CSS_Object_Model--bfdc281145.md) serialize color and other values into standardized string representations.

## Related concepts

- CSS properties that are part of other specifications:
  - [accent-color](Web-CSS-Reference-Properties-accent-color--ff9fe4f908.md)
  - [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md)
  - [background-image](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md)
  - [border-color](Web-CSS-Reference-Properties-border-color--f1fc4640ec.md)
  - [box-shadow](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md)
  - [caret-color](Web-CSS-Reference-Properties-caret-color--ec352452fe.md)
  - [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
  - [color-scheme](Web-CSS-Reference-Properties-color-scheme--e71f03bce6.md)
  - [column-rule-color](Web-CSS-Reference-Properties-column-rule-color--dd165974e2.md)
  - [dynamic-range-limit](Web-CSS-Reference-Properties-dynamic-range-limit--5a56aac4eb.md)
  - [outline-color](Web-CSS-Reference-Properties-outline-color--133091f0ae.md)
  - [scrollbar-color](Web-CSS-Reference-Properties-scrollbar-color--f2fa1cd00c.md)
  - [text-decoration-color](Web-CSS-Reference-Properties-text-decoration-color--8a0268d7b8.md)
  - [text-emphasis-color](https://developer.mozilla.org/en-US/docs/Web/CSS/text-emphasis-color)
  - [text-shadow](Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md)
  - [-webkit-tap-highlight-color](https://developer.mozilla.org/en-US/docs/Web/CSS/-webkit-tap-highlight-color)
- [dynamic-range-limit-mix()](Web-CSS-Reference-Values-dynamic-range-limit-mix--7908758e8a.md) function
- SVG color properties that are part of other specifications:
  - [`fill`](../web-svg/Web-SVG-Reference-Attribute-fill--913823b09f.md)
  - [`flood-color`](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/flood-color)
  - [`lighting-color`](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/lighting-color)
  - [`stop-color`](../web-svg/Web-SVG-Reference-Attribute-stop-color--d73ecf37c8.md)
  - [`stroke`](../web-svg/Web-SVG-Reference-Attribute-stroke--ddfb30d3e1.md)
- SVG [`color`](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/color) attribute
- [Color wheel](https://developer.mozilla.org/en-US/docs/Glossary/Color%20wheel) glossary term
- [Interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) glossary term
- The [@font-palette-values](Web-CSS-Reference-At-rules--font-palette-values--7e95f2d5db.md) at-rule [`override-colors`](Web-CSS-Reference-At-rules--font-palette-values-override-colors--6ed70414b2.md) descriptor
- The [@color-profile](Web-CSS-Reference-At-rules--color-profile--0090a14d5c.md) at-rule
- The [`color-gamut`](Web-CSS-Reference-At-rules--media-color-gamut--972912bf42.md) @media feature
- The [`forced-colors`](Web-CSS-Reference-At-rules--media-forced-colors--0e19fdfa30.md) @media feature

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Colors)

## See also

- [CSS color adjustment](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Color_adjustment) module and [print-color-adjust](Web-CSS-Reference-Properties-print-color-adjust--7dc0702a06.md)
- [gradient](Web-CSS-Reference-Values-gradient--e8134947df.md) defined in [CSS images](Web-CSS-Guides-Images--ab59b643d3.md) module
- The [`VideoColorSpace`](https://developer.mozilla.org/en-US/docs/Web/API/VideoColorSpace) interface
- [`<feColorMatrix>`](../web-svg/Web-SVG-Reference-Element-feColorMatrix--390ec51ce1.md) SVG element
- [Canvas API: applying styles and colors](../web-api/Web-API-Canvas_API-Tutorial-Applying_styles_and_colors--05746c1d8a.md)
- Tools:
  - [Color format converter](Web-CSS-Guides-Colors-Color_format_converter--3ffd9b5e2f.md)
  - [Color mixer](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Colors/Color_mixer)
