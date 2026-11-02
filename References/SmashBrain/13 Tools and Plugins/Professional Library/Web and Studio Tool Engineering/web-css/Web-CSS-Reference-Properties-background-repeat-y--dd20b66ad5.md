---
title: MDN — `background-repeat-y` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-repeat-y
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 849f348370bff26531fea79febfb404bec0606402326e82ecb1f556902e29ae8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 631
upstream_status:
- experimental
---

# MDN — `background-repeat-y` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using multiple backgrounds](Web-CSS-Guides-Backgrounds_and_borders-Using_multiple_backgrounds--4649c03117.md) · [Understanding and setting aspect ratios](Web-CSS-Guides-Box_sizing-Aspect_ratios--ca21c10485.md) · [`background` CSS property](Web-CSS-Reference-Properties-background--4ffa7cb394.md) · [`background-attachment` CSS property](Web-CSS-Reference-Properties-background-attachment--16a2e6d152.md) · [`background-clip` CSS property](Web-CSS-Reference-Properties-background-clip--aebda4e9b7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-repeat-y) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/background-repeat-y/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/background-repeat-y/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.background-repeat-y`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-repeat-y)

The **`background-repeat-y`** [CSS](Web-CSS--2f6ea8623d.md) property sets how background images are repeated, or not, along the vertical axis.

The [background-repeat-x](Web-CSS-Reference-Properties-background-repeat-x--37b85522dc.md) and `background-repeat-y` properties can also be set using the [background-repeat](Web-CSS-Reference-Properties-background-repeat--fe9c35b2d1.md) or [background](Web-CSS-Reference-Properties-background--4ffa7cb394.md) shorthand properties.

[MDN InteractiveExample — CSS Demo: background-repeat-y](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-repeat-y)

```css interactive-example-choice
background-repeat-y: repeat;
```

```css interactive-example-choice
background-repeat-y: space;
```

```css interactive-example-choice
background-repeat-y: round;
```

```css interactive-example-choice
background-repeat-y: no-repeat;
```

```html interactive-example
<section id="default-example">
  <div id="example-element"></div>
</section>
```

```css interactive-example
#example-element {
  background: #cccccc url("/shared-assets/images/examples/moon.jpg") center /
    120px;
  min-width: 100%;
  min-height: 100%;
}
```

## Syntax

```css
/* Keyword values */
background-repeat-y: repeat;
background-repeat-y: space;
background-repeat-y: round;
background-repeat-y: no-repeat;

/* Global values */
background-repeat-y: inherit;
background-repeat-y: initial;
background-repeat-y: revert;
background-repeat-y: revert-layer;
background-repeat-y: unset;
```

The `background-repeat-y` property is specified as one or more values, separated by commas.

## Values

- `repeat`
  - : The default value. The image is repeated as many times as needed to cover the entire height of the background image painting area. The edge image is clipped if multiple images do not fit exactly into the background height.

- `no-repeat`
  - : The image is not repeated. The position of the non-repeated background image is defined by the [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md) CSS property.

- `space`
  - : The image is repeated as much as possible without clipping. The first and last images are pinned to the top and bottom of the element, and the whitespace is distributed evenly between the images. The [background-position-y](Web-CSS-Reference-Properties-background-position-y--6955cf139f.md) property is ignored unless one or more images can be displayed without clipping. If the image is taller than the element, it is clipped, as there isn't enough room to display it.

- `round`
  - : The image is repeated vertically. As the available space increases in size, the repeated images will stretch (leaving no gaps) until there is room for another one to be added. If multiple images don't fit the background exactly, they are rescaled to fit.

## Description

The `background-repeat-y` property accepts a comma-separated list of [`<repetition>`](#values) keyterms, which define how background image(s) should repeat vertically, or not repeat at all.

The default value is `repeat`. With this value, the background image repeats vertically, covering the entire height of the background paint area, with edge images being clipped to the size of the element. Whether the top, bottom, or both edges are clipped depends on the value of the corresponding [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md) value. How many times images are repeated and how much the images on the edges are clipped depends on the size of the background painting area and height value of the corresponding [background-size](Web-CSS-Reference-Properties-background-size--f011659a8f.md) property.

The repeating images can be evenly spaced apart, ensuring the repeated images aren't clipped in the vertical direction. With the `space` value, if the height of the background paint area is not a multiple of the image's height or does not otherwise have a size that is a multiple of the background size in along the y-axis, there will be areas not covered by the background image.

Alternatively, the repeated background image can be stretched to cover the entire height of the background area without clipping. With `round`, if the height of the background paint area is not a multiple of the height of the background image, the repeated image is stretched to fill all the available space until there is room to add an additional repeated image.

For example, given a background image that is 100px x 100px and a background paint area that is 1099px tall, the image will be repeated 10 times in the vertical direction with each image stretched to be 109.9px tall, possibly altering the image's [aspect ratio](https://developer.mozilla.org/en-US/docs/Glossary/aspect%20ratio) and distorting it. If the height of the paint area increases by 1px, becoming 1100px tall, an 11th image will fit vertically, with each image will be painted at 100px tall, no longer being stretched in the vertical direction.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-repeat-y)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-repeat-y)

## Examples

### Setting background-repeat-y

#### HTML

```html
<ol>
  <li>
    no-repeat
    <div class="one"></div>
  </li>
  <li>
    repeat
    <div class="two"></div>
  </li>
  <li>
    space
    <div class="three"></div>
  </li>
  <li>
    round
    <div class="four"></div>
  </li>
</ol>
```

#### CSS

```css
ol,
li {
  margin: 0;
  padding: 0;
}
li {
  margin-bottom: 12px;
}
div {
  background-image: url("star-solid.gif");
  width: 160px;
  height: 70px;
}

/* Background repeats */
.one {
  background-repeat-y: no-repeat;
}
.two {
  background-repeat-y: repeat;
}
.three {
  background-repeat-y: space;
}
.four {
  background-repeat-y: round;
}
```

```css hidden
@layer no-support {
  @supports not (background-repeat-y: repeat) {
    body::before {
      content: "Your browser doesn't support the `background-repeat-y` property.";
      background-color: wheat;
      display: block;
      text-align: center;
      padding: 1rem 0;
    }
  }
}
```

#### Result

In this example, each list item is matched with a different value of `background-repeat-y`.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-repeat-y)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-repeat-y)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-repeat-y)

## See also

- [background-repeat-x](Web-CSS-Reference-Properties-background-repeat-x--37b85522dc.md) and the [background-repeat](Web-CSS-Reference-Properties-background-repeat--fe9c35b2d1.md) shorthand.
- [background](Web-CSS-Reference-Properties-background--4ffa7cb394.md) shorthand components: [background-attachment](Web-CSS-Reference-Properties-background-attachment--16a2e6d152.md), [background-clip](Web-CSS-Reference-Properties-background-clip--aebda4e9b7.md), [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md), [background-image](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md), [background-origin](https://developer.mozilla.org/en-US/docs/Web/CSS/background-origin), [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md) ([background-position-x](Web-CSS-Reference-Properties-background-position-x--ecde65847d.md) and [background-position-y](Web-CSS-Reference-Properties-background-position-y--6955cf139f.md)), and [background-size](Web-CSS-Reference-Properties-background-size--f011659a8f.md)
- [Using multiple backgrounds](Web-CSS-Guides-Backgrounds_and_borders-Using_multiple_backgrounds--4649c03117.md)
- [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders-Using_multiple_backgrounds--4649c03117.md) module
- [Understanding aspect ratios](Web-CSS-Guides-Box_sizing-Aspect_ratios--ca21c10485.md)
