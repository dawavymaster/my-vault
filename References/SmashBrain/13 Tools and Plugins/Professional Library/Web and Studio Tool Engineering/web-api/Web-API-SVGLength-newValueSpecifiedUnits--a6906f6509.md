---
title: 'MDN — SVGLength: newValueSpecifiedUnits() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGLength/newValueSpecifiedUnits
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c9307517ddce5d828110497ba2f048569676611416b2f003a955212335e3e40c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 187
---

# MDN — SVGLength: newValueSpecifiedUnits() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [SVGLength](Web-API-SVGLength--2a10c9d440.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGLength/newValueSpecifiedUnits) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svglength/newvaluespecifiedunits/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svglength/newvaluespecifiedunits/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.SVGLength.newValueSpecifiedUnits`

## Reference text

The `newValueSpecifiedUnits()` method of the [SVGLength](Web-API-SVGLength--2a10c9d440.md) interface resets the value as a number with an associated [unitType](https://developer.mozilla.org/en-US/docs/Web/API/SVGLength/unitType), thereby replacing the values for all of the attributes on the object.

## Syntax

```js-nolint
newValueSpecifiedUnits(unitType, valueInSpecifiedUnits)
```

### Parameters

- `unitType`
  - : A constant representing the unit type to which the length's value should be converted. This must be one of the constant values defined for the [unitType](https://developer.mozilla.org/en-US/docs/Web/API/SVGLength/unitType) property, with the exception of `SVG_LENGTHTYPE_UNKNOWN`.
    - `SVGLength.SVG_LENGTHTYPE_NUMBER`: convert to unitless number
    - `SVGLength.SVG_LENGTHTYPE_PERCENTAGE`: convert to percentage
    - `SVGLength.SVG_LENGTHTYPE_EMS`: convert to em units
    - `SVGLength.SVG_LENGTHTYPE_EXS`: convert to ex units
    - `SVGLength.SVG_LENGTHTYPE_PX`: convert to pixels
    - `SVGLength.SVG_LENGTHTYPE_CM`: convert to centimeters
    - `SVGLength.SVG_LENGTHTYPE_MM`: convert to millimeters
    - `SVGLength.SVG_LENGTHTYPE_IN`: convert to inches
    - `SVGLength.SVG_LENGTHTYPE_PT`: convert to points
    - `SVGLength.SVG_LENGTHTYPE_PC`: convert to picas

- `valueInSpecifiedUnits`
  - : The numeric factor for the length value, expressed in the specified unit type.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

This method may raise a [DOMException](Web-API-DOMException--e2b088cb9e.md) of one of the following types:

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if `unitType` is `SVG_LENGTHTYPE_UNKNOWN` or not a valid unit type constant.
- `NoModificationAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if [SVGLength](Web-API-SVGLength--2a10c9d440.md) corresponds to a read-only attribute or when the object itself is read-only.

## Examples

### Setting a length value with specific units

```js
// Get an SVGLength object
const svg = document.querySelector("svg");
const length = svg.createSVGLength();

// Set a new value with specific units
length.newValueSpecifiedUnits(SVGLength.SVG_LENGTHTYPE_NUMBER, 45);
console.log(length.valueInSpecifiedUnits); // Output: 45
console.log(length.unitType); // Output: 1 (SVG_LENGTHTYPE_NUMBER)
console.log(length.value); // The value converted to the user coordinate system

// Change the value to pixels
length.newValueSpecifiedUnits(SVGLength.SVG_LENGTHTYPE_PX, 100);
console.log(length.valueInSpecifiedUnits); // Output: 100
console.log(length.unitType); // Output: 5 (SVG_LENGTHTYPE_PX)
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGLength/newValueSpecifiedUnits)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGLength/newValueSpecifiedUnits)

## See also

- [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength)
