---
title: MDN — Styling replaced elements
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Images/Replaced_element_properties
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 18b9f8c75fa3e9912a87b06933b7f81705c40037f708924d4b50e2fe69c261e0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 627
---

# MDN — Styling replaced elements

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) · [Understanding and setting aspect ratios](Web-CSS-Guides-Box_sizing-Aspect_ratios--ca21c10485.md) · [CSS display](Web-CSS-Guides-Display--e14f15843d.md) · [CSS images](Web-CSS-Guides-Images--ab59b643d3.md) · [`background-position` CSS property](Web-CSS-Reference-Properties-background-position--996f99cb33.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Images/Replaced_element_properties) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/images/replaced_element_properties/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/images/replaced_element_properties/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

Some [CSS](Web-CSS--2f6ea8623d.md) properties apply to all elements, some only to grid and flex containers, others only to transformable elements. This guide introduces the properties that only apply to _replaced elements_.

A **[replaced element](https://developer.mozilla.org/en-US/docs/Glossary/replaced%20elements)** is an element whose representation is outside the scope of CSS; they're external objects whose representation is independent of the CSS formatting model. Some replaced elements, such as [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) elements, may have stylesheets of their own, but they don't inherit the styles of the parent document.

## Using CSS with replaced elements

CSS handles replaced elements specifically in some cases, like when calculating margins and some `auto` values. Only replaced elements can ever have [intrinsic dimensions](https://developer.mozilla.org/en-US/docs/Glossary/intrinsic%20size). Some replaced elements, but not all, have intrinsic dimensions or a defined baseline, which is used by some CSS properties, such as [vertical-align](Web-CSS-Reference-Properties-vertical-align--9e126d3125.md).

While document styles can set the size and position of replaced elements, document styles don't affect the replaced elements' content, with some exceptions: The [CSS images module](Web-CSS-Guides-Images--ab59b643d3.md) includes properties which support controlling the positioning of the element's content within its box.

## Controlling object position within the content box

The CSS images module defines two properties which can be used to specify how the object contained within the replaced element should be positioned within the element's box area. The `object-fit` property is used to size objects, while the `object-position` property is used to position them.

### The `object-fit` property

The `object-fit` property specifies how the replaced element's content object should be fitted to the containing element's box. The property defines how images, videos and other embeddable media formats respond to the height and width of the replaced element's content box. If the height, width, or aspect-ratio of an element differ from the resource that will be occupying space reserved for the element, the `fill`, `contain`, `cover`, `scale-down`, and `none` values define whether the browser should scale the resource, cover the allocated space, contain the asset within the space, or allow the resource to be distorted.

When contained or scaled down, any areas of the box not covered by the replaced element will show the element's background.

The `object-fit` property has no effect on [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), [embed](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md), and [fencedframe](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/fencedframe) elements.

[Source image: A square photo of the progressive pride flag flying near a chimney.](https://mdn.github.io/shared-assets/images/examples/progress-pride-flag.jpg)

If we place the image, a square with a 1:1 aspect ratio, in a 100px x 300px box (1:3 aspect ratio), by default the image will fill the box, distorting itself. We can use the `object-fit` property to define how the image should be rendered when forced into a box with a different size and aspect ratio:

```html hidden live-sample___example1 live-sample___example2
<img
  src="https://mdn.github.io/shared-assets/images/examples/progress-pride-flag.jpg"
  alt="Pride flag" />
<img
  src="https://mdn.github.io/shared-assets/images/examples/progress-pride-flag.jpg"
  alt="Pride flag" />
<img
  src="https://mdn.github.io/shared-assets/images/examples/progress-pride-flag.jpg"
  alt="Pride flag" />
<img
  src="https://mdn.github.io/shared-assets/images/examples/progress-pride-flag.jpg"
  alt="Pride flag" />
<img
  src="https://mdn.github.io/shared-assets/images/examples/progress-pride-flag.jpg"
  alt="Pride flag" />
<img
  src="https://mdn.github.io/shared-assets/images/examples/progress-pride-flag.jpg"
  alt="Pride flag" />
<p>
  <label><input type="checkbox" /> Change dimensions</label>
</p>
```

```css hidden live-sample___example1 live-sample___example2
body {
  display: flex;
  gap: 20px;
  flex-flow: row wrap;
  grid-auto-flow: column;
  max-width: 98%;
  margin: 10px auto 0;
}
img {
  width: 100px;
  height: 300px;
  outline: 2px solid purple;
}
body:has(:checked) img {
  width: 300px;
  height: 100px;
}
```

```css live-sample___example1 live-sample___example2
img:nth-of-type(1) {
  object-fit: fill;
}
img:nth-of-type(2) {
  object-fit: cover;
}
img:nth-of-type(3) {
  object-fit: contain;
}
img:nth-of-type(4) {
  object-fit: scale-down;
}
img:nth-of-type(5) {
  object-fit: none;
}
img:nth-of-type(6) {
  /* no object-fit property */
  outline: 2px dashed red;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Images/Replaced_element_properties)

Check the box to set the height and width values. Note that only the `fill` value (the default) distorts the original image. With all other values, the intrinsic aspect ratio of the image is maintained.

### The `object-position` property

The `object-position` property specifies the alignment of the replaced element's content object within the element's box.

Often used in conjunction with the [object-fit](Web-CSS-Reference-Properties-object-fit--6391e771d4.md) property, it takes as its value a [&lt;position&gt;](Web-CSS-Reference-Values-position_value--924226a8db.md) value, the same value type as used for [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md).

```css live-sample___example2
img {
  object-position: bottom right;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Images/Replaced_element_properties)

```html hidden live-sample___example3
<img
  src="https://mdn.github.io/shared-assets/images/examples/progress-pride-flag.jpg"
  alt="Pride flag" />
```

It can be used without `object-fit`. In this case, the image is rendered at it's intrinsic size (218px x 218px), with the position of the contents of the image set by the `object-position` value.

```css hidden live-sample___example3
img {
  margin: 10px 0 0 10px;
}
```

```css live-sample___example3
img {
  outline: 2px solid;
  object-position: 114px 72px;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Images/Replaced_element_properties)

The `object-position` property works equally well with `<iframe>`, `<video>`, and `<embed>` elements as it does for `<img>`.

## See also

- [Understanding aspect ratios](Web-CSS-Guides-Box_sizing-Aspect_ratios--ca21c10485.md)
- [CSS images](Web-CSS-Guides-Images--ab59b643d3.md) module
- [CSS display](Web-CSS-Guides-Display--e14f15843d.md) module
- [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) module
