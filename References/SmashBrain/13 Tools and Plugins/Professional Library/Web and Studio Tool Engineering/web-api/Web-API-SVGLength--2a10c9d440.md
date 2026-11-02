---
title: MDN — SVGLength
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGLength
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 72d6766e959c041f420afa7874db308ab0884506333df189942d2988059c7d00
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 297
---

# MDN — SVGLength

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGLength: newValueSpecifiedUnits() method](Web-API-SVGLength-newValueSpecifiedUnits--a6906f6509.md) · [Content type](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGLength) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svglength/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svglength/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SVGLength`

## Reference text

The **`SVGLength`** interface correspond to the [\<length>](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md) basic data type.

An `SVGLength` object can be designated as read only, which means that attempts to modify the object will result in an exception being thrown.

## Instance properties

- [unitType](https://developer.mozilla.org/en-US/docs/Web/API/SVGLength/unitType) *[read-only]*
  - : The type of the value as specified by one of the `SVG_LENGTHTYPE_*` constants defined on this interface.
- [value](https://developer.mozilla.org/en-US/docs/Web/API/SVGLength/value)
  - : The value as a floating point value, in user units.
- [valueAsString](https://developer.mozilla.org/en-US/docs/Web/API/SVGLength/valueAsString)
  - : The value as a string value, in the units expressed by `unitType`.
- [valueInSpecifiedUnits](https://developer.mozilla.org/en-US/docs/Web/API/SVGLength/valueInSpecifiedUnits)
  - : The value as a floating point value, in the units expressed by `unitType`.

## Instance methods

- [convertToSpecifiedUnits()](https://developer.mozilla.org/en-US/docs/Web/API/SVGLength/convertToSpecifiedUnits)
  - : Preserve the same underlying stored value, but reset the stored unit identifier to the given `unitType`.
- [newValueSpecifiedUnits()](Web-API-SVGLength-newValueSpecifiedUnits--a6906f6509.md)
  - : Reset the value as a number with an associated `unitType`, thereby replacing the values for all of the attributes on the object.

## Static properties

- `SVG_LENGTHTYPE_UNKNOWN` (0)
  - : The unit type is not one of predefined unit types. It is invalid to attempt to define a new value of this type or to attempt to switch an existing value to this type.
- `SVG_LENGTHTYPE_NUMBER` (1)
  - : No unit type was provided (i.e., a unitless value was specified), which indicates a value in user units.
- `SVG_LENGTHTYPE_PERCENTAGE` (2)
  - : A percentage value was specified.
- `SVG_LENGTHTYPE_EMS` (3)
  - : A value was specified using the `em` units.
- `SVG_LENGTHTYPE_EXS` (4)
  - : A value was specified using the `ex` units.
- `SVG_LENGTHTYPE_PX` (5)
  - : A value was specified using the `px` units.
- `SVG_LENGTHTYPE_CM` (6)
  - : A value was specified using the `cm` units.
- `SVG_LENGTHTYPE_MM` (7)
  - : A value was specified using the `mm` units.
- `SVG_LENGTHTYPE_IN` (8)
  - : A value was specified using the `in` units.
- `SVG_LENGTHTYPE_PT` (9)
  - : A value was specified using the `pt` units.
- `SVG_LENGTHTYPE_PC` (10)
  - : A value was specified using the `pc` units.

## Example

```xml
<svg height="200" onload="start();" version="1.1" width="200" xmlns="http://www.w3.org/2000/svg">
  <script><![CDATA[
function start() {
  const rect = document.getElementById("myRect");
  const val = rect.x.baseVal;

  // read x in pixel and cm units
  console.log(
    `value: ${val.value}, valueInSpecifiedUnits: ${val.valueInSpecifiedUnits} (${val.unitType}), valueAsString: ${val.valueAsString}`,
  );

  // set x = 20pt and read it out in pixel and pt units
  val.newValueSpecifiedUnits(SVGLength.SVG_LENGTHTYPE_PT, 20);
  console.log(
    `value: ${val.value}, valueInSpecifiedUnits: ${val.valueInSpecifiedUnits} (${val.unitType}), valueAsString: ${val.valueAsString}`,
  );

  // convert x = 20pt to inches and read out in pixel and inch units
  val.convertToSpecifiedUnits(SVGLength.SVG_LENGTHTYPE_IN);
  console.log(
    `value: ${val.value}, valueInSpecifiedUnits: ${val.valueInSpecifiedUnits} (${val.unitType}), valueAsString: ${val.valueAsString}`,
  );
}
]]></script>
  <rect id="myRect"
        x="1cm" y="1cm"
        fill="green" stroke="black" stroke-width="1"
        width="1cm" height="1cm"
  />
</svg>
```

Results on a desktop monitor (pixel units will be dpi-dependent):

```plain
value: 37.7952766418457, valueInSpecifiedUnits: 6: 1, valueAsString: 1cm
value: 26.66666603088379, valueInSpecifiedUnits 9: 20, valueAsString: 20pt
value: 26.66666603088379, valueInSpecifiedUnits 8: 0.277777761220932, valueAsString: 0.277778in
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGLength)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGLength)
