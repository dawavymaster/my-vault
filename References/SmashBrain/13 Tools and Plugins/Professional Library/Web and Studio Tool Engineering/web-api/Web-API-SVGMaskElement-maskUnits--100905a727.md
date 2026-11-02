---
title: 'MDN — SVGMaskElement: maskUnits property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGMaskElement/maskUnits
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 16cb27dc2c2abf82fcfc7156691e13ad2f0870d889d20cea15a8f64899ef98a0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 186
---

# MDN — SVGMaskElement: maskUnits property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [maskUnits](../web-svg/Web-SVG-Reference-Attribute-maskUnits--95b31419a4.md) · [<mask>](../web-svg/Web-SVG-Reference-Element-mask--c937f72503.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGMaskElement/maskUnits) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgmaskelement/maskunits/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgmaskelement/maskunits/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SVGMaskElement.maskUnits`

## Reference text

The read-only **`maskUnits`** property of the [SVGMaskElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGMaskElement) interface reflects the [maskUnits](../web-svg/Web-SVG-Reference-Attribute-maskUnits--95b31419a4.md) attribute of a [mask](../web-svg/Web-SVG-Reference-Element-mask--c937f72503.md) element which defines the coordinate system to use for the mask of the element.

> [!NOTE]
> Although this property is read-only, it is merely a container for two values you can modify, [baseVal](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedEnumeration/baseVal) and [animVal](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedEnumeration/animVal).

## Value

An [SVGAnimatedEnumeration](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedEnumeration) representing the coordinate system. The possible values are defined in the [SVGUnitTypes](https://developer.mozilla.org/en-US/docs/Web/API/SVGUnitTypes) interface:

- `0` (`SVG_UNIT_TYPE_UNKNOWN`)
  - : The type is not one of the predefined types.
- `1` (`SVG_UNIT_TYPE_USERSPACEONUSE`)
  - : Corresponds to a value of `userSpaceOnUse` for the [maskUnits](../web-svg/Web-SVG-Reference-Attribute-maskUnits--95b31419a4.md) attribute and means that all coordinates inside the element refer to the user coordinate system as defined when the mask was created. It is the default value.
- `2` (`SVG_UNIT_TYPE_OBJECTBOUNDINGBOX`)
  - : Corresponds to a value of `objectBoundingBox` for the attribute and means that all coordinates inside the element are relative to the bounding box of the element the mask is applied to. It means that the origin of the coordinate system is the top left corner of the object bounding box and the width and height of the object bounding box are considered to have a length of 1 unit value.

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
  <svg
    viewBox="0 0 100 100"
    height="200"
    width="200"
    xmlns="http://www.w3.org/2000/svg">
    <mask
      id="mask1"
      maskUnits="userSpaceOnUse"
      x="20%"
      y="20%"
      width="60%"
      height="60%">
      <rect fill="black" x="0" y="0" width="100%" height="100%" />
      <circle fill="white" cx="50" cy="50" r="35" />
    </mask>

    <mask
      id="mask2"
      maskUnits="objectBoundingBox"
      x="20%"
      y="20%"
      width="60%"
      height="60%">
      <rect fill="black" x="0" y="0" width="100%" height="100%" />
      <circle fill="white" cx="50" cy="50" r="35" />
      <animate
        attributeName="maskUnits"
        values="objectBoundingBox;userSpaceOnUse"
        dur="1s"
        repeatCount="indefinite" />
    </mask>

    <!-- Some reference rect to materialized the mask -->
    <rect id="r1" x="0" y="0" width="45" height="45" />
    <rect id="r2" x="0" y="55" width="45" height="45" />
    <rect id="r3" x="55" y="55" width="45" height="45" />
    <rect id="r4" x="55" y="0" width="45" height="45" />

    <!-- The first 3 rect are masked with useSpaceOnUse units -->
    <use mask="url(#mask1)" href="#r1" fill="blue" />
    <use mask="url(#mask1)" href="#r2" fill="green" />
    <use mask="url(#mask1)" href="#r3" fill="yellow" />

    <!-- The last rect is masked with objectBoundingBox units -->
    <use mask="url(#mask2)" href="#r4" fill="lightblue" />
  </svg>
</div>
<pre id="log"></pre>
```

```js
const unitType = ["unknown", "userSpaceOnUse", "objectBoundingBox"];

const mask = document.getElementById("mask2");
const log = document.getElementById("log");

function displayLog() {
  const baseValue = unitType[mask.maskUnits.baseVal];
  const animValue = unitType[mask.maskUnits.animVal];
  log.textContent = `The top-right 'maskUnits.baseVal' coord system : ${baseValue}\n`;
  log.textContent += `The top-right 'maskUnits.animVal' coord system : ${animValue}`;
  requestAnimationFrame(displayLog);
}
displayLog();
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGMaskElement/maskUnits)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGMaskElement/maskUnits)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGMaskElement/maskUnits)

## See also

- [maskUnits](../web-svg/Web-SVG-Reference-Attribute-maskUnits--95b31419a4.md)
- [mask](../web-svg/Web-SVG-Reference-Element-mask--c937f72503.md)
