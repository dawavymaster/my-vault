---
title: MDN — CSS backgrounds and borders
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Backgrounds_and_borders
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5d2e056fdeb36df43398b25f42d5c6bca4f81cf6cb429f4b453cec4fd0209b31
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 576
---

# MDN — CSS backgrounds and borders

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Backgrounds and borders](../learn_web_development/Learn_web_development-Core-Styling_basics-Backgrounds_and_borders--44e76ae51d.md) · [The box model](../learn_web_development/Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md) · [Box-shadow generator](Web-CSS-Guides-Backgrounds_and_borders-Box-shadow_generator--816a0e3408.md) · [Resizing background images with background-size](Web-CSS-Guides-Backgrounds_and_borders-Resizing_background_images--3f531fda47.md) · [Scaling SVG backgrounds](Web-CSS-Guides-Backgrounds_and_borders-Scaling_SVG_backgrounds--ad12362e5d.md) · [Using multiple backgrounds](Web-CSS-Guides-Backgrounds_and_borders-Using_multiple_backgrounds--4649c03117.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Backgrounds_and_borders) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/backgrounds_and_borders/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/backgrounds_and_borders/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `['https://drafts.csswg.org/css-backgrounds/', 'https://drafts.csswg.org/css-backgrounds-4/']`

## Reference text

The **CSS backgrounds and borders** module provides properties for adding backgrounds, borders, rounded corners, and box shadows to elements.

You can add different types of border styles, including borders made of images of any image type, from raster images to CSS gradients. Borders can be square or rounded, and a different radius can be set for each corner. Elements can be rounded whether or not they have a visible border.

Box shadows include inset and outset shadow, single or multiple shadows, and solid or allowed to fade to transparent. An outer box-shadow casts a shadow as if the border-box of the element were opaque. An inner box-shadow casts a shadow as if everything outside the padding edge were opaque. The shadow can be solid or include a spread distance with the shadow color transitioning to transparent.

The properties in this module also let you define whether cells inside a [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) should have shared or separate borders.

## Backgrounds, borders, and box shadows in action

This sample of borders, backgrounds, and box shadows consists of centered background images made of linear and radial gradients. A series of box shadows make the border appear to "pop". The element on the left has a border image set. The element on the right has a rounded dotted border.

```html hidden live-sample___backgrounds
<article>
  <div></div>
  <div></div>
</article>
```

```css hidden live-sample___backgrounds
article {
  display: flex;
  gap: 10px;
}
div {
  color: #58ade3;
  height: 320px;
  width: 240px;
  padding: 20px;
  margin: 10px;
  border: dotted 15px; /* defaults to `currentColor` */
  border-radius: 100px 0;
  background-image:
    radial-gradient(
      circle,
      transparent 60%,
      currentColor 60% 70%,
      transparent 70%
    ),
    linear-gradient(45deg, currentColor, white),
    linear-gradient(transparent, transparent);
  /* the third transparent background image was added to provide space for the background color to show through */
  background-color: currentColor;
  background-position: center;
  background-size:
    60px 60px,
    120px 120px;
  background-clip: content-box, content-box, padding-box;
  box-shadow:
    inset 5px 5px 5px rgb(0 0 0 / 0.4),
    inset -5px -5px 5px rgb(0 0 0 / 0.4),
    5px 5px 5px rgb(0 0 0 / 0.4),
    -5px -5px 5px rgb(0 0 0 / 0.4);
}
div:first-of-type {
  border-radius: 0;
  border-image-source: repeating-conic-gradient(
    from 3deg at 25% 25%,
    currentColor 0 3deg,
    transparent 3deg 6deg
  );
  border-image-slice: 30;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Backgrounds_and_borders)

The background images are defined with [background-image](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md). The images are centered with [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md). Different values of the [background-clip](Web-CSS-Reference-Properties-background-clip--aebda4e9b7.md) property for the multiple background images are used to make the background images stay within the content box. The background color gets clipped to the padding box preventing the background from appearing through the transparent sections for the [border-image](Web-CSS-Reference-Properties-border-image--3ca1c6146d.md) and the [dotted](Web-CSS-Reference-Properties-border-style--d125c3721e.md) [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md). The rounded corners in the element on the right are created using the [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) property. A single [box-shadow](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md) declaration is used to set all the shadows, both inset and outset.

## Reference

### Properties

- [background-attachment](Web-CSS-Reference-Properties-background-attachment--16a2e6d152.md)
- [background-clip](Web-CSS-Reference-Properties-background-clip--aebda4e9b7.md)
- [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md)
- [background-image](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md)
- [background-origin](https://developer.mozilla.org/en-US/docs/Web/CSS/background-origin)
- [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md)
- [background-repeat-x](Web-CSS-Reference-Properties-background-repeat-x--37b85522dc.md)
- [background-repeat-y](Web-CSS-Reference-Properties-background-repeat-y--dd20b66ad5.md)
- [background-repeat](Web-CSS-Reference-Properties-background-repeat--fe9c35b2d1.md) shorthand
- [background-size](Web-CSS-Reference-Properties-background-size--f011659a8f.md)
- [background](Web-CSS-Reference-Properties-background--4ffa7cb394.md) shorthand
- [background-position-x](Web-CSS-Reference-Properties-background-position-x--ecde65847d.md)
- [background-position-y](Web-CSS-Reference-Properties-background-position-y--6955cf139f.md)
- [border-bottom-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-color)
- [border-bottom-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-style)
- [border-bottom-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-width)
- [border-bottom](Web-CSS-Reference-Properties-border-bottom--8b6f848171.md) shorthand
- [border-left-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-left-color)
- [border-left-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-left-style)
- [border-left-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-left-width)
- [border-left](Web-CSS-Reference-Properties-border-left--440e8723b7.md) shorthand
- [border-right-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-right-color)
- [border-right-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-right-style)
- [border-right-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-right-width)
- [border-right](Web-CSS-Reference-Properties-border-right--4eb87e0ae5.md) shorthand
- [border-top-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-color)
- [border-top-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-style)
- [border-top-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-width)
- [border-top](Web-CSS-Reference-Properties-border-top--07fd6388c7.md) shorthand
- [border-color](Web-CSS-Reference-Properties-border-color--f1fc4640ec.md) shorthand
- [border-style](Web-CSS-Reference-Properties-border-style--d125c3721e.md) shorthand
- [border-width](Web-CSS-Reference-Properties-border-width--de7e6a6114.md) shorthand
- [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md) shorthand
- [border-bottom-left-radius](Web-CSS-Reference-Properties-border-bottom-left-radius--8e3705b096.md)
- [border-bottom-right-radius](Web-CSS-Reference-Properties-border-bottom-right-radius--18b867f083.md)
- [border-top-left-radius](Web-CSS-Reference-Properties-border-top-left-radius--83168e1540.md)
- [border-top-right-radius](Web-CSS-Reference-Properties-border-top-right-radius--6deb0ec616.md)
- [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) shorthand
- [border-image-outset](Web-CSS-Reference-Properties-border-image-outset--f90ba8993d.md)
- [border-image-repeat](Web-CSS-Reference-Properties-border-image-repeat--477e488f17.md)
- [border-image-slice](Web-CSS-Reference-Properties-border-image-slice--81ab40657b.md)
- [border-image-source](https://developer.mozilla.org/en-US/docs/Web/CSS/border-image-source)
- [border-image-width](Web-CSS-Reference-Properties-border-image-width--53b9629073.md)
- [border-image](Web-CSS-Reference-Properties-border-image--3ca1c6146d.md) shorthand
- [box-shadow](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md)

The CSS backgrounds module level 4 also introduces the `background-position-block`, `background-position-inline`, `background-repeat-block`, `background-repeat-inline`, and `background-tbd` properties. Currently, no browsers support these features.

### Data types

- [line-style](Web-CSS-Reference-Values-line-style--96012eb5b5.md) enumerated type

## Guides

- [Using multiple backgrounds](Web-CSS-Guides-Backgrounds_and_borders-Using_multiple_backgrounds--4649c03117.md)
  - : Setting one or more backgrounds on an element.
- [Resizing background images](Web-CSS-Guides-Backgrounds_and_borders-Resizing_background_images--3f531fda47.md)
  - : Changing the size and repeating behavior of background images.
- [Scaling SVG backgrounds](Web-CSS-Guides-Backgrounds_and_borders-Scaling_SVG_backgrounds--ad12362e5d.md)
  - : How SVG aspect ratio, SVG dimension values, and the CSS `background-size` property impact the scaling of SVG background images.
- [Using CSS gradients](Web-CSS-Guides-Images-Using_gradients--8aabec735f.md)
  - : Creating CSS gradients and using them as background images.
- [Learn CSS: background and borders](../learn_web_development/Learn_web_development-Core-Styling_basics-Backgrounds_and_borders--44e76ae51d.md)
  - : Learn how to implement decorative images using CSS background images.
- [Learn CSS: the box model](../learn_web_development/Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md)
  - : Learn how borders and other box model properties impact the CSS box model.

## Related concepts

- [border-block-end-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-end-color)
- [border-block-start-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-start-color)
- [border-inline-end-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-end-color)
- [border-inline-start-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-start-color)
- [border-block-end-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-end-style)
- [border-block-start-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-start-style)
- [border-inline-end-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-end-style)
- [border-inline-start-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-start-style)
- [border-block-end-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-end-width)
- [border-block-start-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-start-width)
- [border-inline-end-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-end-width)
- [border-inline-start-width](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-start-width)
- [border-start-start-radius](Web-CSS-Reference-Properties-border-start-start-radius--6192fd642b.md)
- [border-start-end-radius](Web-CSS-Reference-Properties-border-start-end-radius--e68256a948.md)
- [border-end-start-radius](Web-CSS-Reference-Properties-border-end-start-radius--41bbb667d2.md)
- [border-end-end-radius](Web-CSS-Reference-Properties-border-end-end-radius--f1375da742.md)
- [box-sizing](Web-CSS-Reference-Properties-box-sizing--c355f25fa3.md)
- [box-decoration-break](Web-CSS-Reference-Properties-box-decoration-break--4af5d661c4.md)
- [text-shadow](Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md)
- [&lt;url&gt;](Web-CSS-Reference-Values-url_value--400b4d5840.md) data type
- [url](https://developer.mozilla.org/en-US/docs/Web/CSS/url) data type
- [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image) data type
- [position](Web-CSS-Reference-Properties-position--eb23718820.md) data type
- [`currentColor`](Web-CSS-Reference-Values-color_value--d48afe8bad.md) keyword

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Backgrounds_and_borders)

## See also

- [filter](Web-CSS-Reference-Properties-filter--8043f060d3.md)
- [backdrop-filter](Web-CSS-Reference-Properties-backdrop-filter--d38ec977ad.md)
- [`drop-shadow()`](Web-CSS-Reference-Values-filter-function-drop-shadow--1ba5a91418.md) filter function
- [Applying color to HTML elements using CSS](Web-CSS-Guides-Colors-Applying_color--16154875a8.md)
- Tools:
  - [Border-image generator](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Backgrounds_and_borders/Border-image_generator)
  - [Border-radius generator](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Backgrounds_and_borders/Border-radius_generator)
  - [Box-shadow generator](Web-CSS-Guides-Backgrounds_and_borders-Box-shadow_generator--816a0e3408.md)
