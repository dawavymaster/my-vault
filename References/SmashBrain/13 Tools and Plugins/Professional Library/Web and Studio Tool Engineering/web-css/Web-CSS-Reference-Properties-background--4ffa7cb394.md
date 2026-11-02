---
title: MDN — `background` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 995fda9b0aaa863fc599860e4a524b598e516a6c3f84c864e030fdffe19b1f3d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 870
---

# MDN — `background` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Perceivable](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using multiple backgrounds](Web-CSS-Guides-Backgrounds_and_borders-Using_multiple_backgrounds--4649c03117.md) · [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) · [Using CSS gradients](Web-CSS-Guides-Images-Using_gradients--8aabec735f.md) · [`background-attachment` CSS property](Web-CSS-Reference-Properties-background-attachment--16a2e6d152.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/background/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/background/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-shorthand-property`
- browser-compat: `css.properties.background`

## Reference text

The **`background`** [CSS](Web-CSS--2f6ea8623d.md) [shorthand](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) property sets all background style properties at once, such as color, image, origin, size, and repeat method.

[MDN InteractiveExample — CSS Demo: background](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background)

```css interactive-example-choice
background: green;
```

```css interactive-example-choice
background: content-box radial-gradient(crimson, skyblue);
```

```css interactive-example-choice
background: no-repeat url("/shared-assets/images/examples/lizard.png");
```

```css interactive-example-choice
background: left 5% / 15% 60% repeat-x
  url("/shared-assets/images/examples/star.png");
```

```css interactive-example-choice
background:
  center / contain no-repeat
    url("/shared-assets/images/examples/firefox-logo.svg"),
  #eeeeee 35% url("/shared-assets/images/examples/lizard.png");
```

```html interactive-example
<section id="default-example">
  <div id="example-element"></div>
</section>
```

```css interactive-example
#example-element {
  min-width: 100%;
  min-height: 100%;
  padding: 10%;
}
```

## Constituent properties

This property is a shorthand for the following CSS properties:

- [background-attachment](Web-CSS-Reference-Properties-background-attachment--16a2e6d152.md)
- [background-clip](Web-CSS-Reference-Properties-background-clip--aebda4e9b7.md)
- [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md)
- [background-image](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md)
- [background-origin](https://developer.mozilla.org/en-US/docs/Web/CSS/background-origin)
- [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md)
- [background-repeat](Web-CSS-Reference-Properties-background-repeat--fe9c35b2d1.md)
- [background-size](Web-CSS-Reference-Properties-background-size--f011659a8f.md)

### Reset-only sub-properties

This property resets the following CSS properties to their initial values:

- [background-blend-mode](https://developer.mozilla.org/en-US/docs/Web/CSS/background-blend-mode)

## Syntax

```css
/* Using a <background-color> */
background: green;

/* Using a <bg-image> and <repeat-style> */
background: url("test.jpg") repeat-y;

/* Using a <visual-box> and <'background-color'> */
background: border-box red;

/* A single image, centered and scaled */
background: no-repeat center/80% url("../img/image.png");

/* Global values */
background: inherit;
background: initial;
background: revert;
background: revert-layer;
background: unset;
```

### Values

- `<attachment>`
  - : See [background-attachment](Web-CSS-Reference-Properties-background-attachment--16a2e6d152.md). Default: `scroll`.
- `<visual-box>`
  - : See [background-clip](Web-CSS-Reference-Properties-background-clip--aebda4e9b7.md) and [background-origin](https://developer.mozilla.org/en-US/docs/Web/CSS/background-origin). Default: `border-box` and `padding-box` respectively.
- `<'background-color'>`
  - : See [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md). Default: `transparent`.
- `<bg-image>`
  - : See [background-image](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md). Default: `none`.
- `<bg-position>`
  - : See [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md). Default: `0% 0%`.
- `<repeat-style>`
  - : See [background-repeat](Web-CSS-Reference-Properties-background-repeat--fe9c35b2d1.md). Default: `repeat`.
- `<bg-size>`
  - : See [background-size](Web-CSS-Reference-Properties-background-size--f011659a8f.md). Default: `auto`.

## Description

The `background` shorthand property enables you to declare all CSS background properties in a single declaration. The background lies underneath the content of an element. When you have multiple, comma-separated background values, each is a background layer that is painted on top of the previous layers.

The `background` property is specified as one or more background layers, separated by commas. Each layer may include zero, one, or two `<visual-box>` components and zero or one `<attachment>`, `<bg-image>`, `<bg-position>`, `<bg-size>`, and `<repeat-style>` components. If two `<bg-position>`, `<bg-size>`, or `<repeat-style>` components are specified, the first value is the horizontal value and the second value is the vertical value. If only a single value is set, that value is applied to both dimensions.

The `<'background-color'>` component may only be included in the last background layer specified.

Component properties not set in the `background` shorthand property value declaration are set to their default values.

### Component property order

Because some of the component properties share value types, the order of those component properties within the shorthand is important.

The `<bg-size>` value may only be included immediately after `<bg-position>`, separated with the `/` character. For example: `10px 10px / 80% 80%` means the background image is `80%` as tall and as wide as the element, and will be positioned `10px` from the top and `10px` from the left of the element's top-left corner. Within the `<bg-position>`, if both values are lengths, or one is a length and the other is `center`, the first value refers to the horizontal position and the second value refers to the vertical position.

Each background layer can include zero, one, or two [`<visual-box>`](Web-CSS-Reference-Values-box-edge--682fba4562.md) values. If only one value is included, it sets both [background-origin](https://developer.mozilla.org/en-US/docs/Web/CSS/background-origin) and [background-clip](Web-CSS-Reference-Properties-background-clip--aebda4e9b7.md). If two values are present, the first occurrence specifies the `background-origin` and the second specifies the `background-clip` value. If no `<visual-box>` values are present, the `background-origin` defaults to `padding-box` and the `background-clip` defaults to `border-box`.

While there is no order requirement for the other background properties, the following order is recommended for consistency and legibility; remember that none of the values are required:

`<bg-image> <bg-position> / <bg-size> <repeat-style> <attachment> <bg-clip> <bg-origin> <'background-color'>`

The following `background` explicitly sets all the default values in this order:

```css
background: none 0% 0% / auto auto repeat scroll border-box padding-box
  transparent;
```

The following three lines of CSS are equivalent to the above, even if the order differs:

```css
background: none;
background: transparent;
background: repeat scroll 0% 0% / auto padding-box border-box none transparent;
```

### Image painting order

If multiple comma-separated backgrounds are included, they create multiple background layers on top of one another. The first background in the list creates the top layer. If the top layer contains no transparent areas, this is the only layer that will be visible.

The last layer is the bottom layer. The background color is always included in this layer.

### Body background applied to the entire document

If the document [html](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md) `:root` element's computed `background-image` value is `none` and its `background-color` is `transparent`, the browser will transfer the `background` styles set on the [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md) element onto the `:root` and treat the `<body>` as if `background: initial` were set. In other words, the `<html>` element gets all the `background` styles set on the `<body>` element, and the `<body>` element's background properties are set to their initial values.

Because of this behavior, the specification authors recommend setting your document's background styles in your `body` style block rather than your `html` style block. However, it's important to note that using containment disables this behavior. When the [contain](Web-CSS-Reference-Properties-contain--d523e131ee.md) property is set to anything other than `none` on either the `<html>` or `<body>` element, the `background` property and any longhand components do not propagate from the `<body>` element to the root `<html>` element.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background)

## Accessibility

Browsers do not provide any special information on background images to assistive technology. This is important primarily for screen readers, as a screen reader will not announce its presence and therefore convey nothing to its users. If the image contains information critical to understanding the page's overall purpose, it is better to describe it semantically in the document.

- [MDN Understanding WCAG, Guideline 1.1 explanations](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md)
- [Understanding Success Criterion 1.1.1 | W3C Understanding WCAG 2.0](https://www.w3.org/TR/UNDERSTANDING-WCAG20/text-equiv-all.html)

## Examples

### Setting backgrounds with color keywords and images

#### HTML

```html
<p class="top-banner">
  Starry sky<br />
  Twinkle twinkle<br />
  Starry sky
</p>
<p class="warning">Here is a paragraph</p>
```

#### CSS

```css
.warning {
  background: pink;
}

.top-banner {
  background: url("star-solid.gif") #9999ff repeat-y fixed;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background)

## See also

- [box-decoration-break](Web-CSS-Reference-Properties-box-decoration-break--4af5d661c4.md)
- [Using gradients](Web-CSS-Guides-Images-Using_gradients--8aabec735f.md)
- [Using multiple backgrounds](Web-CSS-Guides-Backgrounds_and_borders-Using_multiple_backgrounds--4649c03117.md)
