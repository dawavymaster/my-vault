---
title: MDN — Using filter effects
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Filter_effects/Using
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a838a602c1251ceb432413c3a241509217ef6bad0eb9d5ead5fca1f4ecc4cfc1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1501
---

# MDN — Using filter effects

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) · [CSS filter effects](Web-CSS-Guides-Filter_effects--8f67c27474.md) · [`backdrop-filter` CSS property](Web-CSS-Reference-Properties-backdrop-filter--d38ec977ad.md) · [`filter` CSS property](Web-CSS-Reference-Properties-filter--8043f060d3.md) · [`mask` CSS property](Web-CSS-Reference-Properties-mask--77707bece2.md) · [`mix-blend-mode` CSS property](Web-CSS-Reference-Properties-mix-blend-mode--6fb97191ca.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Filter_effects/Using) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/filter_effects/using/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/filter_effects/using/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

Have you ever hovered over a black-and-white or sepia image and the full-color image came into view instantly? Have you ever encountered a background image with a small blurred-out section that makes the text on top more legible? In the past, these manipulations required image editing software, time, and additional HTTP requests.

## Advantages of using CSS filter effects

The [Filter effects](Web-CSS-Guides-Filter_effects--8f67c27474.md) module in CSS provides properties and functions that let you apply the visual effects described above without using Photoshop or sending extra HTTP requests. The only software required is the user's browser. Moreover, unlike pre-set image effects, CSS filter effects are responsive and animatable.

The CSS filter effects module provides the [filter](Web-CSS-Reference-Properties-filter--8043f060d3.md) and [backdrop-filter](Web-CSS-Reference-Properties-backdrop-filter--d38ec977ad.md) properties that you can use to impact the rendering of text, images, backgrounds, and borders, or any element on which you apply these properties. This module also defines the [filter-function](Web-CSS-Reference-Values-filter-function--616cecbe21.md) data type that lets you add graphical effects such as blurring or color shifting. Using the filter functions, you can not only alter the appearance of an element but also reference an SVG filter using a filter that you create.

## Filter effect properties

The following two filter properties of the CSS filter effects module enable you to apply zero, one, or more graphical effects to an element:

- Using the [filter](Web-CSS-Reference-Properties-filter--8043f060d3.md) property, you can apply filter effects such as blur, drop-shadow, and sepia to an element before the element is rendered. The filters effects are applied directly on the element, including the element's contents, borders, and padding.

- Using the [backdrop-filter](Web-CSS-Reference-Properties-backdrop-filter--d38ec977ad.md) property, you can apply graphical effects to the area behind an element (the element's "backdrop"). The `backdrop-filter` property is often used to make the foreground content more legible, especially when the larger area on which the content is placed otherwise does not provide enough contrast for the content. The filter effects are applied only to the background of the element and not to the element's content.

The `filter` and `backdrop-filter` properties accept a space-separated list of filters, which are applied in the order declared.

## Filter functions

The CSS filter effects module provides 10 [filter-function](Web-CSS-Reference-Values-filter-function--616cecbe21.md) functions, as well as the ability to define an almost endless array of effects using SVG filters applied via a `url()` reference.

The following table lists the 10 filter functions, along with their value types, the minimum valid value if applicable, the largest value that creates an effect, and the initial value used for [interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md).

| Filter function                                             | Parameter type                                                     | Min value | Max effect | Default value (no effect) |
| ----------------------------------------------------------- | ------------------------------------------------------------------ | --------- | ---------- | ------------------------- |
| [blur()](Web-CSS-Reference-Values-filter-function-blur--c98ddae4aa.md)               | [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md)                                      | `0`       |            | `0`                       |
| [brightness()](Web-CSS-Reference-Values-filter-function-brightness--ad8fcd467f.md)   | [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) or [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) | `0`       |            | `1` or `100%`             |
| [contrast()](Web-CSS-Reference-Values-filter-function-contrast--eb7751eb78.md)       | [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md)                                      | `0`       |            | `1` or `100%`             |
| [drop-shadow()](Web-CSS-Reference-Values-filter-function-drop-shadow--1ba5a91418.md) | `<shadow>`                                                         |           |            | `0 0 0 currentColor`      |
| [grayscale()](https://developer.mozilla.org/en-US/docs/Web/CSS/filter-function/grayscale)     | [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) or [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) | `0`       | `100%`     | `0` or `0%`               |
| [hue-rotate()](Web-CSS-Reference-Values-filter-function-hue-rotate--a69ba3224e.md)   | [angle](Web-CSS-Reference-Values-angle--351b81e429.md)                                               |           |            | `0deg`                    |
| [invert()](Web-CSS-Reference-Values-filter-function-invert--dc6a59bbc1.md)           | [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) or [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) | `0`       | `100%`     | `0` or `0%`               |
| [opacity()](Web-CSS-Reference-Values-filter-function-opacity--9796d6f08a.md)         | [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) or [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) | `0`       | `100%`     | `1` or `100%`             |
| [saturate()](Web-CSS-Reference-Values-filter-function-saturate--9880f6ee30.md)       | [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) or [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) | `0`       |            | `100%`                    |
| [sepia()](https://developer.mozilla.org/en-US/docs/Web/CSS/filter-function/sepia)             | [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) or [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) | `0`       | `100%`     | `0%`                      |

The minimum value allowed is included for filter functions that have a minimum value. Including a value less than the minimum value for any filter function invalidates the entire property declaration, not just the offending filter function in the comma-separated list.

The maximum effect value can be exceeded. Including a value greater than the listed maximum value is valid, but it does not increase the effect over the listed maximum value. In other words, the effect on the element will look the same as when the maximum effect value is set. For example, setting `sepia(400%)` in the [sepia example](#applying_sepia_filter_effect) will produce the same effect as `sepia(100%)`, the maximum value.

The default value is a value that creates no effect. While these values create no effect, they provide the initial interpolation values and offer an example of how the value can be set. These default values provide a gauge between the minimum value allowed and the maximum effect value.

## Applying filter effects

The `filter` and `backdrop-filter` properties accept a filter function list, which may contain one or more `<filter-function>`s, the default keyword `none`, or an [SVG filter](#using_svg_filters) as a `url()` value.

### Applying sepia filter effect

If you hover over the sepia image below, you'll see the full-color image come into view instantly.

The image is set to be sepia by specifying the value of the `filter` property as the [`sepia()`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/filter-function/sepia) filter function. The filter is removed on [:hover](Web-CSS-Reference-Selectors--hover--6ff31c8f66.md) and [:focus](Web-CSS-Reference-Selectors--focus--326e3930ee.md) by setting `filter: none`.

```html
<img tabindex="0" alt="Four trans-people, circa 1912" src="activists.jpg" />
```

```css
img {
  filter: sepia(100%);
}
img:hover,
img:focus {
  filter: none;
}
```

In the [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element, [`tabindex`](../web-html/Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md) is set to `0` to enable focus without altering the tabbing order for keyboard users because `<img>` is not an interactive element.

```css hidden
img {
  max-width: 100%;
  height: 100%;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Filter_effects/Using)

### Applying filter effects to other elements

While generally applied to images, the `filter` and `backdrop-filter` properties can be applied to any element or pseudo-element.

In this example, a glow effect is added using a [`drop-shadow()`](Web-CSS-Reference-Values-filter-function-drop-shadow--1ba5a91418.md) filter with a `3px` blur and `0` offset.

```css
h1 {
  color: midnightblue;
  filter: drop-shadow(0 0 3px magenta);
}
```

```css hidden
h1 {
  font-family: sans-serif;
  font-size: 2rem;
}
```

```html hidden
<h1>Glow created with CSS filter</h1>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Filter_effects/Using)

### Applying multiple filters

While the sepia `filter` example included only a single filter function, you can set multiple filters. The `filter` and `backdrop-filter` properties accept a space-separated list of filters, which are applied in the order declared.

This example applies two filters — [`hue-rotate()`](Web-CSS-Reference-Values-filter-function-hue-rotate--a69ba3224e.md) and [`blur()`](Web-CSS-Reference-Values-filter-function-blur--c98ddae4aa.md) — via the `backdrop-filter` property. The backdrop, the area behind the [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element, has a color shift and a blur applied.

```css
.container {
  background: url("/shared-assets/images/examples/listen_to_black_women.jpg")
    no-repeat left / contain goldenrod;
}
p {
  backdrop-filter: hue-rotate(240deg) blur(5px);
  background-color: rgb(255 255 255 / 10%);
  text-shadow: 2px 2px black;
}
```

```css hidden
.container {
  padding: 3rem;
  width: 30rem;
}
p {
  padding: 0.5rem;
  color: white;
  font-size: 2rem;
  font-family: sans-serif;
}
```

```html hidden
<div class="container">
  <p>
    Text on images can be illegible and inaccessible even with a drop shadow.
  </p>
</div>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Filter_effects/Using)

### Applying repeated filters

As filters are applied in sequential order, you can use filter functions more than once. In this example, the [`drop-shadow()`](Web-CSS-Reference-Values-filter-function-drop-shadow--1ba5a91418.md) filter has been used four times, each time with a different `<shadow>` value.

```html
<img src="mandala.svg" alt="Colorful mandala" role="img" />
<img src="mandala.svg" alt="Plain mandala" role="img" />
```

```css hidden
img {
  width: 49%;
}
```

```css
img {
  filter: drop-shadow(2px 2px 0 magenta) drop-shadow(-2px -2px 0 royalblue)
    drop-shadow(2px 2px 0 lime) drop-shadow(-2px -2px 0 darkorange);
}
img + img {
  filter: none;
}
```

In the first Mandala example, four drop shadows are applied to a line-drawn SVG. The same SVG, with the filter removed with `filter: none`, is included for comparison.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Filter_effects/Using)

### Specifying filter function order

When creating filter effects, the `filter` or `backdrop-filter` property is provided a space-separated list of filters. These filter effects are applied in the order in which they appear.

In this example, both `magenta` drop shadow and `180deg` hue rotation are applied on the level-one heading. The example shows the effect when these filters are applied in different orders.

```css
h1 {
  color: midnightblue;
}
#hueFirst {
  filter: hue-rotate(180deg) drop-shadow(3px 3px magenta);
}
#shadowFirst {
  filter: drop-shadow(3px 3px magenta) hue-rotate(180deg);
}
```

```css hidden
h1 {
  font-family: sans-serif;
  font-size: 2rem;
}
```

```html hidden
<h1 id="hueFirst">Hue change happens before drop shadow.</h1>
<h1 id="shadowFirst">Drop shadow applied before hue change.</h1>
<h1>No filter effects applied.</h1>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Filter_effects/Using)

The same filters are applied to both the lines of text but in a different order. In the first line, the hue of the text is altered before the shadow is applied, so the shadow is `magenta`. In the second line, the drop shadow is added to the dark blue text, and then the hue of both the text and the shadow are altered.

No filter effect is applied to the third line to show the original effect as a comparison. So the third line stays as `midnightblue` or `#191970`. The `hue-rotate(180deg)` filter changes the text in the first two lines to `#252500`.

> [!NOTE]
> The hexadecimal rgb color `#191970` is equal to `hsl(240deg 63.5% 26.9%)`, while `#252500` is `hsl(60deg 100% 7.3%)`. The [color rotation takes place in the sRGB color space](Web-CSS-Reference-Values-color_value--d48afe8bad.md), which is why the hue has been changed as expected while not maintaining the same values for saturation and lightness.

## Using SVG filters

In addition to the 10 defined [filter-function](Web-CSS-Reference-Values-filter-function--616cecbe21.md)s, the CSS filter effects support `url()`, with the parameter being an [SVG filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter), which may be embedded in an internal or external SVG file.

A single SVG can be used to define several filters, each with an `id`:

```html
<svg role="none">
  <defs>
    <filter id="blur1">
      <feGaussianBlur stdDeviation="1" edgeMode="duplicate" />
    </filter>
    <filter id="blur3">
      <feGaussianBlur stdDeviation="3" edgeMode="duplicate" />
    </filter>
    <filter id="hue-rotate90">
      <feColorMatrix type="hueRotate" values="90" />
    </filter>
  </defs>
</svg>
```

The filter's `id` is referenced in the `url()` for both inline and external SVGs:

```css
filter: url("#blur3");
filter: url("https://example.com/svg/filters.svg#blur3");
```

### Blurring an image

Just like the [blur()](Web-CSS-Reference-Values-filter-function-blur--c98ddae4aa.md) filter function applies a Gaussian blur to the elements on which it is applied, the SVG [feGaussianBlur](../web-svg/Web-SVG-Reference-Element-feGaussianBlur--6b45b2b23b.md) filter element can also be used to blur content.

In both the cases, the blur radius value, specified as a [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) in CSS and as a pixel equivalent [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) in SVG, defines the value of the standard deviation to the Gaussian function. In other words, it defines the number of pixels on the screen that blend into each other; a larger value creates more blur.

The [`<filter>`](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter)'s [stdDeviation](../web-svg/Web-SVG-Reference-Attribute-stdDeviation--6f51b9a134.md) attribute accepts up to two values enabling creating more complex blur values. To create an equivalent blur, we include one value for `stdDeviation`:

```html hidden
<table>
  <thead>
    <tr>
      <th>CSS example</th>
      <th>SVG example</th>
      <th>Original image</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>
        <img
          class="filter"
          src="https://mdn.github.io/shared-assets/images/examples/progress-pride-flag.jpg"
          alt="Pride flag" />
      </td>
      <td>
        <img
          src="https://mdn.github.io/shared-assets/images/examples/progress-pride-flag.jpg"
          alt="Pride flag"
          class="svgFilter" />
      </td>
      <td>
        <img
          src="https://mdn.github.io/shared-assets/images/examples/progress-pride-flag.jpg"
          alt="Pride flag" />
      </td>
    </tr>
  </tbody>
</table>
```

```html
<svg role="img" aria-label="Flag">
  <filter id="blur">
    <feGaussianBlur stdDeviation="3.5" edgeMode="duplicate" />
  </filter>
  <image
    xlink:href="https://mdn.github.io/shared-assets/images/examples/progress-pride-flag.jpg"
    filter="url(#blur)" />
</svg>
```

The SVG `url()` filter value can be included as the value of the SVG [`<image>`](../web-svg/Web-SVG-Reference-Element-image--eaee3ac2cb.md) element's [`filter`](../web-svg/Web-SVG-Reference-Attribute-filter--60f9c522d5.md) attribute or as part of the value of the CSS `filter` and `backdrop-filter` properties.

```css hidden
th,
td {
  padding: 5px;
}
```

```css
.filter {
  filter: blur(3.5px);
}
.svgFilter {
  filter: url("#blur");
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Filter_effects/Using)

## See also

- [mask](Web-CSS-Reference-Properties-mask--77707bece2.md)
- [background-blend-mode](https://developer.mozilla.org/en-US/docs/Web/CSS/background-blend-mode), [mix-blend-mode](Web-CSS-Reference-Properties-mix-blend-mode--6fb97191ca.md)
- [CSS filter effects](Web-CSS-Guides-Filter_effects--8f67c27474.md)
- SVG [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter) element, SVG [filter](../web-svg/Web-SVG-Reference-Attribute-filter--60f9c522d5.md) attribute in [SVG](../web-svg/Web-SVG--08f1599d21.md)
- [Applying SVG effects to HTML content](../web-svg/Web-SVG-Guides-Applying_SVG_effects_to_HTML_content--6ad0a28377.md)
