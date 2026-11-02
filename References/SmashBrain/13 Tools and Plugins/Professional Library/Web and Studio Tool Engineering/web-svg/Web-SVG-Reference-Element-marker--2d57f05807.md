---
title: MDN — <marker>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/marker
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: df176e0ccab1e54adfbb8bc00d6fd0e5897897b7403ae8f60407fa7c544d50e0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 374
---

# MDN — <marker>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGMarkerElement](../web-api/Web-API-SVGMarkerElement--9ad5693f2c.md) · [SVG: Scalable Vector Graphics](Web-SVG--08f1599d21.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md) · [marker-end](Web-SVG-Reference-Attribute-marker-end--f3dbb0185d.md) · [marker-mid](Web-SVG-Reference-Attribute-marker-mid--0d9ffbed6f.md) · [marker-start](Web-SVG-Reference-Attribute-marker-start--fb30c76661.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/marker) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/marker/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/marker/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-element`
- browser-compat: `svg.elements.marker`

## Reference text

The **`<marker>`** [SVG](Web-SVG--08f1599d21.md) element defines a graphic used for drawing arrowheads or polymarkers on a given [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path), [line](Web-SVG-Reference-Element-line--47945d4044.md), [polyline](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polyline) or [polygon](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polygon) element.

Markers can be attached to shapes using the [marker-start](Web-SVG-Reference-Attribute-marker-start--fb30c76661.md), [marker-mid](Web-SVG-Reference-Attribute-marker-mid--0d9ffbed6f.md), and [marker-end](Web-SVG-Reference-Attribute-marker-end--f3dbb0185d.md) properties.

## Usage context

[MDN svginfo](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/marker)

## Attributes

- [markerHeight](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/markerHeight)
  - : This attribute defines the height of the marker viewport.
    _Value type_: **[\<length>](Web-SVG-Guides-Content_type--09af16a30a.md)**; _Default value_: `3`; _Animatable_: **yes**
- [markerUnits](Web-SVG-Reference-Attribute-markerUnits--59f454a8e7.md)
  - : This attribute defines the coordinate system for the attributes `markerWidth`, `markerHeight` and the contents of the `<marker>`.
    _Value type_: `userSpaceOnUse` | `strokeWidth`; _Default value_: `strokeWidth`; _Animatable_: **yes**
- [markerWidth](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/markerWidth)
  - : This attribute defines the width of the marker viewport.
    _Value type_: **[\<length>](Web-SVG-Guides-Content_type--09af16a30a.md)**; _Default value_: `3`; _Animatable_: **yes**
- [orient](Web-SVG-Reference-Attribute-orient--ef8cd3e78c.md)
  - : This attribute defines the orientation of the marker relative to the shape it is attached to.
    _Value type_: `auto` | `auto-start-reverse` | **[\<angle>](Web-SVG-Guides-Content_type--09af16a30a.md)**; _Default value_: `0`; _Animatable_: **yes**
- [preserveAspectRatio](Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md)
  - : This attribute defines how the svg fragment must be deformed if it is embedded in a container with a different [aspect ratio](https://developer.mozilla.org/en-US/docs/Glossary/aspect%20ratio).
    _Value type_: (`none` | `xMinYMin` | `xMidYMin` | `xMaxYMin` | `xMinYMid` | `xMidYMid` | `xMaxYMid` | `xMinYMax` | `xMidYMax` | `xMaxYMax`) (`meet` | `slice`)?; _Default value_: `xMidYMid meet`; _Animatable_: **yes**
- [refX](Web-SVG-Reference-Attribute-refX--a92a082d38.md)
  - : This attribute defines the x coordinate for the reference point of the marker.
    _Value type_: `left` | `center` | `right` | **[\<coordinate>](Web-SVG-Guides-Content_type--09af16a30a.md)**; _Default value_: `0`; _Animatable_: **yes**
- [refY](Web-SVG-Reference-Attribute-refY--58c37f713e.md)
  - : This attribute defines the y coordinate for the reference point of the marker.
    _Value type_: `top` | `center` | `bottom` | **[\<coordinate>](Web-SVG-Guides-Content_type--09af16a30a.md)**; _Default value_: `0`; _Animatable_: **yes**
- [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md)
  - : This attribute defines the bound of the SVG viewport for the current SVG fragment.
    _Value type_: **[\<list-of-numbers>](Web-SVG-Guides-Content_type--09af16a30a.md)**; _Default value_: none; _Animatable_: **yes**

## DOM Interface

This element implements the [SVGMarkerElement](../web-api/Web-API-SVGMarkerElement--9ad5693f2c.md) interface.

## Examples

### Drawing arrowheads

The following example shows how to draw an arrowhead on a line and on a curved path.
For the curved path, an arrowhead is drawn at each point with a [marker-mid](Web-SVG-Reference-Attribute-marker-mid--0d9ffbed6f.md) marker.

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 300 100" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <!-- A marker to be used as an arrowhead -->
    <marker
      id="arrow"
      viewBox="0 0 10 10"
      refX="5"
      refY="5"
      markerWidth="6"
      markerHeight="6"
      orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" />
    </marker>
  </defs>

  <!-- A line with a marker -->
  <line
    x1="10"
    y1="10"
    x2="90"
    y2="90"
    stroke="black"
    marker-end="url(#arrow)" />

  <!-- A curved path with markers -->
  <path
    d="M 110 10
       C 120 20, 130 20, 140 10
       C 150 0, 160 0, 170 10
       C 180 20, 190 20, 200 10"
    stroke="black"
    fill="none"
    marker-start="url(#arrow)"
    marker-mid="url(#arrow)"
    marker-end="url(#arrow)" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/marker)

### Drawing polymarkers

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <!-- Arrowhead marker definition -->
    <marker
      id="arrow"
      viewBox="0 0 10 10"
      refX="5"
      refY="5"
      markerWidth="6"
      markerHeight="6"
      orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" />
    </marker>

    <!-- Dot marker definition -->
    <marker
      id="dot"
      viewBox="0 0 10 10"
      refX="5"
      refY="5"
      markerWidth="5"
      markerHeight="5">
      <circle cx="5" cy="5" r="5" fill="red" />
    </marker>
  </defs>

  <!-- Coordinate axes with an arrowhead in both directions -->
  <polyline
    points="10,10 10,90 90,90"
    fill="none"
    stroke="black"
    marker-start="url(#arrow)"
    marker-end="url(#arrow)" />

  <!-- Data line with polymarkers -->
  <polyline
    points="15,80 29,50 43,60 57,30 71,40 85,15"
    fill="none"
    stroke="grey"
    marker-start="url(#dot)"
    marker-mid="url(#dot)"
    marker-end="url(#dot)" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/marker)

### Using context fill and stroke

The following example shows how to use the `context-fill` and `context-stroke` values to make a marker use the same fill and stroke as the shape it is attached to.

```html
<svg viewBox="0 0 50 50" xmlns="http://www.w3.org/2000/svg">
  <marker
    id="circle"
    markerWidth="6"
    markerHeight="6"
    refX="3"
    refY="3"
    markerUnits="strokeWidth">
    <circle cx="3" cy="3" r="2" stroke="context-stroke" fill="context-fill" />
  </marker>

  <style>
    path {
      marker: url("#circle");
    }
  </style>

  <path d="M 10,10 30,10 h 10" stroke="black" />
  <path d="M 10,20 30,20 h 10" stroke="blue" fill="red" />
  <path d="M 10,30 30,30 h 10" stroke="red" fill="none" />
  <path d="M 10,40 30,40 h 10" stroke="gray" fill="blue" stroke-width="1.5" />
</svg>
```

```css hidden
html,
body,
svg {
  height: 100%;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/marker)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/marker)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/marker)

## See also

- Related marker properties: [marker-start](Web-SVG-Reference-Attribute-marker-start--fb30c76661.md), [marker-mid](Web-SVG-Reference-Attribute-marker-mid--0d9ffbed6f.md), and [marker-end](Web-SVG-Reference-Attribute-marker-end--f3dbb0185d.md)
