---
title: MDN — `background-image` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-image
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bcdb9864b01cbb2e7a4dc2980ce9cf6031d3d5822d7e35d73b7a32de9bc4325b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 573
---

# MDN — `background-image` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Backgrounds and borders](../learn_web_development/Learn_web_development-Core-Styling_basics-Backgrounds_and_borders--44e76ae51d.md) · [Perceivable](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) · [Resizing background images with background-size](Web-CSS-Guides-Backgrounds_and_borders-Resizing_background_images--3f531fda47.md) · [Using multiple backgrounds](Web-CSS-Guides-Backgrounds_and_borders-Using_multiple_backgrounds--4649c03117.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-image) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/background-image/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/background-image/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.background-image`

## Reference text

The **`background-image`** [CSS](Web-CSS--2f6ea8623d.md) property sets one or more background images on an element.

[MDN InteractiveExample — CSS Demo: background-image](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-image)

```css interactive-example-choice
background-image: url("/shared-assets/images/examples/lizard.png");
```

```css interactive-example-choice
background-image:
  url("/shared-assets/images/examples/lizard.png"),
  url("/shared-assets/images/examples/star.png");
```

```css interactive-example-choice
background-image:
  url("/shared-assets/images/examples/star.png"),
  url("/shared-assets/images/examples/lizard.png");
```

```css interactive-example-choice
background-image:
  linear-gradient(rgb(0 0 255 / 0.5), rgb(255 255 0 / 0.5)),
  url("/shared-assets/images/examples/lizard.png");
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

## Syntax

```css
/* single image */
background-image: linear-gradient(black, white);
background-image: url("cat-front.png");

/* multiple images */
background-image:
  radial-gradient(circle, transparent 45%, black 48%),
  radial-gradient(ellipse farthest-corner, #fc1c14 20%, #cf15cf 80%);

/* Global values */
background-image: inherit;
background-image: initial;
background-image: revert;
background-image: revert-layer;
background-image: unset;
```

### Values

This property is specified as the keyword `none` or as a comma-separated list of [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image) values.

- `none`
  - : Is a keyword denoting the absence of images.
- `<image>`
  - : Is an [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image) denoting the image to display.

## Description

The `background-image` property sets background images on an element.

You can define [multiple backgrounds](Web-CSS-Guides-Backgrounds_and_borders-Using_multiple_backgrounds--4649c03117.md) on an element by specifying a list of comma-separated image. The background images are drawn on stacking context layers on top of each other. The first layer specified is drawn as if it is closest to the user.

The [borders](Web-CSS-Reference-Properties-border--0cf5caaf6b.md) of the element are then drawn on top of them, and the [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) is drawn beneath them. How the images are drawn relative to the box and its borders is defined by the [background-clip](Web-CSS-Reference-Properties-background-clip--aebda4e9b7.md) and [background-origin](https://developer.mozilla.org/en-US/docs/Web/CSS/background-origin) CSS properties.

If a specified image cannot be drawn (for example, when the file denoted by the specified URI cannot be loaded), browsers handle it as they would a `none` value.

> [!NOTE]
> Even if the images are opaque and the color won't be displayed in normal circumstances, web developers should always specify a [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md). If the images cannot be loaded—for instance, when the network is down—the background color will be used as a fallback.

## Accessibility

Browsers do not provide any special information on background images to assistive technology. This is important primarily for screen readers, as a screen reader will not announce its presence and therefore convey nothing to its users. If the image contains information critical to understanding the page's overall purpose, it is better to describe it semantically in the document.

- [MDN Understanding WCAG, Guideline 1.1 explanations](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md)
- [Understanding Success Criterion 1.1.1 | W3C Understanding WCAG 2.0](https://www.w3.org/TR/UNDERSTANDING-WCAG20/text-equiv-all.html)

Additionally, it is important to ensure that the contrast ratio between the background image and the foreground text is high enough that people with low vision can read the page content.

Color contrast ratio is determined by comparing the luminance of the text and background color values. To meet [Web Content Accessibility Guidelines (WCAG)](https://www.w3.org/WAI/standards-guidelines/wcag/), a ratio of 4.5:1 is required for body text content and 3:1 for larger text such as headings. Large text is defined as 24px or larger, or [bolded](Web-CSS-Reference-Properties-font-weight--d4108eda1d.md) 18.66px or larger.

- [WebAIM: Color Contrast Checker](https://webaim.org/resources/contrastchecker/)
- [Understanding WCAG, Guideline 1.4 explanation](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md)
- [Understanding Success Criterion 1.4.3 | Understanding WCAG 2.0](https://www.w3.org/TR/UNDERSTANDING-WCAG20/visual-audio-contrast-contrast.html), W3C (2023)

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-image)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-image)

## Examples

### Layering background images

Note that the star image is partially transparent and is layered over the cat image.

#### HTML

```html
<div>
  <p class="cats-and-stars">This paragraph is full of cats<br />and stars.</p>
  <p>This paragraph is not.</p>
  <p class="cats-and-stars">Here are more cats for you.<br />Look at them!</p>
  <p>And no more.</p>
</div>
```

#### CSS

```css
p {
  font-weight: bold;
  font-size: 1.5em;
  color: white;
  text-shadow: 0.07em 0.07em 0.05em black;
  background-image: none;
  background-color: transparent;
}

div {
  background-image: url("mdn_logo_only_color.png");
}

.cats-and-stars {
  background-image: url("star-transparent.gif"), url("cat-front.png");
  background-color: transparent;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-image)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-image)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/background-image)

## See also

- [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md)
- Image-related functions:
  - [linear-gradient()](Web-CSS-Reference-Values-gradient-linear-gradient--2618c5cd59.md)
  - [radial-gradient()](Web-CSS-Reference-Values-gradient-radial-gradient--a004b97013.md)
  - [conic-gradient()](Web-CSS-Reference-Values-gradient-conic-gradient--45c4b20f8d.md)
  - [repeating-linear-gradient()](Web-CSS-Reference-Values-gradient-repeating-linear-gradient--de87d63bc7.md)
  - [repeating-radial-gradient()](Web-CSS-Reference-Values-gradient-repeating-radial-gradient--fe54c7ab70.md)
  - [repeating-conic-gradient()](Web-CSS-Reference-Values-gradient-repeating-conic-gradient--2319197a75.md)
  - [&lt;url&gt;](Web-CSS-Reference-Values-url_value--400b4d5840.md)
- [Using CSS gradients](Web-CSS-Guides-Images-Using_gradients--8aabec735f.md)
- [Implementing image sprites in CSS](Web-CSS-Guides-Images-Implementing_image_sprites--838a1ef736.md)
- [CSS images](Web-CSS-Guides-Images--ab59b643d3.md) module

- Background-related properties
  - [background-attachment](Web-CSS-Reference-Properties-background-attachment--16a2e6d152.md)
  - [background-clip](Web-CSS-Reference-Properties-background-clip--aebda4e9b7.md)
  - [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md)
  - [background-origin](https://developer.mozilla.org/en-US/docs/Web/CSS/background-origin)
  - [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md)
  - [background-repeat](Web-CSS-Reference-Properties-background-repeat--fe9c35b2d1.md)
  - [background-size](Web-CSS-Reference-Properties-background-size--f011659a8f.md)
  - [background](Web-CSS-Reference-Properties-background--4ffa7cb394.md) shorthand
- [Learn: Backgrounds and borders](../learn_web_development/Learn_web_development-Core-Styling_basics-Backgrounds_and_borders--44e76ae51d.md)
- [Using multiple backgrounds](Web-CSS-Guides-Backgrounds_and_borders-Using_multiple_backgrounds--4649c03117.md)
- [Resizing background images](Web-CSS-Guides-Backgrounds_and_borders-Resizing_background_images--3f531fda47.md)
- [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) module
