---
title: MDN — visibility
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/visibility
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7b0391eb7fe48493cf77b5ed143f6216bbade5700bd763ab074f9b1e427a43ec
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 253
---

# MDN — visibility

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`visibility` CSS property](../web-css/Web-CSS-Reference-Properties-visibility--1a31c14c53.md) · [display](Web-SVG-Reference-Attribute-display--ad1647e7c9.md) · [pointer-events](Web-SVG-Reference-Attribute-pointer-events--b0bac7181a.md) · [<a>](Web-SVG-Reference-Element-a--808a2fe716.md) · [<circle>](Web-SVG-Reference-Element-circle--f7e216ea62.md) · [<ellipse>](Web-SVG-Reference-Element-ellipse--bc63be7a7a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/visibility) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/visibility/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/visibility/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.global_attributes.visibility`

## Reference text

The **`visibility`** attribute lets you control the visibility of graphical elements. With a value of `hidden` or `collapse` the current graphics element is invisible.

> [!NOTE]
> If the `visibility` attribute is set to `hidden` on a text element, then the text is invisible but still takes up space in text layout calculations.

Depending on the value of attribute [pointer-events](Web-SVG-Reference-Attribute-pointer-events--b0bac7181a.md), graphics elements which have their `visibility` attribute set to `hidden` still might receive events.

> [!NOTE]
> As a presentation attribute, `visibility` also has a CSS property counterpart: [visibility](../web-css/Web-CSS-Reference-Properties-visibility--1a31c14c53.md). When both are specified, the CSS property takes priority.

## Elements

You can use this attribute with the following SVG elements:

- [a](Web-SVG-Reference-Element-a--808a2fe716.md)
- `<audio>`
- `<canvas>`
- [circle](Web-SVG-Reference-Element-circle--f7e216ea62.md)
- [ellipse](Web-SVG-Reference-Element-ellipse--bc63be7a7a.md)
- [foreignObject](Web-SVG-Reference-Element-foreignObject--fac76a5834.md)
- `<iframe>`
- [image](Web-SVG-Reference-Element-image--eaee3ac2cb.md)
- [line](Web-SVG-Reference-Element-line--47945d4044.md)
- [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path)
- [polygon](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polygon)
- [polyline](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polyline)
- [rect](Web-SVG-Reference-Element-rect--d2d983ef69.md)
- [text](Web-SVG-Reference-Element-text--d3ea856586.md)
- [textPath](Web-SVG-Reference-Element-textPath--757425084c.md)
- [tspan](Web-SVG-Reference-Element-tspan--798788b2ac.md)
- `<video>`

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code>visible</code> | <code>hidden</code> | <code>collapse</code>
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><code>visible</code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

- `visible`
  - : This value indicates that the element will be painted.
- `hidden`
  - : This value indicates that the element will not be painted. Though it is still part of the rendering tree, i.e., it may receive pointer events depending on the [pointer-events](Web-SVG-Reference-Attribute-pointer-events--b0bac7181a.md) attribute, may receive focus depending on the [tabindex](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/tabindex) attribute, contributes to bounding box calculations and clipping paths, and does affect text layout.
- `collapse`
  - : This value is equal to `hidden`.

## Examples

### Example 1

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 220 120" xmlns="http://www.w3.org/2000/svg">
  <rect
    x="10"
    y="10"
    width="200"
    height="100"
    stroke="black"
    stroke-width="5"
    fill="none" />
  <g stroke="seagreen" stroke-width="5" fill="skyblue">
    <rect x="20" y="20" width="80" height="80" visibility="visible" />
    <rect x="120" y="20" width="80" height="80" visibility="hidden" />
  </g>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/visibility)

### Example 2

The following example toggles the CSS `visibility` of the SVG image path.

#### HTML

```html
<button id="nav-toggle-button">
  <svg
    xmlns="http://www.w3.org/2000/svg"
    width="24"
    height="24"
    viewBox="0 0 24 24"
    class="button-icon">
    <path d="M16.59 8.59L12 13.17 7.41 8.59 6 10l6 6 6-6z" />
    <path
      d="M12 8l-6 6 1.41 1.41L12 10.83l4.59 4.58L18 14z"
      class="invisible" />
    <path d="M0 0h24v24H0z" fill="none" />
  </svg>
  <span> click me </span>
</button>
```

#### CSS

```css
svg {
  display: inline !important;
}
span {
  vertical-align: 50%;
}
button {
  line-height: 1em;
}
.invisible {
  visibility: hidden;
}
```

#### JavaScript

```js
const button = document.querySelector("button");
button.addEventListener("click", (evt) => {
  button
    .querySelector("svg > path:nth-of-type(1)")
    .classList.toggle("invisible");
  button
    .querySelector("svg > path:nth-of-type(2)")
    .classList.toggle("invisible");
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/visibility)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/visibility)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/visibility)

## See also

- [display](Web-SVG-Reference-Attribute-display--ad1647e7c9.md) attribute
- CSS [visibility](../web-css/Web-CSS-Reference-Properties-visibility--1a31c14c53.md) property
