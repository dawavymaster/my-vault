---
title: MDN — Using fonts in SVG
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Using_fonts
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c0773d980a9630a75fab5694d4cf84c65bd66198f9ae7ca35e35dbc8477cd672
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 199
---

# MDN — Using fonts in SVG

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`@font-face` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--font-face--05d0f97d61.md) · [<style>](Web-SVG-Reference-Element-style--eb96a12ac9.md) · [<text>](Web-SVG-Reference-Element-text--d3ea856586.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Using_fonts) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/tutorials/svg_from_scratch/using_fonts/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/tutorials/svg_from_scratch/using_fonts/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `tutorial-chapter`

## Reference text

[MDN PreviousNext — Web/SVG/Tutorials/SVG_from_scratch/Filter_effects](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Using_fonts)

SVG supports multiple ways to specify fonts for [text](Web-SVG-Reference-Element-text--d3ea856586.md) elements.
The recommended modern approach is to use CSS, in much the same way as you would style fonts in HTML.

## Apply and style a font using CSS

The code below shows how you might style the given `<text>` element with a particular font using CSS: in this case the system font "Courier New".
Note that the CSS here is nested within an SVG [style](Web-SVG-Reference-Element-style--eb96a12ac9.md) element, but could also be applied in the including HTML.

```html
<svg>
  <style>
    text {
      /* Specify the system or custom font to use */
      font-family: "Courier New", monospace;

      /* Add other styling */
      font-size: 24px;
      font-weight: bold;
      font-style: italic;
    }
  </style>
  <text x="10" y="20">Some text</text>
</svg>
```

This renders as shown below:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Using_fonts)

## Using web fonts with `@font-face`

The previous section uses CSS to apply a system font, but you can apply a web font specified using the [@font-face](../web-css/Web-CSS-Reference-At-rules--font-face--05d0f97d61.md) at-rule in exactly same way.

The example demonstrates how, first defining and then using a font family named "FiraSans":

```html
<svg
  viewBox="0 0 400 50"
  width="350"
  height="50"
  xmlns="http://www.w3.org/2000/svg">
  <style>
    /* Define the font family using web fonts */
    @font-face {
      font-family: "FiraSans";
      src:
        url("https://mdn.github.io/shared-assets/fonts/FiraSans-Italic.woff2")
          format("woff2"),
        url("https://mdn.github.io/shared-assets/fonts/FiraSans-Bold.woff2")
          format("woff2");
    }

    /* Style the text */
    text {
      /* Specify the system or custom font to use */
      font-family: "FiraSans", sans-serif;

      /* Add other styling */
      font-size: 24px;
      font-weight: bold;
      font-style: italic;
    }
  </style>
  <text x="10" y="20">Text styled with custom font</text>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Using_fonts)

## Referencing a style in the text element

You can also directly reference a style within a [text](Web-SVG-Reference-Element-text--d3ea856586.md) element using the [font-family](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/font-family) attribute.
This code shows how we might apply the custom "My Font" to the `<text>` element.

```svg
<svg>
  <text font-family="My Font" x="10" y="20">Text using "My Font" font</text>
</svg>
```

Note that this is similar to applying style to an HTML element.
While there are cases where it can be useful, generally it is better to use CSS and CSS selectors.

[MDN PreviousNext — Web/SVG/Tutorials/SVG_from_scratch/Filter_effects](https://developer.mozilla.org/en-US/docs/Web/SVG/Tutorials/SVG_from_scratch/Using_fonts)
