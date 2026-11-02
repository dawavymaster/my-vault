---
title: MDN — SVGMarkerElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGMarkerElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b747a0c234c8c286db258c3e9bc16b99f57b5595bc4d371baefefb9e3dabaa01
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 364
---

# MDN — SVGMarkerElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGAngle](Web-API-SVGAngle--ab90b157ba.md) · [SVGElement](Web-API-SVGElement--3f498e5b8b.md) · [SVGLength](Web-API-SVGLength--2a10c9d440.md) · [SVGMarkerElement: orient property](Web-API-SVGMarkerElement-orient--238f0c64d3.md) · [SVGPreserveAspectRatio](Web-API-SVGPreserveAspectRatio--84b4ef6728.md) · [SVGRect](Web-API-SVGRect--859a360f57.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGMarkerElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgmarkerelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgmarkerelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SVGMarkerElement`

## Reference text

The **`SVGMarkerElement`** interface provides access to the properties of [marker](../web-svg/Web-SVG-Reference-Element-marker--2d57f05807.md) elements, as well as methods to manipulate them. The [marker](../web-svg/Web-SVG-Reference-Element-marker--2d57f05807.md) element defines the graphics used for drawing marks on a shape.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGMarkerElement)

The following properties and methods all return, or act on the attributes of the [marker](../web-svg/Web-SVG-Reference-Element-marker--2d57f05807.md) element represented by `SVGMarkerElement`.

## Instance properties

_This interface also inherits properties from its parent, [SVGElement](Web-API-SVGElement--3f498e5b8b.md)._

- [SVGMarkerElement.markerUnits](https://developer.mozilla.org/en-US/docs/Web/API/SVGMarkerElement/markerUnits) *[read-only]*
  - : Returns an [SVGAnimatedEnumeration](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedEnumeration) object, with one of the following values:
    - 0
      - : `SVG_MARKERUNITS_UNKNOWN` which means that the [markerUnits](../web-svg/Web-SVG-Reference-Attribute-markerUnits--59f454a8e7.md) attribute has a value other than the two predefined keywords.
    - 1
      - : `SVG_MARKERUNITS_USERSPACEONUSE` which means that the [markerUnits](../web-svg/Web-SVG-Reference-Attribute-markerUnits--59f454a8e7.md) attribute has the keyword value `userSpaceOnUse`.
    - 2
      - : `SVG_MARKERUNITS_STROKEWIDTH` which means that the [markerUnits](../web-svg/Web-SVG-Reference-Attribute-markerUnits--59f454a8e7.md) attribute has the keyword value `strokeWidth`.

- [SVGMarkerElement.markerWidth](https://developer.mozilla.org/en-US/docs/Web/API/SVGMarkerElement/markerWidth) *[read-only]*
  - : Returns an [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) object containing the width of the [marker](../web-svg/Web-SVG-Reference-Element-marker--2d57f05807.md) viewport.
- [SVGMarkerElement.markerHeight](https://developer.mozilla.org/en-US/docs/Web/API/SVGMarkerElement/markerHeight) *[read-only]*
  - : Returns an [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) object containing the height of the [marker](../web-svg/Web-SVG-Reference-Element-marker--2d57f05807.md) viewport.
- [SVGMarkerElement.orientType](https://developer.mozilla.org/en-US/docs/Web/API/SVGMarkerElement/orientType) *[read-only]*
  - : Returns an [SVGAnimatedEnumeration](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedEnumeration) object, with one of the following values:
    - 0
      - : `SVG_MARKER_ORIENT_UNKNOWN` which means that the [orient](../web-svg/Web-SVG-Reference-Attribute-orient--ef8cd3e78c.md) attribute has a value other than the two predefined keywords.
    - 1
      - : `SVG_MARKERUNITS_ORIENT_AUTO` which means that the [orient](../web-svg/Web-SVG-Reference-Attribute-orient--ef8cd3e78c.md) attribute has the keyword value `auto`.
    - 2
      - : `SVG_MARKERUNITS_ORIENT_ANGLE` which means that the [orient](../web-svg/Web-SVG-Reference-Attribute-orient--ef8cd3e78c.md) attribute has an [`<angle>`](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md) or [`<number>`](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md) value indicating the angle.

- [SVGMarkerElement.orient](Web-API-SVGMarkerElement-orient--238f0c64d3.md)
  - : A string defining how the marker is rotated when it is placed at its position on the shape. It reflects the [orient](../web-svg/Web-SVG-Reference-Attribute-orient--ef8cd3e78c.md) attribute of the [marker](../web-svg/Web-SVG-Reference-Element-marker--2d57f05807.md) element.
- [SVGMarkerElement.orientAngle](https://developer.mozilla.org/en-US/docs/Web/API/SVGMarkerElement/orientAngle) *[read-only]*
  - : Returns an [SVGAnimatedAngle](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedAngle) object containing the angle of the [orient](../web-svg/Web-SVG-Reference-Attribute-orient--ef8cd3e78c.md) attribute.
- [SVGMarkerElement.refX](https://developer.mozilla.org/en-US/docs/Web/API/SVGMarkerElement/refX) *[read-only]*
  - : Returns an [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) object containing the value of the [refX](../web-svg/Web-SVG-Reference-Attribute-refX--a92a082d38.md) attribute of the [marker](../web-svg/Web-SVG-Reference-Element-marker--2d57f05807.md).
- [SVGMarkerElement.refY](https://developer.mozilla.org/en-US/docs/Web/API/SVGMarkerElement/refY) *[read-only]*
  - : Returns an [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) object containing the value of the [refY](../web-svg/Web-SVG-Reference-Attribute-refY--58c37f713e.md) attribute of the [marker](../web-svg/Web-SVG-Reference-Element-marker--2d57f05807.md).
- [SVGMarkerElement.viewBox](https://developer.mozilla.org/en-US/docs/Web/API/SVGMarkerElement/viewBox) *[read-only]*
  - : Returns an [SVGAnimatedRect](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedRect) object containing an [SVGRect](Web-API-SVGRect--859a360f57.md) which contains the values set by the [viewBox](../web-svg/Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) attribute on the [marker](../web-svg/Web-SVG-Reference-Element-marker--2d57f05807.md).
- [SVGMarkerElement.preserveAspectRatio](https://developer.mozilla.org/en-US/docs/Web/API/SVGMarkerElement/preserveAspectRatio) *[read-only]*
  - : Returns an [SVGPreserveAspectRatio](Web-API-SVGPreserveAspectRatio--84b4ef6728.md) object which contains the values set by the [preserveAspectRatio](../web-svg/Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md) attribute on the [marker](../web-svg/Web-SVG-Reference-Element-marker--2d57f05807.md) viewport.

## Instance methods

_This interface also inherits methods from its parent, [SVGElement](Web-API-SVGElement--3f498e5b8b.md)._

- [SVGMarkerElement.setOrientToAuto()](https://developer.mozilla.org/en-US/docs/Web/API/SVGMarkerElement/setOrientToAuto)
  - : Sets the value of the [orient](../web-svg/Web-SVG-Reference-Attribute-orient--ef8cd3e78c.md) attribute to `auto`.
- [SVGMarkerElement.setOrientToAngle()](https://developer.mozilla.org/en-US/docs/Web/API/SVGMarkerElement/setOrientToAngle)
  - : Sets the value of the [orient](../web-svg/Web-SVG-Reference-Attribute-orient--ef8cd3e78c.md) attribute to a specific angle value.

## Examples

The following SVG will be referenced in the examples.

```html
<svg id="svg" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker
      id="arrow"
      viewBox="0 0 10 10"
      refX="5"
      refY="5"
      markerWidth="6"
      markerHeight="6"
      orient="90">
      <path d="M 0 0 L 10 5 L 0 10 z" />
    </marker>
  </defs>
</svg>
```

### Finding the Width of the Marker

The `markerWidth` property returns an [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) which contains an [SVGLength](Web-API-SVGLength--2a10c9d440.md) with the value of the [markerWidth](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/markerWidth) attribute.

```js
let marker = document.getElementById("arrow");
console.log(marker.markerWidth.baseVal.value); // 6
```

### Updating the Orientation Angle

In the following example the value of the `orient` attribute is updated using `setOrientToAngle()` using an [SVGAngle](Web-API-SVGAngle--ab90b157ba.md) created using [SVGSVGElement.createSVGAngle()](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/createSVGAngle).

```js
let svg = document.getElementById("svg");
let marker = document.getElementById("arrow");
console.log(marker.orientAngle.baseVal.value); // value in SVG above - 90
let angle = svg.createSVGAngle();
angle.value = "110";
marker.setOrientToAngle(angle);
console.log(marker.orientAngle.baseVal.value); // new value - 110
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGMarkerElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGMarkerElement)
