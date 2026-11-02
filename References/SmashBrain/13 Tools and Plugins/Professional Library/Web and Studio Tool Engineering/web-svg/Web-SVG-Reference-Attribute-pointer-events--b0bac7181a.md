---
title: MDN — pointer-events
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/pointer-events
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fae194946da9d114f8e962511272ffb5a8d5d5bff6bec676575c2b5810fa53c7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 151
---

# MDN — pointer-events

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`pointer-events` CSS property](../web-css/Web-CSS-Reference-Properties-pointer-events--a42d73b84f.md) · [<a>](Web-SVG-Reference-Element-a--808a2fe716.md) · [<circle>](Web-SVG-Reference-Element-circle--f7e216ea62.md) · [<clipPath>](Web-SVG-Reference-Element-clipPath--cae613e8c3.md) · [<ellipse>](Web-SVG-Reference-Element-ellipse--bc63be7a7a.md) · [<foreignObject>](Web-SVG-Reference-Element-foreignObject--fac76a5834.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/pointer-events) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/pointer-events/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/pointer-events/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.global_attributes.pointer-events`

## Reference text

The **`pointer-events`** attribute is a presentation attribute that allows defining whether or when an element may be the target of a mouse event.

> [!NOTE]
> As a presentation attribute, `pointer-events` also has a CSS property counterpart: [pointer-events](../web-css/Web-CSS-Reference-Properties-pointer-events--a42d73b84f.md). When both are specified, the CSS property takes priority.

You can use this attribute with the following SVG elements:

- [a](Web-SVG-Reference-Element-a--808a2fe716.md)
- [circle](Web-SVG-Reference-Element-circle--f7e216ea62.md)
- [clipPath](Web-SVG-Reference-Element-clipPath--cae613e8c3.md)
- [defs](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/defs)
- [ellipse](Web-SVG-Reference-Element-ellipse--bc63be7a7a.md)
- [foreignObject](Web-SVG-Reference-Element-foreignObject--fac76a5834.md)
- [g](Web-SVG-Reference-Element-g--49134b8073.md)
- [image](Web-SVG-Reference-Element-image--eaee3ac2cb.md)
- [line](Web-SVG-Reference-Element-line--47945d4044.md)
- [marker](Web-SVG-Reference-Element-marker--2d57f05807.md)
- [mask](Web-SVG-Reference-Element-mask--c937f72503.md)
- [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path)
- [pattern](Web-SVG-Reference-Element-pattern--5e0d223c5b.md)
- [polygon](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polygon)
- [polyline](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polyline)
- [rect](Web-SVG-Reference-Element-rect--d2d983ef69.md)
- [svg](Web-SVG-Reference-Element-svg--60b6fdde87.md)
- [switch](Web-SVG-Reference-Element-switch--8e8b2f5916.md)
- [symbol](Web-SVG-Reference-Element-symbol--144acb750d.md)
- [text](Web-SVG-Reference-Element-text--d3ea856586.md)
- [textPath](Web-SVG-Reference-Element-textPath--757425084c.md)
- [tspan](Web-SVG-Reference-Element-tspan--798788b2ac.md)
- [use](Web-SVG-Reference-Element-use--b16e1da4ab.md)

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 20 10" xmlns="http://www.w3.org/2000/svg">
  <!--
  The circle will always intercept the mouse event.
  To change the color of the rect underneath you have
  to click outside the circle
  -->
  <rect x="0" y="0" height="10" width="10" fill="black" />
  <circle cx="5" cy="5" r="4" fill="white" pointer-events="visiblePainted" />

  <!--
  The circle below will never catch a mouse event.
  The rect underneath will change color whether you
  are clicking on the circle or the rect itself
  -->
  <rect x="10" y="0" height="10" width="10" fill="black" />
  <circle cx="15" cy="5" r="4" fill="white" pointer-events="none" />
</svg>
```

```js
window.addEventListener("mouseup", (e) => {
  // Let's pick a random color between #000000 and #FFFFFF
  const color = Math.round(Math.random() * 0xffffff);

  // Let's format the color to fit CSS requirements
  const fill = `#${color.toString(16).padStart(6, "0")}`;

  // Let's apply our color in the
  // element we actually clicked on
  e.target.style.fill = fill;
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/pointer-events)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code>bounding-box</code> | <code>visiblePainted</code> |
        <code>visibleFill</code> | <code>visibleStroke</code> |
        <code>visible</code> | <code>painted</code> | <code>fill</code> |
        <code>stroke</code> | <code>all</code> | <code>none</code>
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>visiblePainted</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

_For a detailed explanation of each possible value, have a look at the CSS [pointer-events](../web-css/Web-CSS-Reference-Properties-pointer-events--a42d73b84f.md) documentation._

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/pointer-events)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/pointer-events)

## See also

- CSS [pointer-events](../web-css/Web-CSS-Reference-Properties-pointer-events--a42d73b84f.md) property
