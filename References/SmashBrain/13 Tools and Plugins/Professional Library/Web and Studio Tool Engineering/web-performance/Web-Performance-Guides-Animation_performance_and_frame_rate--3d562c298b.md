---
title: MDN — Animation performance and frame rate
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/Animation_performance_and_frame_rate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7436e59e38bea49965ae2c842699f62616933501e3c3707a167933d3a7d50ebc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 676
---

# MDN — Animation performance and frame rate

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGAnimationElement](../web-api/Web-API-SVGAnimationElement--167c4c221b.md) · [WebGL: 2D and 3D graphics for the web](../web-api/Web-API-WebGL_API--9deccaa3de.md) · [Window: requestAnimationFrame() method](../web-api/Web-API-Window-requestAnimationFrame--4318688d87.md) · [Using CSS animations](../web-css/Web-CSS-Guides-Animations-Using--529aa3a3f6.md) · [`@keyframes` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) · [`animation` CSS property](../web-css/Web-CSS-Reference-Properties-animation--7e44d06d6b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/Animation_performance_and_frame_rate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/performance/guides/animation_performance_and_frame_rate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/performance/guides/animation_performance_and_frame_rate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

Animation on the web can be done via [SVG](../web-api/Web-API-SVGAnimationElement--167c4c221b.md), [JavaScript](../web-api/Web-API-Window-requestAnimationFrame--4318688d87.md), including [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) and [WebGL](../web-api/Web-API-WebGL_API--9deccaa3de.md), CSS [animation](../web-css/Web-CSS-Reference-Properties-animation--7e44d06d6b.md), [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md), animated GIFs and even animated PNGs and other image types. The performance cost of animating a CSS property can vary from one property to another, and animating expensive CSS properties can result in [jank](https://developer.mozilla.org/en-US/docs/Glossary/jank) as the browser struggles to hit a smooth [frame rate](https://developer.mozilla.org/en-US/docs/Glossary/FPS).

For animated media, such as video and animated GIFs, the main performance concern is file size - downloading the file fast enough to not negatively impact performance is the greatest issue. Code based animations, be it CSS, SVG, \<canvas>, WebGL or other JavaScript animations, can cause performance issues even if the bandwidth footprint is small. These animations can consume CPU and/or cause jank.

Users expect all interface interactions to be smooth and all user interfaces to be responsive. Animation can help make a site feel faster and responsive, but animations can also make a site feel slower and janky if not done correctly. Responsive user interfaces have a frame rate of 60 frames per second (fps). While it is not always possible to maintain 60fps, it is important to maintain a high and steady frame rate for all animations.

With [CSS animations](../web-css/Web-CSS-Guides-Animations-Using--529aa3a3f6.md) you specify a number of [keyframes](../web-css/Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md), each of which uses CSS to define the appearance of the element at a particular stage of the animation. The browser creates the animation as a transition from each keyframe to the next.

Compared with animating elements using JavaScript, CSS animations can be easier to create. They can also give better performance, as they give the browser more control over when to render frames, and to drop frames if necessary.

However, the performance cost of modifying a CSS property can vary from one property to another. It's commonly accepted that 60 frames per second is the rate at which animations will appear smooth. For a rate of 60 frames per second, the browser has 16.7 milliseconds to execute scripts, recalculate styles and layout if needed, and repaint the area being updated. Slow scripts and animating expensive CSS properties can result in [jank](https://developer.mozilla.org/en-US/docs/Glossary/Jank) as the browser struggles to hit a smooth frame rate.

## The rendering waterfall

The process a browser uses to paint changes to a page when an element is animating CSS properties can be described as a waterfall consisting of the following steps:

[Source image: Flowchart of the CSS rendering waterfall. In order, the steps are recalculate style, layout, and paint.](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/Animation_performance_and_frame_rate/css-rendering-waterfall.png)

1. **Recalculate Style**: when a property for an element changes, the browser must recalculate computed styles.
2. **Layout**: next, the browser uses the computed styles to figure out the position and geometry for the elements. This operation is labeled "layout" but is also sometimes called "reflow".
3. **Paint**: finally, the browser needs to repaint the elements to the screen. One last step is not shown in this sequence: the page may be split into layers, which are painted independently and then combined in a process called "Composition".

This sequence needs to fit into a single frame, since the screen isn't updated until it is complete.

## CSS property cost

In the context of the rendering waterfall, some properties are more expensive than others:

- Properties that affect an element's **geometry** or **position** trigger a:
  - style recalculation
  - layout
  - repaint

  For example: [left](../web-css/Web-CSS-Reference-Properties-left--07d3f9e195.md), [max-width](../web-css/Web-CSS-Reference-Properties-max-width--b49537626f.md), [border-width](../web-css/Web-CSS-Reference-Properties-border-width--de7e6a6114.md), [margin-left](../web-css/Web-CSS-Reference-Properties-margin-left--7f340a3fd2.md), [font-size](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md)

- Properties that do _not_ affect geometry or position and are _not rendered_ in their own layer, do _not_ trigger a layout. They do trigger a:
  - style recalculation
  - repaint

  For example: [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color)

- Properties that _are rendered_ in their **own layer** don't even trigger a repaint, because the update is handled in **composition**. These do trigger:
  - style recalculation

  For example: [transform](../web-css/Web-CSS-Reference-Properties-transform--5b65cb0acf.md), [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity)

## Developer tools

Most web browsers include tools to provide insight into the work the browser is doing when it animates elements of a page. Using these tools you can measure an application's animation frame rate, and diagnose performance bottlenecks if any are found.

- [Chrome performance tools](https://developer.chrome.com/docs/devtools/#performance)
- [Firefox performance tools](https://firefox-source-docs.mozilla.org/devtools-user/performance/)
