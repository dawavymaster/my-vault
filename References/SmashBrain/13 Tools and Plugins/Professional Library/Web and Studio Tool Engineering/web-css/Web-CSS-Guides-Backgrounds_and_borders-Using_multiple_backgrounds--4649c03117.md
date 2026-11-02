---
title: MDN — Using multiple backgrounds
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Backgrounds_and_borders/Using_multiple_backgrounds
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: da90df442fb957b9974d5e8f8824f0faeee8a1eda0da674b402b4b4532a59c0b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 228
---

# MDN — Using multiple backgrounds

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) · [Using CSS gradients](Web-CSS-Guides-Images-Using_gradients--8aabec735f.md) · [`background` CSS property](Web-CSS-Reference-Properties-background--4ffa7cb394.md) · [`background-attachment` CSS property](Web-CSS-Reference-Properties-background-attachment--16a2e6d152.md) · [`background-clip` CSS property](Web-CSS-Reference-Properties-background-clip--aebda4e9b7.md) · [`background-color` CSS property](Web-CSS-Reference-Properties-background-color--6a508a7d92.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Backgrounds_and_borders/Using_multiple_backgrounds) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/backgrounds_and_borders/using_multiple_backgrounds/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/backgrounds_and_borders/using_multiple_backgrounds/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

You can apply **multiple backgrounds** to elements. These are layered atop one another with the first background you provide on top and the last background listed in the back. Only the last background can include a background color.

Multiple backgrounds are specified as a comma-separated list, such as `background: background1, background2, ...;`. This syntax is accepted by both the shorthand [background](Web-CSS-Reference-Properties-background--4ffa7cb394.md) property and the individual properties thereof except for [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md): [background-attachment](Web-CSS-Reference-Properties-background-attachment--16a2e6d152.md), [background-clip](Web-CSS-Reference-Properties-background-clip--aebda4e9b7.md), [background-image](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md), [background-origin](https://developer.mozilla.org/en-US/docs/Web/CSS/background-origin), [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md), [background-repeat](Web-CSS-Reference-Properties-background-repeat--fe9c35b2d1.md), [background-size](Web-CSS-Reference-Properties-background-size--f011659a8f.md).

## Example

In this example, three backgrounds are stacked: the Firefox logo, an image of bubbles, and a [linear gradient](Web-CSS-Reference-Values-gradient-linear-gradient--2618c5cd59.md):

### HTML

```html
<div class="multi-bg-example"></div>
```

### CSS

```css
.multi-bg-example {
  width: 100%;
  height: 400px;
  background-image:
    url("firefox.png"), url("bubbles.png"),
    linear-gradient(to right, rgb(30 75 115 / 100%), transparent);
  background-repeat: no-repeat, no-repeat, no-repeat;
  background-position:
    bottom right,
    left,
    right;
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Backgrounds_and_borders/Using_multiple_backgrounds)

As you can see here, the Firefox logo (listed first within [background-image](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md)) is on top, directly above the bubbles graphic, followed by the gradient (listed last) sitting underneath all previous 'images'. Each subsequent sub-property ([background-repeat](Web-CSS-Reference-Properties-background-repeat--fe9c35b2d1.md) and [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md)) applies to the corresponding backgrounds. So the first listed value for [background-repeat](Web-CSS-Reference-Properties-background-repeat--fe9c35b2d1.md) applies to the first (frontmost) background, and so forth.

## Value repetition for multiple backgrounds

When using multiple backgrounds, if a background-related property is given fewer comma-separated values than the number of background layers, the user agent repeats the list of values until there are enough values for all layers.

For example:

```css
.element {
  background-image: url("a.png"), url("b.png"), url("c.png");
  background-position: left top;
}
```

This is equivalent to:

```css
.element {
  background-position:
    left top,
    left top,
    left top;
}
```

## See also

- [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) module
- [Using CSS gradients](Web-CSS-Guides-Images-Using_gradients--8aabec735f.md)
