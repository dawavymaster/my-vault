---
title: MDN — CSS value functions
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/Functions
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c009adb73ec95c4944996a54b10193b68c4e9a2ce9dc69ea2c1f83847e13635a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2110
---

# MDN — CSS value functions

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS values and units](../learn_web_development/Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using feature queries](Web-CSS-Guides-Conditional_rules-Using_feature_queries--71600474ed.md) · [Using container size and style queries](Web-CSS-Guides-Containment-Container_size_and_style_queries--6c0ebf8f25.md) · [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) · [Using media queries](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/Functions) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/functions/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/functions/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

**CSS value functions** are statements that invoke special data processing or calculations to return a [CSS](Web-CSS--2f6ea8623d.md) [value](Web-CSS-Guides-Values_and_units--907911575e.md) for a CSS property. CSS value functions represent more complex [data types](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) and they may take some input arguments to calculate the return value.

## Syntax

```plain
selector {
  property: function([argument]? [, argument]!);
}
```

The value syntax starts with the **name of the function**, followed by a left parenthesis `(`. Next up are the argument(s), and the function is finished off with a closing parenthesis `)`.

Functions can take multiple arguments, which are formatted similarly to CSS property values. Whitespace is allowed, but they are optional inside the parentheses. In some functional notations multiple arguments are separated by commas, while others use spaces.

> [!NOTE]
> The CSS value functions are used as property values and should not be confused with pseudo-classes. The [functional pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md), [linguistic pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md), and several [tree-structural pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) require parameter values, but they're not value functions. The conditional at-rules are also not value functions; the parentheses are used for groupings.

## Transform functions

The [&lt;transform-function&gt;](Web-CSS-Reference-Values-transform-function--b633cc70ef.md) CSS [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) represent appearance transformation. It is used as a value of [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md) property.

### Translate functions

- [translateX()](Web-CSS-Reference-Values-transform-function-translateX--f30ac336ad.md)
  - : Translates an element horizontally.
- [translateY()](Web-CSS-Reference-Values-transform-function-translateY--6f12d0bda1.md)
  - : Translates an element vertically.
- [translateZ()](Web-CSS-Reference-Values-transform-function-translateZ--7a334474ec.md)
  - : Translates an element along the z-axis.
- [translate()](Web-CSS-Reference-Values-transform-function-translate--ba863e3d34.md)
  - : Translates an element on the 2D plane.
- [translate3d()](Web-CSS-Reference-Values-transform-function-translate3d--2a24876425.md)
  - : Translates an element in 3D space.

### Rotation functions

- [rotateX()](Web-CSS-Reference-Values-transform-function-rotateX--8374959fdb.md)
  - : Rotates an element around the horizontal axis.
- [rotateY()](Web-CSS-Reference-Values-transform-function-rotateY--f1f9195136.md)
  - : Rotates an element around the vertical axis.
- [rotateZ()](Web-CSS-Reference-Values-transform-function-rotateZ--0f49641629.md)
  - : Rotates an element around the z-axis.
- [rotate()](Web-CSS-Reference-Values-transform-function-rotate--537bed9523.md)
  - : Rotates an element around a fixed point on the 2D plane.
- [rotate3d()](Web-CSS-Reference-Values-transform-function-rotate3d--3c0ff6a364.md)
  - : Rotates an element around a fixed axis in 3D space.

### Scaling functions

- [scaleX()](Web-CSS-Reference-Values-transform-function-scaleX--51d609cb50.md)
  - : Scales an element up or down horizontally.
- [scaleY()](Web-CSS-Reference-Values-transform-function-scaleY--d3f26224da.md)
  - : Scales an element up or down vertically.
- [scaleZ()](Web-CSS-Reference-Values-transform-function-scaleZ--42dcf087cc.md)
  - : Scales an element up or down along the z-axis.
- [scale()](Web-CSS-Reference-Values-transform-function-scale--4bcdc86f93.md)
  - : Scales an element up or down on the 2D plane.
- [scale3d()](Web-CSS-Reference-Values-transform-function-scale3d--ad74c56687.md)
  - : Scales an element up or down in 3D space.

### Skew functions

- [skewX()](Web-CSS-Reference-Values-transform-function-skewX--9fc678f952.md)
  - : Skews an element in the horizontal direction.
- [skewY()](Web-CSS-Reference-Values-transform-function-skewY--a5794f490a.md)
  - : Skews an element in the vertical direction.
- [skew()](Web-CSS-Reference-Values-transform-function-skew--e4159a09bc.md)
  - : Skews an element on the 2D plane.

### Matrix functions

- [matrix()](Web-CSS-Reference-Values-transform-function-matrix--409eee6451.md)
  - : Describes a homogeneous 2D transformation matrix.
- [matrix3d()](Web-CSS-Reference-Values-transform-function-matrix3d--0b1c0f21dc.md)
  - : Describes a 3D transformation as a 4×4 homogeneous matrix.

### Perspective functions

- [perspective()](Web-CSS-Reference-Values-transform-function-perspective--ade523d515.md)
  - : Sets the distance between the user and the z=0 plane.

## Math functions

The math functions allow CSS numeric values to be written as mathematical expressions.

Each of the pages below contains detailed information about a math function's syntax, browser compatibility data, examples, and more. For a holistic introduction to CSS math functions, see [Using CSS math functions](Web-CSS-Guides-Values_and_units-Using_math_functions--589e96956c.md).

### Basic arithmetic

- [calc()](Web-CSS-Reference-Values-calc--245cca13e0.md)
  - : Performs basic arithmetic calculations on numerical values.
- [calc-size()](Web-CSS-Reference-Values-calc-size--87d27cd3e2.md)
  - : Perform calculations on intrinsic size values such as `auto`, `fit-content`, and `max-content`, which are not supported by the `calc()` function.

### Comparison functions

- [min()](Web-CSS-Reference-Values-min--9752f840bf.md)
  - : Calculates the smallest of a list of values.
- [max()](Web-CSS-Reference-Values-max--d4ae5c5429.md)
  - : Calculates the largest of a list of values.
- [clamp()](Web-CSS-Reference-Values-clamp--d7af24e866.md)
  - : Calculates the central of a minimum, central, and maximum values.

### Stepped value functions

- [round()](Web-CSS-Reference-Values-round--f2a8f9a672.md)
  - : Calculates a rounded number based on a rounding strategy.
- [mod()](Web-CSS-Reference-Values-mod--20c33b51e3.md)
  - : Calculates a modulus (with the same sign as the divisor) when dividing one number by another.
- [progress()](Web-CSS-Reference-Values-progress--9618337e5a.md)
  - : Calculates the position of a value between two other values — a start value and an end value. The result represents the progress between the start and end values, where 0 is the start, and 1 is the end.
- [rem()](Web-CSS-Reference-Values-rem--e21cb9efe7.md)
  - : Calculates a remainder (with the same sign as the dividend) when dividing one number by another.

### Trigonometric functions

- [sin()](Web-CSS-Reference-Values-sin--834b32da6a.md)
  - : Calculates the trigonometric sine of a number.
- [cos()](Web-CSS-Reference-Values-cos--c81a2d6e82.md)
  - : Calculates the trigonometric cosine of a number.
- [tan()](Web-CSS-Reference-Values-tan--632120ea6e.md)
  - : Calculates the trigonometric tangent of a number.
- [asin()](https://developer.mozilla.org/en-US/docs/Web/CSS/asin)
  - : Calculates the trigonometric inverse sine of a number.
- [acos()](https://developer.mozilla.org/en-US/docs/Web/CSS/acos)
  - : Calculates the trigonometric inverse cosine of a number.
- [atan()](Web-CSS-Reference-Values-atan--319c60f122.md)
  - : Calculates the trigonometric inverse tangent of a number.
- [atan2()](Web-CSS-Reference-Values-atan2--e9ef0e02d9.md)
  - : Calculates the trigonometric inverse tangent of two-numbers in a plane.

### Exponential functions

- [pow()](Web-CSS-Reference-Values-pow--440101e5d8.md)
  - : Calculates the base raised to the power of a number.
- [sqrt()](Web-CSS-Reference-Values-sqrt--3c45dac766.md)
  - : Calculates the square root of a number.
- [hypot()](Web-CSS-Reference-Values-hypot--18a6d81c57.md)
  - : Calculates the square root of the sum of the squares of its arguments.
- [log()](Web-CSS-Reference-Values-log--cc677d6942.md)
  - : Calculates the logarithm of a number.
- [exp()](Web-CSS-Reference-Values-exp--8d9ba07c95.md)
  - : Calculates `e` raised to the power of a number.

### Random value functions

- [random](Web-CSS-Reference-Values-random--1124309d31.md)
  - : Generates a random value between a minimum and maximum value.

### Sign-related functions

- [abs()](Web-CSS-Reference-Values-abs--3fb1fd84a2.md)
  - : Calculates the absolute value of a number.
- [sign()](Web-CSS-Reference-Values-sign--38521c2422.md)
  - : Calculates the sign (positive or negative) of the number.

## Filter functions

The [filter-function](Web-CSS-Reference-Values-filter-function--616cecbe21.md) CSS [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) represents a graphical effect that can change the appearance of an input image. It is used in the [filter](Web-CSS-Reference-Properties-filter--8043f060d3.md) and [backdrop-filter](Web-CSS-Reference-Properties-backdrop-filter--d38ec977ad.md) properties.

- [blur()](Web-CSS-Reference-Values-filter-function-blur--c98ddae4aa.md)
  - : Increases the image gaussian blur.
- [brightness()](Web-CSS-Reference-Values-filter-function-brightness--ad8fcd467f.md)
  - : Brightens or darkens an image.
- [contrast()](Web-CSS-Reference-Values-filter-function-contrast--eb7751eb78.md)
  - : Increases or decreases the image contrast.
- [drop-shadow()](Web-CSS-Reference-Values-filter-function-drop-shadow--1ba5a91418.md)
  - : Applies a drop shadow behind an image.
- [grayscale()](https://developer.mozilla.org/en-US/docs/Web/CSS/filter-function/grayscale)
  - : Converts an image to grayscale.
- [hue-rotate()](Web-CSS-Reference-Values-filter-function-hue-rotate--a69ba3224e.md)
  - : Changes the overall hue of an image.
- [invert()](Web-CSS-Reference-Values-filter-function-invert--dc6a59bbc1.md)
  - : Inverts the colors of an image.
- [opacity()](Web-CSS-Reference-Values-filter-function-opacity--9796d6f08a.md)
  - : Adds transparency to an image.
- [saturate()](Web-CSS-Reference-Values-filter-function-saturate--9880f6ee30.md)
  - : Changes the overall saturation of an image.
- [sepia()](https://developer.mozilla.org/en-US/docs/Web/CSS/filter-function/sepia)
  - : Increases the sepia of an image.

## Color functions

The [&lt;color&gt;](Web-CSS-Reference-Values-color_value--d48afe8bad.md) CSS [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) specifies different color representations.

- [rgb()](Web-CSS-Reference-Values-color_value-rgb--decfe8417b.md)
  - : Defines a given color according to its red, green, blue and alpha (transparency) components.
- [hsl()](Web-CSS-Reference-Values-color_value-hsl--83fe495589.md)
  - : Defines a given color according to its hue, saturation, lightness and alpha (transparency) components.
- [hwb()](Web-CSS-Reference-Values-color_value-hwb--244577e662.md)
  - : Defines a given color according to its hue, whiteness and blackness components.
- [lch()](Web-CSS-Reference-Values-color_value-lch--d2e8f46bd9.md)
  - : Defines a given color according to its lightness, chroma and hue components.
- [oklch()](Web-CSS-Reference-Values-color_value-oklch--6989f29d70.md)
  - : Defines a given color according to its lightness, chroma, hue and alpha (transparency) components.
- [lab()](Web-CSS-Reference-Values-color_value-lab--5306e7d65c.md)
  - : Defines a given color according to its lightness, a-axis distance and b-axis distance in the Lab colorspace.
- [oklab()](Web-CSS-Reference-Values-color_value-oklab--b89e3584e5.md)
  - : Defines a given color according to its lightness, a-axis distance, b-axis distance in the Lab colorspace and alpha (transparency).
- [color()](Web-CSS-Reference-Values-color_value-color--0937e8fd34.md)
  - : Specifies a particular, specified colorspace rather than the implicit sRGB colorspace.
- [color-mix()](Web-CSS-Reference-Values-color_value-color-mix--6943b50432.md)
  - : Mixes two color values in a given colorspace by a given amount.
- [contrast-color()](Web-CSS-Reference-Values-color_value-contrast-color--b32b6c6a07.md)
  - : Returns a color with maximum color contrast for a given color.
- [device-cmyk()](Web-CSS-Reference-Values-color_value-device-cmyk--b17d23adae.md)
  - : Defines CMYK colors in a device-dependent way.
- [alpha()](Web-CSS-Reference-Values-color_value-alpha--1437aa9e45.md)
  - : Returns a color with a modified alpha (transparency) channel.
- [light-dark()](Web-CSS-Reference-Values-color_value-light-dark--51d5172439.md)
  - : Returns one of two provided colors based on the current color scheme.
- [dynamic-range-limit-mix()](Web-CSS-Reference-Values-dynamic-range-limit-mix--7908758e8a.md)
  - : Creates a custom maximum luminance limit that is a mix of different [dynamic-range-limit](Web-CSS-Reference-Properties-dynamic-range-limit--5a56aac4eb.md) keywords in specified percentages.

## Image functions

The [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image) CSS [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) provides graphical representation of images or gradients.

### Gradient functions

- [linear-gradient()](Web-CSS-Reference-Values-gradient-linear-gradient--2618c5cd59.md)
  - : Linear gradients transition colors progressively along an imaginary line.
- [radial-gradient()](Web-CSS-Reference-Values-gradient-radial-gradient--a004b97013.md)
  - : Radial gradients transition colors progressively from a center point (origin).
- [conic-gradient()](Web-CSS-Reference-Values-gradient-conic-gradient--45c4b20f8d.md)
  - : Conic gradients transition colors progressively around a circle.
- [repeating-linear-gradient()](Web-CSS-Reference-Values-gradient-repeating-linear-gradient--de87d63bc7.md)
  - : Is similar to `linear-gradient()` and takes the same arguments, but it repeats the color stops infinitely in all directions so as to cover its entire container.
- [repeating-radial-gradient()](Web-CSS-Reference-Values-gradient-repeating-radial-gradient--fe54c7ab70.md)
  - : Is similar to `radial-gradient()` and takes the same arguments, but it repeats the color stops infinitely in all directions so as to cover its entire container.
- [repeating-conic-gradient()](Web-CSS-Reference-Values-gradient-repeating-conic-gradient--2319197a75.md)
  - : Is similar to `conic-gradient()` and takes the same arguments, but it repeats the color stops infinitely in all directions so as to cover its entire container.

### Image functions

- [image()](Web-CSS-Reference-Values-image-image--1ede4ac113.md)
  - : Defines an [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image) in a similar fashion to the [&lt;url&gt;](Web-CSS-Reference-Values-url_value--400b4d5840.md) type, but with added functionality including specifying the image's directionality and fallback images for when the preferred image is not supported.
- [image-set()](Web-CSS-Reference-Values-image-image-set--14c423eecc.md)
  - : Picks the most appropriate CSS image from a given set, primarily for high pixel density screens.
- [cross-fade()](Web-CSS-Reference-Values-cross-fade--5da987d3ce.md)
  - : Blends two or more images at a defined transparency.
- [element()](Web-CSS-Reference-Values-element--e256d932b9.md)
  - : Defines an [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image) value generated from an arbitrary HTML element.
- [paint()](Web-CSS-Reference-Values-image-paint--806f96f3d8.md)
  - : Defines an [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image) value generated with a PaintWorklet.

## Counter functions

CSS counter functions are generally used with the [content](Web-CSS-Reference-Properties-content--d4510d39ad.md) property, although in theory, they may be used wherever a [&lt;string&gt;](Web-CSS-Reference-Values-string--e0166458c2.md) is supported.

- [counter()](Web-CSS-Reference-Values-counter--8e0cf4597c.md)
  - : Returns a string representing the current value of the named counter if there is one.
- [counters()](Web-CSS-Reference-Values-counters--62b8039616.md)
  - : Enables nested counters, returning a concatenated string representing the current values of the named counters, if there are any.
- [symbols()](https://developer.mozilla.org/en-US/docs/Web/CSS/symbols)
  - : Defines the counter styles inline, directly as the value of a property.

## Shape functions

### Basic shapes

The [basic-shape](Web-CSS-Reference-Values-basic-shape--66ab761de4.md) CSS [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) represents a graphical shape. It is used in the [clip-path](Web-CSS-Reference-Properties-clip-path--9a10446fa0.md), [offset-path](Web-CSS-Reference-Properties-offset-path--b984c67869.md), and [shape-outside](Web-CSS-Reference-Properties-shape-outside--261add7bfb.md) properties.

- [circle()](Web-CSS-Reference-Values-basic-shape-circle--18f67faa54.md)
  - : Defines a circle shape.
- [ellipse()](Web-CSS-Reference-Values-basic-shape-ellipse--e27fb6878a.md)
  - : Defines an ellipse shape.
- [inset()](Web-CSS-Reference-Values-basic-shape-inset--9318927819.md)
  - : Defines an inset rectangle shape.
- [rect()](Web-CSS-Reference-Values-basic-shape-rect--bc5fefa9fe.md)
  - : Defines a rectangle shape using the distances from the top and left edges of the reference box.
- [xywh()](Web-CSS-Reference-Values-basic-shape-xywh--91a48a1255.md)
  - : Defines a rectangle shape using the specified distances from the top and left edges of the reference box and the rectangle width and height.
- [polygon()](Web-CSS-Reference-Values-basic-shape-polygon--fab363ef36.md)
  - : Defines a polygon shape.
- [path()](Web-CSS-Reference-Values-basic-shape-path--4903cc708d.md)
  - : Accepts an SVG path string to enable a shape to be drawn.
- [shape()](Web-CSS-Reference-Values-basic-shape-shape--b26ee20217.md)
  - : Accepts a comma-separated list of commands defining the shape to be drawn.

### Other shape functions

- [ray()](Web-CSS-Reference-Values-ray--24dc553255.md)
  - : Valid with [offset-path](Web-CSS-Reference-Properties-offset-path--b984c67869.md); defines the line segment an animated element can follow.
- [superellipse()](Web-CSS-Reference-Values-superellipse--a21315cd8a.md)
  - : Defines the curvature of an ellipse; can be used to specify a [corner-shape-value](Web-CSS-Reference-Values-corner-shape-value--6a8aa4ece5.md), which is used with [corner-shape](Web-CSS-Reference-Properties-corner-shape--80cc968935.md) and its [constituent](Web-CSS-Reference-Properties-corner-shape--80cc968935.md) and [related](Web-CSS-Reference-Properties-corner-shape--80cc968935.md) properties.

## Reference functions

The following functions are used as a value of properties to reference a value defined elsewhere:

- [attr()](Web-CSS-Reference-Values-attr--68550c2d17.md)
  - : Uses the attributes defined on HTML element.
- [env()](Web-CSS-Reference-Values-env--659414c4d2.md)
  - : Uses the user-agent defined as environment variable.
- [if()](Web-CSS-Reference-Values-if--e4f2759e8b.md)
  - : Conditionally sets a property value depending on the result of a [style query](Web-CSS-Guides-Containment-Container_size_and_style_queries--6c0ebf8f25.md), [media query](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md), or [feature query](Web-CSS-Guides-Conditional_rules-Using_feature_queries--71600474ed.md).
- [url()](Web-CSS-Reference-Values-url_function--0d0626b266.md)
  - : Uses a file from the specified URL.
- [var()](Web-CSS-Reference-Values-var--5d74ca948d.md)
  - : Uses the custom property value instead of any part of a value of another property.

## Grid functions

The following functions are used to define a [CSS grid](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md):

- [fit-content()](Web-CSS-Reference-Values-fit-content--7f44424aeb.md)
  - : Clamps a given size to an available size according to the formula `min(maximum size, max(minimum size, argument))`.
- [minmax()](Web-CSS-Reference-Values-minmax--532afaf700.md)
  - : Defines a size range greater-than or equal-to _min_ and less-than or equal-to _max_.
- [repeat()](Web-CSS-Reference-Values-repeat--02dbf3c344.md)
  - : Represents a repeated fragment of the track list, allowing a large number of columns or rows that exhibit a recurring pattern.

## Font functions

CSS font functions are used with the [font-variant-alternates](Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md) property to control the use of alternate glyphs.

- [stylistic()](https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-alternates#stylistic)
  - : Enables stylistic alternates for individual characters. The parameter is a font-specific name mapped to a number. It corresponds to the OpenType value `salt`, like `salt 2`.
- [styleset()](https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-alternates#styleset)
  - : Enables stylistic alternatives for sets of characters. The parameter is a font-specific name mapped to a number. It corresponds to the OpenType value `ssXY`, such as `ss02`.
- [character-variant()](https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-alternates#character-variant)
  - : Enables specific stylistic alternatives for characters. It is similar to `styleset()`, but doesn't create coherent glyphs for a set of characters; individual characters will have independent and not necessarily coherent styles. The parameter is a font-specific name mapped to a number. It corresponds to the OpenType value `cvXY`, such as `cv02`.
- [swash()](https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-alternates#swash)
  - : Enables [swash](https://en.wikipedia.org/wiki/Swash_%28typography%29) glyphs. The parameter is a font-specific name mapped to a number. It corresponds to the OpenType values `swsh` and `cswh`, such as `swsh 2` and `cswh 2`.
- [ornaments()](https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-alternates#ornaments)
  - : Enables ornaments such as [fleurons](https://en.wikipedia.org/wiki/Fleuron_%28typography%29) and other dingbat glyphs. The parameter is a font-specific name mapped to a number. It corresponds to the OpenType value `ornm`, such as `ornm 2`.
- [annotation()](https://developer.mozilla.org/en-US/docs/Web/CSS/font-variant-alternates#annotation)
  - : Enables annotations such as circled digits or inverted characters. The parameter is a font-specific name mapped to a number. It corresponds to the OpenType value `nalt`, such as `nalt 2`.

## Easing functions

The [easing-function](Web-CSS-Reference-Values-easing-function--5be8c3d93f.md) CSS [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) represents a mathematical function. It is used in transition and animation properties:

- [linear()](Web-CSS-Reference-Values-easing-function-linear--c1cd9a6cda.md)
  - : Easing function that interpolates linearly between its points.
- [cubic-bezier()](Web-CSS-Reference-Values-easing-function-cubic-bezier--51010b99ae.md)
  - : Easing function that defines a cubic Bézier curve.
- [steps()](Web-CSS-Reference-Values-easing-function-steps--9f30dfb3d6.md)
  - : Iteration along a specified number of stops along the transition, displaying each stop for equal lengths of time.

## Animation functions

The following functions are used as a value of different [animation-timeline](Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md) properties:

- [scroll()](Web-CSS-Reference-Properties-animation-timeline-scroll--98f34a3a3f.md)
  - : Sets the [animation-timeline](Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md) of an element to an _anonymous scroll progress timeline_.
- [view()](Web-CSS-Reference-Properties-animation-timeline-view--2c1c8584fc.md)
  - : Sets the [animation-timeline](Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md) of an element to an _anonymous view progress timeline_.

## Anchor positioning functions

The anchor positioning functions are used when positioning and sizing anchor-positioned elements relative to the location and size of their associated anchor elements.

- [anchor()](Web-CSS-Reference-Values-anchor--2ea48a8528.md)
  - : Returns a length relative to the position of the edges of an anchor-positioned element's associated anchor element.
- [anchor-size()](Web-CSS-Reference-Values-anchor-size--f8d37e872b.md)
  - : Returns a length relative to the size of the associated anchor element.

## Tree counting functions

The following functions return an integer value based on the DOM tree, rather than the flat tree like most CSS values do:

- [sibling-index()](Web-CSS-Reference-Values-sibling-index--2845f66b82.md)
  - : Returns an integer reflecting the position of the selected element among its siblings.
- [sibling-count()](Web-CSS-Reference-Values-sibling-count--e300b83440.md)
  - : Returns an integer reflecting the total number of siblings, including the selected element.

## Alphabetical index of functions

- [-moz-image-rect](https://developer.mozilla.org/en-US/docs/Web/CSS/-moz-image-rect) [Upstream template: non-standard_inline] *[deprecated]*
- [abs](Web-CSS-Reference-Values-abs--3fb1fd84a2.md)
- [acos](https://developer.mozilla.org/en-US/docs/Web/CSS/acos)
- [alpha](Web-CSS-Reference-Values-color_value-alpha--1437aa9e45.md)
- [anchor](Web-CSS-Reference-Values-anchor--2ea48a8528.md)
- [anchor-size](Web-CSS-Reference-Values-anchor-size--f8d37e872b.md)
- [asin](https://developer.mozilla.org/en-US/docs/Web/CSS/asin)
- [atan](Web-CSS-Reference-Values-atan--319c60f122.md)
- [atan2](Web-CSS-Reference-Values-atan2--e9ef0e02d9.md)
- [attr](Web-CSS-Reference-Values-attr--68550c2d17.md)
- [blur()](Web-CSS-Reference-Values-filter-function-blur--c98ddae4aa.md)
- [brightness()](Web-CSS-Reference-Values-filter-function-brightness--ad8fcd467f.md)
- [calc](Web-CSS-Reference-Values-calc--245cca13e0.md)
- [calc-size](Web-CSS-Reference-Values-calc-size--87d27cd3e2.md) *[experimental]*
- [circle()](Web-CSS-Reference-Values-basic-shape-circle--18f67faa54.md)
- [clamp](Web-CSS-Reference-Values-clamp--d7af24e866.md)
- [color()](Web-CSS-Reference-Values-color_value-color--0937e8fd34.md)
- [color-mix()](Web-CSS-Reference-Values-color_value-color-mix--6943b50432.md)
- [conic-gradient()](Web-CSS-Reference-Values-gradient-conic-gradient--45c4b20f8d.md)
- [contrast()](Web-CSS-Reference-Values-filter-function-contrast--eb7751eb78.md)
- [contrast-color()](Web-CSS-Reference-Values-color_value-contrast-color--b32b6c6a07.md)
- [cos](Web-CSS-Reference-Values-cos--c81a2d6e82.md)
- [counter](Web-CSS-Reference-Values-counter--8e0cf4597c.md)
- [counters](Web-CSS-Reference-Values-counters--62b8039616.md)
- [cross-fade](Web-CSS-Reference-Values-cross-fade--5da987d3ce.md)
- [cubic-bezier()](Web-CSS-Reference-Values-easing-function-cubic-bezier--51010b99ae.md)
- [device-cmyk()](Web-CSS-Reference-Values-color_value-device-cmyk--b17d23adae.md)
- [drop-shadow()](Web-CSS-Reference-Values-filter-function-drop-shadow--1ba5a91418.md)
- [dynamic-range-limit-mix](Web-CSS-Reference-Values-dynamic-range-limit-mix--7908758e8a.md) *[experimental]*
- [element](Web-CSS-Reference-Values-element--e256d932b9.md) *[experimental]*
- [ellipse()](Web-CSS-Reference-Values-basic-shape-ellipse--e27fb6878a.md)
- [env](Web-CSS-Reference-Values-env--659414c4d2.md)
- [exp](Web-CSS-Reference-Values-exp--8d9ba07c95.md)
- [fit-content()](Web-CSS-Reference-Values-fit-content--7f44424aeb.md)
- [grayscale()](https://developer.mozilla.org/en-US/docs/Web/CSS/filter-function/grayscale)
- [hsl()](Web-CSS-Reference-Values-color_value-hsl--83fe495589.md)
- [hue-rotate()](Web-CSS-Reference-Values-filter-function-hue-rotate--a69ba3224e.md)
- [hwb()](Web-CSS-Reference-Values-color_value-hwb--244577e662.md)
- [hypot](Web-CSS-Reference-Values-hypot--18a6d81c57.md)
- [if](Web-CSS-Reference-Values-if--e4f2759e8b.md) *[experimental]*
- [image()](Web-CSS-Reference-Values-image-image--1ede4ac113.md)
- [image-set()](Web-CSS-Reference-Values-image-image-set--14c423eecc.md)
- [inset()](Web-CSS-Reference-Values-basic-shape-inset--9318927819.md)
- [invert()](Web-CSS-Reference-Values-filter-function-invert--dc6a59bbc1.md)
- [lab()](Web-CSS-Reference-Values-color_value-lab--5306e7d65c.md)
- [layer()](https://developer.mozilla.org/en-US/docs/Web/CSS/@import/layer_function)
- [lch()](Web-CSS-Reference-Values-color_value-lch--d2e8f46bd9.md)
- [light-dark()](Web-CSS-Reference-Values-color_value-light-dark--51d5172439.md)
- [linear()](Web-CSS-Reference-Values-easing-function-linear--c1cd9a6cda.md)
- [linear-gradient()](Web-CSS-Reference-Values-gradient-linear-gradient--2618c5cd59.md)
- [log](Web-CSS-Reference-Values-log--cc677d6942.md)
- [matrix()](Web-CSS-Reference-Values-transform-function-matrix--409eee6451.md)
- [matrix3d()](Web-CSS-Reference-Values-transform-function-matrix3d--0b1c0f21dc.md)
- [max](Web-CSS-Reference-Values-max--d4ae5c5429.md)
- [min](Web-CSS-Reference-Values-min--9752f840bf.md)
- [minmax](Web-CSS-Reference-Values-minmax--532afaf700.md)
- [mod](Web-CSS-Reference-Values-mod--20c33b51e3.md)
- [oklab()](Web-CSS-Reference-Values-color_value-oklab--b89e3584e5.md)
- [oklch()](Web-CSS-Reference-Values-color_value-oklch--6989f29d70.md)
- [opacity()](Web-CSS-Reference-Values-filter-function-opacity--9796d6f08a.md)
- [paint()](Web-CSS-Reference-Values-image-paint--806f96f3d8.md)
- [palette-mix()](Web-CSS-Reference-Properties-font-palette-palette-mix--fd5c4d8774.md)
- [path()](Web-CSS-Reference-Values-basic-shape-path--4903cc708d.md)
- [perspective()](Web-CSS-Reference-Values-transform-function-perspective--ade523d515.md)
- [polygon()](Web-CSS-Reference-Values-basic-shape-polygon--fab363ef36.md)
- [pow](Web-CSS-Reference-Values-pow--440101e5d8.md)
- [progress](Web-CSS-Reference-Values-progress--9618337e5a.md)
- [radial-gradient()](Web-CSS-Reference-Values-gradient-radial-gradient--a004b97013.md)
- [random](Web-CSS-Reference-Values-random--1124309d31.md)
- [ray](Web-CSS-Reference-Values-ray--24dc553255.md)
- [rect()](Web-CSS-Reference-Values-basic-shape-rect--bc5fefa9fe.md)
- [rem](Web-CSS-Reference-Values-rem--e21cb9efe7.md)
- [repeat](Web-CSS-Reference-Values-repeat--02dbf3c344.md)
- [repeating-conic-gradient()](Web-CSS-Reference-Values-gradient-repeating-conic-gradient--2319197a75.md)
- [repeating-linear-gradient()](Web-CSS-Reference-Values-gradient-repeating-linear-gradient--de87d63bc7.md)
- [repeating-radial-gradient()](Web-CSS-Reference-Values-gradient-repeating-radial-gradient--fe54c7ab70.md)
- [rgb()](Web-CSS-Reference-Values-color_value-rgb--decfe8417b.md)
- [rotate()](Web-CSS-Reference-Values-transform-function-rotate--537bed9523.md)
- [rotate3d()](Web-CSS-Reference-Values-transform-function-rotate3d--3c0ff6a364.md)
- [rotateX()](Web-CSS-Reference-Values-transform-function-rotateX--8374959fdb.md)
- [rotateY()](Web-CSS-Reference-Values-transform-function-rotateY--f1f9195136.md)
- [rotateZ()](Web-CSS-Reference-Values-transform-function-rotateZ--0f49641629.md)
- [round](Web-CSS-Reference-Values-round--f2a8f9a672.md)
- [saturate()](Web-CSS-Reference-Values-filter-function-saturate--9880f6ee30.md)
- [scale()](Web-CSS-Reference-Values-transform-function-scale--4bcdc86f93.md)
- [scale3d()](Web-CSS-Reference-Values-transform-function-scale3d--ad74c56687.md)
- [scaleX()](Web-CSS-Reference-Values-transform-function-scaleX--51d609cb50.md)
- [scaleY()](Web-CSS-Reference-Values-transform-function-scaleY--d3f26224da.md)
- [scaleZ()](Web-CSS-Reference-Values-transform-function-scaleZ--42dcf087cc.md)
- [scroll()](Web-CSS-Reference-Properties-animation-timeline-scroll--98f34a3a3f.md)
- [sepia()](https://developer.mozilla.org/en-US/docs/Web/CSS/filter-function/sepia)
- [shape()](Web-CSS-Reference-Values-basic-shape-shape--b26ee20217.md)
- [sibling-count](Web-CSS-Reference-Values-sibling-count--e300b83440.md)
- [sibling-index](Web-CSS-Reference-Values-sibling-index--2845f66b82.md)
- [sign](Web-CSS-Reference-Values-sign--38521c2422.md)
- [sin](Web-CSS-Reference-Values-sin--834b32da6a.md)
- [skew()](Web-CSS-Reference-Values-transform-function-skew--e4159a09bc.md)
- [skewx()](Web-CSS-Reference-Values-transform-function-skewX--9fc678f952.md)
- [skewy()](Web-CSS-Reference-Values-transform-function-skewY--a5794f490a.md)
- [sqrt](Web-CSS-Reference-Values-sqrt--3c45dac766.md)
- [steps()](Web-CSS-Reference-Values-easing-function-steps--9f30dfb3d6.md)
- [superellipse](Web-CSS-Reference-Values-superellipse--a21315cd8a.md) *[experimental]*
- [symbols](https://developer.mozilla.org/en-US/docs/Web/CSS/symbols)
- [tan](Web-CSS-Reference-Values-tan--632120ea6e.md)
- [translate()](Web-CSS-Reference-Values-transform-function-translate--ba863e3d34.md)
- [translate3d()](Web-CSS-Reference-Values-transform-function-translate3d--2a24876425.md)
- [translateX()](Web-CSS-Reference-Values-transform-function-translateX--f30ac336ad.md)
- [translateY()](Web-CSS-Reference-Values-transform-function-translateY--6f12d0bda1.md)
- [translateZ()](Web-CSS-Reference-Values-transform-function-translateZ--7a334474ec.md)
- [type](Web-CSS-Reference-Values-type--a1da9b3e8b.md) *[experimental]*
- [url()](Web-CSS-Reference-Values-url_function--0d0626b266.md)
- [var](Web-CSS-Reference-Values-var--5d74ca948d.md)
- [view()](Web-CSS-Reference-Properties-animation-timeline-view--2c1c8584fc.md)
- [xywh()](Web-CSS-Reference-Values-basic-shape-xywh--91a48a1255.md)

## See also

- [CSS values and units](Web-CSS-Guides-Values_and_units--907911575e.md) module
- [Learn: Values and units](../learn_web_development/Learn_web_development-Core-Styling_basics-Values_and_units--e47fab427b.md)
