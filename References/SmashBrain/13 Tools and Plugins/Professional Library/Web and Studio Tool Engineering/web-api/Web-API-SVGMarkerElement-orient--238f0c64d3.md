---
title: 'MDN — SVGMarkerElement: orient property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGMarkerElement/orient
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 80767ed6e096233692804ed9bd8431cdf4d5606d0effd3cac0e979e0424d3476
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 197
---

# MDN — SVGMarkerElement: orient property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGMarkerElement](Web-API-SVGMarkerElement--9ad5693f2c.md) · [Content type](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md) · [marker-start](../web-svg/Web-SVG-Reference-Attribute-marker-start--fb30c76661.md) · [orient](../web-svg/Web-SVG-Reference-Attribute-orient--ef8cd3e78c.md) · [<marker>](../web-svg/Web-SVG-Reference-Element-marker--2d57f05807.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGMarkerElement/orient) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgmarkerelement/orient/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgmarkerelement/orient/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SVGMarkerElement.orient`

## Reference text

The **`orient`** property of the [SVGMarkerElement](Web-API-SVGMarkerElement--9ad5693f2c.md) interface defines how the marker is rotated when it is placed at its position on the shape. It reflects the [orient](../web-svg/Web-SVG-Reference-Attribute-orient--ef8cd3e78c.md) attribute value of the corresponding [marker](../web-svg/Web-SVG-Reference-Element-marker--2d57f05807.md) element.

Unlike [SVGMarkerElement.orientType](https://developer.mozilla.org/en-US/docs/Web/API/SVGMarkerElement/orientType) and [SVGMarkerElement.orientAngle](https://developer.mozilla.org/en-US/docs/Web/API/SVGMarkerElement/orientAngle), which provide read-only access to the orientation and angle, respectively, the `orient` property allows you to get and set the `orient` attribute directly as a string.

## Value

A string. Possible values are:

- `"auto"`
  - : The marker is automatically rotated to follow the direction of the path at the point where it is placed.
- `"auto-start-reverse"`
  - : If placed by [marker-start](../web-svg/Web-SVG-Reference-Attribute-marker-start--fb30c76661.md), the marker is oriented at an angle 180° from the orientation that would be used if `auto` were specified. For all other markers, `auto-start-reverse` means the same as `auto`.
- An [`<angle>`](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md) value (e.g., `"45deg"`)
  - : The marker is rotated by the specified angle, measured from the horizontal.
- A [`<number>`](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md) value (e.g., `"45"`)
  - : The marker is oriented at the specified angle in degrees.

## Examples

### Accessing the `orient` property

```html
<svg
  viewBox="0 0 100 100"
  width="300"
  height="300"
  xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker
      id="arrow"
      viewBox="0 0 10 10"
      refX="5"
      refY="5"
      markerWidth="12"
      markerHeight="12"
      orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" />
    </marker>
  </defs>
  <polyline
    points="10,90 50,10 90,90"
    fill="none"
    stroke="black"
    marker-start="url(#arrow)"
    marker-mid="url(#arrow)"
    marker-end="url(#arrow)" />
</svg>
<output></output>
```

```css hidden
body {
  font-family: system-ui;
}

output {
  display: block;
  font: inherit;
  white-space: pre;
}
```

We can read the `orient` property and then set it to a new value:

```js
const marker = document.querySelector("marker");
const log = document.querySelector("output");

if ("orient" in marker) {
  // Read the current orient value
  log.textContent = `orient: "${marker.orient}"\n`; // "auto-start-reverse"

  // Set a new orient value
  marker.orient = "90deg";
  log.textContent += `after setting "90deg": "${marker.orient}"`;
} else {
  log.textContent = "orient is not supported in this browser";
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGMarkerElement/orient)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGMarkerElement/orient)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGMarkerElement/orient)

## See also

- [SVGMarkerElement.orientType](https://developer.mozilla.org/en-US/docs/Web/API/SVGMarkerElement/orientType)
- [SVGMarkerElement.orientAngle](https://developer.mozilla.org/en-US/docs/Web/API/SVGMarkerElement/orientAngle)
- [SVGMarkerElement.setOrientToAuto()](https://developer.mozilla.org/en-US/docs/Web/API/SVGMarkerElement/setOrientToAuto)
- [SVGMarkerElement.setOrientToAngle()](https://developer.mozilla.org/en-US/docs/Web/API/SVGMarkerElement/setOrientToAngle)
- [orient](../web-svg/Web-SVG-Reference-Attribute-orient--ef8cd3e78c.md)
