---
title: MDN — CSS compositing and blending
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Compositing_and_blending
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e922b28dd4624034f19adfb8b6d97dbad54c408993fbc809e27a5397c365e5c5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 272
---

# MDN — CSS compositing and blending

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS filter effects](Web-CSS-Guides-Filter_effects--8f67c27474.md) · [Stacking context](Web-CSS-Guides-Positioned_layout-Stacking_context--16209137e3.md) · [`backdrop-filter` CSS property](Web-CSS-Reference-Properties-backdrop-filter--d38ec977ad.md) · [`background-color` CSS property](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) · [`background-image` CSS property](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md) · [`filter` CSS property](Web-CSS-Reference-Properties-filter--8043f060d3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Compositing_and_blending) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/compositing_and_blending/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/compositing_and_blending/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/compositing-1/`

## Reference text

The **CSS compositing and blending** module defines how an element's background layers can be blended together, how an element can be blended with its container, and whether the element must create a new [stacking context](Web-CSS-Guides-Positioned_layout-Stacking_context--16209137e3.md).

The properties in this CSS module can be used to define the blending mode that should be used, if any, to blend an element's background images and colors into a single background image. This module provides 16 blending modes. You can also define how an element's borders, background, and content, including text, emojis, and images, should be blended with the background of its container.

## Compositing and blending in action

In this example, each box has a border, two striped background images, and a solid color background. The common background for all the boxes contains a pattern of circles. The three boxes in the second row are set to blend with the background of the container.

```html hidden live-sample___compositing
<section>
  <div><span>Normal, with no blending</span></div>
  <div><span>Multiplies colors</span></div>
  <div><span>Multiplies based on background color</span></div>
  <div>Normal, with no blending</div>
  <div>Multiplies colors</div>
  <div>Multiplies based on background color</div>
</section>
```

```css hidden live-sample___compositing
/* Creates a div with two offset striped background images and a background color. */
div {
  width: 200px;
  height: 200px;
  background-image:
    repeating-linear-gradient(45deg, red 0 15px, pink 15px 30px),
    repeating-linear-gradient(-45deg, blue 0 15px, lightblue 15px 30px);
  background-size: 150px 150px;
  background-repeat: no-repeat;
  background-position:
    top left,
    bottom right;
  background-color: palegoldenrod;
  text-align: center;
  padding-top: 150px;
  font-family: sans-serif;
  box-sizing: border-box;
  border: 5px solid black;
}
div:nth-of-type(3n + 1) {
  background-blend-mode: normal;
}
div:nth-of-type(3n + 2) {
  background-blend-mode: multiply;
}
div:nth-of-type(3n + 3) {
  background-blend-mode: overlay;
}
div:nth-of-type(n + 4) {
  mix-blend-mode: difference;
}
/* Put a pink background with transparent round holes that covers the 
  entire element, and lay the examples in two rows with three columns each */
section {
  padding: 0.75em;
  background: radial-gradient(
    circle,
    transparent 0 20px,
    rgb(255 200 200) 20px
  );
  background-size: 60px 60px;
  background-position: center;
  display: inline-grid;
  grid-template-columns: 1fr 1fr 1fr;
  gap: 1em;
}
/* Make some of the text more legible */
span {
  background-color: #ffffff99;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Compositing_and_blending)

Notice how the background, border, and the content are all impacted as a result of the blending.
Click "Play" in the example above to see or edit the code for the animation in the MDN Playground.

## Reference

### Properties

- [background-blend-mode](https://developer.mozilla.org/en-US/docs/Web/CSS/background-blend-mode)
- [isolation](https://developer.mozilla.org/en-US/docs/Web/CSS/isolation)
- [mix-blend-mode](Web-CSS-Reference-Properties-mix-blend-mode--6fb97191ca.md)

## Related concepts

- [blend-mode](Web-CSS-Reference-Values-blend-mode--9efaac4242.md) data type
- [backdrop-filter](Web-CSS-Reference-Properties-backdrop-filter--d38ec977ad.md) CSS property
- [filter](Web-CSS-Reference-Properties-filter--8043f060d3.md) CSS property
- [mask-composite](Web-CSS-Reference-Properties-mask-composite--040565f2fa.md) CSS property
- [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) CSS property
- [background-image](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md) CSS property
- [stacking context](https://developer.mozilla.org/en-US/docs/Glossary/stacking%20context) glossary term
- [feBlend](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feBlend) SVG filter primitive
- [feComposite](../web-svg/Web-SVG-Reference-Element-feComposite--dadac4b47f.md) SVG filter primitive

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Compositing_and_blending)

## See also

- Properties in the [CSS filter effects](Web-CSS-Guides-Filter_effects--8f67c27474.md) module enable applying filters effects, such as blurring and changing color intensity, to images, backgrounds, and borders.
- [Compositing And Blending In CSS](https://www.sarasoueidan.com/blog/compositing-and-blending-in-css/) (2015)
- [Editing Images in CSS: Blend Modes](https://webdesign.tutsplus.com/editing-images-in-css-blend-modes--cms-26058t) (2022)
- [web.dev: blend modes](https://web.dev/learn/css/blend-modes) (2021)
