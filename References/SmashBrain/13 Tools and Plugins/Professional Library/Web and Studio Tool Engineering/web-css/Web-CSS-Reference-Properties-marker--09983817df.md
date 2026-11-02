---
title: MDN — `marker` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/marker
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c08407a01e95a11a69d14decd53e643eab98b1d4ae1fc2dbf131c9d238e71243
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 272
---

# MDN — `marker` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`marker-end` CSS property](Web-CSS-Reference-Properties-marker-end--6a72bc9041.md) · [`marker-start` CSS property](Web-CSS-Reference-Properties-marker-start--fd20c1d2a9.md) · [`<url>` CSS type](Web-CSS-Reference-Values-url_value--400b4d5840.md) · [marker-start](../web-svg/Web-SVG-Reference-Attribute-marker-start--fb30c76661.md) · [<marker>](../web-svg/Web-SVG-Reference-Element-marker--2d57f05807.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/marker) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/marker/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/marker/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.marker`

## Reference text

The **`marker`** [CSS](Web-CSS--2f6ea8623d.md) property points to a marker that will be drawn on the first, middle, and last vertices of the element's path; that is, at all of its vertices. The marker must have been defined using an SVG [marker](../web-svg/Web-SVG-Reference-Element-marker--2d57f05807.md) element, and can only be referenced with a [&lt;url&gt;](Web-CSS-Reference-Values-url_value--400b4d5840.md) value. The value of the CSS property overrides any values of the `marker-start`, `marker`, and `marker-end` attributes in the SVG.

For many marker-supporting shapes, the first and last vertices are in the same place: for example, the top left corner of a [rect](../web-svg/Web-SVG-Reference-Element-rect--d2d983ef69.md). In such shapes, if both the first and last markers are defined, two markers will be drawn at that point, though they may not point in the same direction.

For the middle vertices, the direction each marker points is defined as the direction halfway between the direction at the end of the preceding path segment and the direction of the start of the following path segment. This can be thought of as the cross product of the vectors defined by the two path directions.

> [!NOTE]
> The `marker` property will only have an effect for elements that can use SVG markers. See [marker-start](../web-svg/Web-SVG-Reference-Attribute-marker-start--fb30c76661.md) for a list.

## Syntax

```css
marker: none;
marker: url("markers.svg#arrow");

/* Global values */
marker: inherit;
marker: initial;
marker: revert;
marker: revert-layer;
marker: unset;
```

### Values

- `none`
  - : This means no marker will be drawn at each vertex of the element's path.

- `<marker-ref>`
  - : A [&lt;url&gt;](Web-CSS-Reference-Values-url_value--400b4d5840.md) that refers to a marker defined by an SVG [marker](../web-svg/Web-SVG-Reference-Element-marker--2d57f05807.md) element, to be drawn at each vertex of the element's path. If the URL reference is invalid, no marker will be drawn at the path's vertices.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/marker)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/marker)

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 240 120" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker
      id="triangle"
      viewBox="0 0 10 10"
      markerWidth="10"
      markerHeight="10"
      refX="1"
      refY="5"
      markerUnits="strokeWidth"
      orient="auto">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="red" />
    </marker>
  </defs>
  <polyline
    id="test"
    fill="none"
    stroke="black"
    points="20,100 40,60 70,80 100,20 130,10 150,10 170,20 170,100 120,100" />
</svg>
```

```css
polyline#test {
  marker: url("#triangle");
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/marker)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/marker)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/marker)

## See also

- [marker-start](Web-CSS-Reference-Properties-marker-start--fd20c1d2a9.md)
- [marker-end](Web-CSS-Reference-Properties-marker-end--6a72bc9041.md)
- SVG [marker](../web-svg/Web-SVG-Reference-Element-marker--2d57f05807.md) element
