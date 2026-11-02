---
title: 'MDN — SVGClipPathElement: clipPathUnits property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGClipPathElement/clipPathUnits
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2aa0836c25ca8d82f89544bf2fd3edc213c1405f986f8d8f9da985a7bd1a6448
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 188
---

# MDN — SVGClipPathElement: clipPathUnits property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [clipPathUnits](../web-svg/Web-SVG-Reference-Attribute-clipPathUnits--1613a3398f.md) · [<clipPath>](../web-svg/Web-SVG-Reference-Element-clipPath--cae613e8c3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGClipPathElement/clipPathUnits) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgclippathelement/clippathunits/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgclippathelement/clippathunits/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SVGClipPathElement.clipPathUnits`

## Reference text

The read-only **`clipPathUnits`** property of the [SVGClipPathElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGClipPathElement) interface reflects the [clipPathUnits](../web-svg/Web-SVG-Reference-Attribute-clipPathUnits--1613a3398f.md) attribute of a [clipPath](../web-svg/Web-SVG-Reference-Element-clipPath--cae613e8c3.md) element which defines the coordinate system to use for the content of the element.

> [!NOTE]
> Although this property is read-only, it is merely a container for two values you can modify, [baseVal](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedEnumeration/baseVal) and [animVal](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedEnumeration/animVal).

## Value

An [SVGAnimatedEnumeration](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedEnumeration) representing the coordinate system. The possible values are defined in the [SVGUnitTypes](https://developer.mozilla.org/en-US/docs/Web/API/SVGUnitTypes) interface:

- `0` (`SVG_UNIT_TYPE_UNKNOWN`)
  - : The type is not one of the predefined types.
- `1` (`SVG_UNIT_TYPE_USERSPACEONUSE`)
  - : Corresponds to a value of `userSpaceOnUse` for the [clipPathUnits](../web-svg/Web-SVG-Reference-Attribute-clipPathUnits--1613a3398f.md) attribute and means that all coordinates inside the element refer to the user coordinate system as defined when the clipping path was created. It is the default value.
- `2` (`SVG_UNIT_TYPE_OBJECTBOUNDINGBOX`)
  - : Corresponds to a value of `objectBoundingBox` for the attribute and means that all coordinates inside the element are relative to the bounding box of the element the clipping path is applied to. It means that the origin of the coordinate system is the top left corner of the object bounding box and the width and height of the object bounding box are considered to have a length of 1 unit value.

## Examples

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<div>
  <svg viewBox="0 0 100 100" width="200" height="200">
    <clipPath id="clip1" clipPathUnits="userSpaceOnUse">
      <circle cx="50" cy="50" r="35" />
    </clipPath>

    <clipPath id="clip2" clipPathUnits="objectBoundingBox">
      <circle cx=".5" cy=".5" r=".35" />
    </clipPath>

    <!-- Some reference rect to materialized to clip path -->
    <rect id="r1" x="0" y="0" width="45" height="45" />
    <rect id="r2" x="0" y="55" width="45" height="45" />
    <rect id="r3" x="55" y="55" width="45" height="45" />
    <rect id="r4" x="55" y="0" width="45" height="45" />

    <!-- The first 3 rect are clipped with userSpaceOnUse units -->
    <use clip-path="url(#clip1)" href="#r1" fill="red" />
    <use clip-path="url(#clip1)" href="#r2" fill="blue" />
    <use clip-path="url(#clip1)" href="#r3" fill="yellow" />

    <!-- The last rect is clipped with objectBoundingBox units -->
    <use clip-path="url(#clip2)" href="#r4" fill="green" />
  </svg>
</div>
<pre id="log"></pre>
```

```js
const clipPath1 = document.getElementById("clip1");
const clipPath2 = document.getElementById("clip2");

const log = document.getElementById("log");

log.textContent = `The clipPath used three times has a 'clipPathUnits' value of ${clipPath1.clipPathUnits.baseVal}
The clipPath used three times has a 'clipPathUnits' value of ${clipPath2.clipPathUnits.baseVal}`;
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGClipPathElement/clipPathUnits)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGClipPathElement/clipPathUnits)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGClipPathElement/clipPathUnits)

## See also

- [clipPathUnits](../web-svg/Web-SVG-Reference-Attribute-clipPathUnits--1613a3398f.md)
- [clipPath](../web-svg/Web-SVG-Reference-Element-clipPath--cae613e8c3.md)
