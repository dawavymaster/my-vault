---
title: MDN — CSS motion path
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Motion_path
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 483c77dfa2f24bd30db92d6b9002893a89c0553f4e888174c67eb4a3f532191d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 413
---

# MDN — CSS motion path

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) · [Using CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md) · [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) · [CSS masking](Web-CSS-Guides-Masking--230fb34606.md) · [CSS shapes](Web-CSS-Guides-Shapes--b96986f24d.md) · [CSS transforms](Web-CSS-Guides-Transforms--03ddaefe3c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Motion_path) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/motion_path/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/motion_path/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/motion-1/`

## Reference text

The **CSS motion path** module allows authors to animate any graphical object along a custom path.

The [CSS transforms](Web-CSS-Guides-Transforms--03ddaefe3c.md) module provides features that enable boxes to be repositioned, rotated, scaled, and skewed relative to its laid out position, without disrupting the layout of any other elements on the page. These transforms can be animated and transitioned, but only in relatively basic ways.

The features of the CSS motion path module provide offset transforms: transforms that align a point on an element to an offset distance along an offset path, optionally rotating the transformed element to follow the path direction. This module enables powerful transform possibilities, for example:

- Positioning using polar coordinates rather than limiting transformation to the standard rectangular [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md) coordinates.
- Animating an element along a defined path.

CSS motion paths allow the definition of complex 2D spatial transitions by leveraging [CSS shape functions](Web-CSS-Reference-Values-Functions--3a99218b28.md).

For example, you can define a specific path of any shape you want with the [offset-path](Web-CSS-Reference-Properties-offset-path--b984c67869.md) property. You can then animate an element to move along that path by animating the [offset-distance](https://developer.mozilla.org/en-US/docs/Web/CSS/offset-distance) property, and rotate it at any point with the [offset-rotate](https://developer.mozilla.org/en-US/docs/Web/CSS/offset-rotate) property.

## Motion paths in action

```html hidden
<div id="heart">
  <div id="motion-demo"></div>
</div>
```

```css hidden
#motion-demo {
  offset-path: path(
    "M20,70 A40,40,0,0,1,100,70 A40,40,0,0,1,180,70 Q180,130,100,190 Q20,130,20,70 Z"
  );
  animation: move 3000ms infinite linear;
  width: 10px;
  height: 10px;
  background: red;
}

#heart {
  width: 200px;
  height: 200px;
  background-color: lightpink;
  clip-path: path(
    "M20,70 A40,40,0,0,1,100,70 A40,40,0,0,1,180,70 Q180,130,100,190 Q20,130,20,70 Z"
  );
}

@keyframes move {
  100% {
    offset-distance: 100%;
  }
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Motion_path)

In this example, we used [CSS masking](Web-CSS-Guides-Masking--230fb34606.md) and [CSS shapes](Web-CSS-Guides-Shapes--b96986f24d.md) to clip a container with a light pink background into a heart shape. We used a [path()](Web-CSS-Reference-Values-basic-shape-path--4903cc708d.md) function as the value of the [clip-path](Web-CSS-Reference-Properties-clip-path--9a10446fa0.md) property. Its child is a `10px` by `10px` red box that is made to follow the edge of its parent. We did this by using the same [basic-shape](Web-CSS-Reference-Values-basic-shape--66ab761de4.md) as the path, setting the box's [offset-path](Web-CSS-Reference-Properties-offset-path--b984c67869.md) property to the same `path()` function value. We used [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) to change the [offset-distance](https://developer.mozilla.org/en-US/docs/Web/CSS/offset-distance) from `0%` to `100%` over three seconds.

## Reference

### Properties

- [offset](Web-CSS-Reference-Properties-offset--10af38a227.md) shorthand
- [offset-anchor](Web-CSS-Reference-Properties-offset-anchor--0c8f89a2d7.md)
- [offset-distance](https://developer.mozilla.org/en-US/docs/Web/CSS/offset-distance)
- [offset-path](Web-CSS-Reference-Properties-offset-path--b984c67869.md)
- [offset-position](Web-CSS-Reference-Properties-offset-position--10d76e87bc.md)
- [offset-rotate](https://developer.mozilla.org/en-US/docs/Web/CSS/offset-rotate)

### Functions

- [ray](Web-CSS-Reference-Values-ray--24dc553255.md)

## Guides

- [Using CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md)
  - : Step-by-step tutorial on how to create animations using CSS.

## Related concepts

[CSS transforms](Web-CSS-Guides-Transforms--03ddaefe3c.md) module

- [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md)
- [transform-origin](Web-CSS-Reference-Properties-transform-origin--61efa842a8.md)
- [translate](https://developer.mozilla.org/en-US/docs/Web/CSS/translate)

[CSS masking](Web-CSS-Guides-Masking--230fb34606.md) module

- [clip-path](Web-CSS-Reference-Properties-clip-path--9a10446fa0.md)
- [clip-rule](Web-CSS-Reference-Properties-clip-rule--608734456b.md)

[CSS shapes](Web-CSS-Guides-Shapes--b96986f24d.md) module

- [basic-shape](Web-CSS-Reference-Values-basic-shape--66ab761de4.md)
- [circle()](Web-CSS-Reference-Values-basic-shape-circle--18f67faa54.md)
- [ellipse()](Web-CSS-Reference-Values-basic-shape-ellipse--e27fb6878a.md)
- [inset()](Web-CSS-Reference-Values-basic-shape-inset--9318927819.md)
- [path()](Web-CSS-Reference-Values-basic-shape-path--4903cc708d.md)
- [polygon()](Web-CSS-Reference-Values-basic-shape-polygon--fab363ef36.md)
- [rect()](Web-CSS-Reference-Values-basic-shape-rect--bc5fefa9fe.md)
- [shape()](Web-CSS-Reference-Values-basic-shape-shape--b26ee20217.md)
- [xywh()](Web-CSS-Reference-Values-basic-shape-xywh--91a48a1255.md)

[CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) module

- [animation](Web-CSS-Reference-Properties-animation--7e44d06d6b.md) shorthand
- [@keyframes](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md)

[CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) module

- [`<coord-box>`](Web-CSS-Reference-Properties-offset-path--b984c67869.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Motion_path)

## See also

- [&lt;position&gt;](Web-CSS-Reference-Properties-position--eb23718820.md)
- [easing-function](Web-CSS-Reference-Values-easing-function--5be8c3d93f.md)
- [gradient/radial-gradient](Web-CSS-Reference-Values-gradient-radial-gradient--a004b97013.md) function
- [@media/prefers-reduced-motion](Web-CSS-Reference-At-rules--media-prefers-reduced-motion--ced208205c.md) media query
- [will-change](Web-CSS-Reference-Properties-will-change--12f5db4229.md) CSS property
