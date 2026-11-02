---
title: MDN — Box-shadow generator
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Backgrounds_and_borders/Box-shadow_generator
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b7ccb6c953df63dfce3140f250bdc6e0f47dca8514b5e40581dfaf000f5f0724
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 337
---

# MDN — Box-shadow generator

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) · [`border` CSS property](Web-CSS-Reference-Properties-border--0cf5caaf6b.md) · [`box-shadow` CSS property](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md) · [`height` CSS property](Web-CSS-Reference-Properties-height--40f535d07f.md) · [`left` CSS property](Web-CSS-Reference-Properties-left--07d3f9e195.md) · [`top` CSS property](Web-CSS-Reference-Properties-top--7c0d87a01f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Backgrounds_and_borders/Box-shadow_generator) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/backgrounds_and_borders/box-shadow_generator/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/backgrounds_and_borders/box-shadow_generator/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

This tool lets you construct CSS [box-shadow](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md) effects, to add box shadow effects to your CSS objects.

[Interactive GitHub sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Backgrounds_and_borders/Box-shadow_generator)

The box-shadow generator enables you to add one or more box shadows to an element.

On opening the tool, you'll find a rectangle in the top-right section of the tool. That's the element you're going to be applying shadows to. When this element is selected (as it is, when you first load the page) you can apply some basic styling to it:

- Set the element's [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) using the color picker tool.
- Give the element a [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md) using the "border" checkbox.
- Use the sliders to set the element's [top](Web-CSS-Reference-Properties-top--7c0d87a01f.md), [left](Web-CSS-Reference-Properties-left--07d3f9e195.md), [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md), and [height](Web-CSS-Reference-Properties-height--40f535d07f.md) properties.

To add a box shadow, click the "+" button at the top-left. This adds a shadow, and lists it in the column on the left. Now you can set the values of the new shadow:

- Set the shadow's [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) using the color picker tool.
- Set the shadow to be inset using the "inset" checkbox.
- Use the sliders to set the element's position, blur, and spread.

To add another shadow, click "+" again. Now any values you set will apply to this new shadow. Change the order in which these two shadows are applied using the ↑ and ↓ buttons at the top-left. Select the first shadow again by clicking it in column on the left. To update the element's own styles, select it by clicking the button labeled "element" along the top.

You can add [::before](Web-CSS-Reference-Selectors--before--6ca277e890.md) and [::after](Web-CSS-Reference-Selectors--after--632edf527e.md) pseudo-elements to the element, and give them box shadows as well. To switch between the element and its pseudo-elements, use the buttons along the top labeled "element", "::before", and "::after".

The box at the bottom-right contains the CSS for the element and any `::before` or `::after` pseudo-elements.

## See also

- Other tools:
  - [Border-image generator](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Backgrounds_and_borders/Border-image_generator)
  - [Border-radius generator](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Backgrounds_and_borders/Border-radius_generator)
- [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) module
