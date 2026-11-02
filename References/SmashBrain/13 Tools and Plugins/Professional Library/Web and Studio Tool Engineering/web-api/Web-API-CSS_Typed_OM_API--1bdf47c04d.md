---
title: MDN — CSS Typed Object Model API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSS_Typed_OM_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 28d913d243edff16779f2d2bf299960150cc5f71f26e6ea34ef7f508959938ed
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 833
---

# MDN — CSS Typed Object Model API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSImageValue](Web-API-CSSImageValue--1c55720565.md) · [CSSKeywordValue](Web-API-CSSKeywordValue--bfc7ba42ad.md) · [CSSKeywordValue: CSSKeywordValue() constructor](Web-API-CSSKeywordValue-CSSKeywordValue--9e83db16e9.md) · [CSSMathClamp](Web-API-CSSMathClamp--56b53ae4dc.md) · [CSSMathInvert](Web-API-CSSMathInvert--31d117ee0e.md) · [CSSMathMax](Web-API-CSSMathMax--04ef9718b3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Typed_OM_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/css_typed_om_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/css_typed_om_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.CSSStyleValue', 'api.StylePropertyMap', 'api.CSSUnparsedValue', 'api.CSSKeywordValue']`

## Reference text

[MDN DefaultAPISidebar — CSS Typed Object Model API](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Typed_OM_API)

The CSS Typed Object Model API simplifies CSS property manipulation by exposing CSS values as typed JavaScript objects rather than strings. This not only simplifies CSS manipulation, but also lessens the negative impact on performance as compared to [HTMLElement.style](Web-API-HTMLElement-style--e3fa4f3b49.md).

Generally, CSS values can be read and written in JavaScript as strings, which can be slow and cumbersome. CSS Typed Object Model API provides interfaces to interact with underlying values, by representing them with specialized JS objects that can be manipulated and understood more easily and more reliably than string parsing and concatenation. This is easier for authors (for example, numeric values are reflected with actual JS numbers, and have unit-aware mathematical operations defined for them). It is also generally faster, as values can be directly manipulated and then cheaply translated back into underlying values without having to both build and parse strings of CSS.

CSS Typed OM both allows for the performant manipulation of values assigned to CSS properties while enabling maintainable code that is both more understandable and easier to write.

## Interfaces

### `CSSStyleValue`

The [CSSStyleValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleValue) interface of the CSS Typed Object Model API is the base class of all CSS values accessible through the Typed OM API. An instance of this class may be used anywhere a string is expected.

- [CSSStyleValue.parse()](Web-API-CSSStyleValue-parse_static--6598633f48.md)
  - : Method that allows `CSSNumericValue` to be constructed from a CSS string. It sets a specific CSS property to the specified values and returns the first value as a `CSSStyleValue` object.
- [CSSStyleValue.parseAll()](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleValue/parseAll_static)
  - : Method that sets all occurrences of a specific CSS property to the specified value and returns an array of `CSSStyleValue` objects, each containing one of the supplied values.

### `StylePropertyMap`

The [StylePropertyMap](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMap) interface of the CSS Typed Object Model API provides a representation of a CSS declaration block that is an alternative to `CSSStyleDeclaration`.

- [StylePropertyMap.set()](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMap/set)
  - : Method that changes the CSS declaration with the given property to the value given.
- [StylePropertyMap.append()](Web-API-StylePropertyMap-append--cc4c3add61.md)
  - : Method that adds a new CSS declaration to the `StylePropertyMap` with the given property and value.
- [StylePropertyMap.delete()](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMap/delete)
  - : Method that removes the CSS declaration with the given property from the `StylePropertyMap`.
- [StylePropertyMap.clear()](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMap/clear)
  - : Method that removes all declarations in the `StylePropertyMap`.

### `CSSUnparsedValue`

The [CSSUnparsedValue](Web-API-CSSUnparsedValue--f2fb6a9488.md) interface of the CSS Typed Object Model API represents property values that reference custom properties. It consists of a list of string fragments and variable references.

- [CSSUnparsedValue()](https://developer.mozilla.org/en-US/docs/Web/API/CSSUnparsedValue/CSSUnparsedValue) constructor
  - : Creates a new `CSSUnparsedValue` object which represents property values that reference custom properties.
- [CSSUnparsedValue.entries()](https://developer.mozilla.org/en-US/docs/Web/API/CSSUnparsedValue/entries)
  - : Method returning an array of a given object's own enumerable property `[key, value]` pairs in the same order as that provided by a `for...in` loop (the difference being that a for-in loop enumerates properties in the prototype chain as well).
- [CSSUnparsedValue.forEach()](https://developer.mozilla.org/en-US/docs/Web/API/CSSUnparsedValue/forEach)
  - : Method executing a provided function once for each element of the `CSSUnparsedValue`.
- [CSSUnparsedValue.keys()](https://developer.mozilla.org/en-US/docs/Web/API/CSSUnparsedValue/keys)
  - : Method returning a new _array iterator_ object that contains the keys for each index in the array.

### `CSSKeywordValue` Serialization

The [CSSKeywordValue](Web-API-CSSKeywordValue--bfc7ba42ad.md) interface of the CSS Typed Object Model API creates an object to represent CSS keywords and other identifiers.

- [CSSKeywordValue()](Web-API-CSSKeywordValue-CSSKeywordValue--9e83db16e9.md) constructor
  - : Constructor creates a new [CSSKeywordValue()](Web-API-CSSKeywordValue-CSSKeywordValue--9e83db16e9.md) object which represents CSS keywords and other identifiers.
- [CSSKeywordValue.value()](https://developer.mozilla.org/en-US/docs/Web/API/CSSKeywordValue/value)
  - : Property of the `CSSKeywordValue` interface returning or setting the value of the `CSSKeywordValue`.

## CSSStyleValue Interfaces

[CSSStyleValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleValue) is the base class through which all CSS values are expressed. Subclasses include:

- [CSSImageValue](Web-API-CSSImageValue--1c55720565.md)
  - : An interface representing values for properties that take an image, for example [background-image](../web-css/Web-CSS-Reference-Properties-background-image--c0ca0e4545.md), [list-style-image](../web-css/Web-CSS-Reference-Properties-list-style-image--8af21a7c54.md), or [border-image-source](https://developer.mozilla.org/en-US/docs/Web/CSS/border-image-source).
- [CSSKeywordValue](Web-API-CSSKeywordValue--bfc7ba42ad.md)
  - : An interface which creates an object to represent CSS keywords and other identifiers. When used where a string is expected, it will return the value of `CSSKeyword.value`.
- [CSSMathValue](Web-API-CSSMathValue--106e03b669.md)
  - : A tree of subclasses representing numeric values that are more complicated than a single value and unit, including:
    - [CSSMathMax](Web-API-CSSMathMax--04ef9718b3.md) - represents the CSS [max()](../web-css/Web-CSS-Reference-Values-max--d4ae5c5429.md) function.
    - [CSSMathMin](Web-API-CSSMathMin--8c25312be7.md) - represents the CSS [min()](../web-css/Web-CSS-Reference-Values-min--9752f840bf.md) function.
    - [CSSMathClamp](Web-API-CSSMathClamp--56b53ae4dc.md) - represents the CSS [clamp()](../web-css/Web-CSS-Reference-Values-clamp--d7af24e866.md) function.
    - [CSSMathNegate](Web-API-CSSMathNegate--8dda015f0c.md) - negates the value passed into it.
    - [CSSMathInvert](Web-API-CSSMathInvert--31d117ee0e.md) - represents a CSS [calc()](../web-css/Web-CSS-Reference-Values-calc--245cca13e0.md) value used as `calc(1 / <value>)`. This type is used internally by [div()](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/div), to create an appropriate [CSSMathProduct](Web-API-CSSMathProduct--ce564d8f31.md).
    - [CSSMathProduct](Web-API-CSSMathProduct--ce564d8f31.md) - represents the result obtained by calling [mul()](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/mul) or [div()](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/div) on [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md).
    - [CSSMathSum](Web-API-CSSMathSum--a00f97c593.md) - represents the result obtained by calling [add()](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/add), [sub()](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/sub), or [toSum()](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/toSum) on [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md).

- [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md)
  - : An interface representing operations that all numeric values can perform, including:
    - [CSSNumericValue.add](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/add) - Adds supplied numbers to the `CSSNumericValue`.
    - [CSSNumericValue.sub](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/sub) - Subtracts supplied numbers to the `CSSNumericValue`.
    - [CSSNumericValue.mul](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/mul) - Multiplies supplied numbers to the `CSSNumericValue`.
    - [CSSNumericValue.div](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/div) - Divides the `CSSNumericValue` by the supplied value, throwing an error if `0`.
    - [CSSNumericValue.min](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/min) - Returns the minimum value passed
    - [CSSNumericValue.max](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/max) - Returns the maximum value passed
    - [CSSNumericValue.equals](Web-API-CSSNumericValue-equals--0058408d0a.md) - Returns `true` if every value passed is the same as the `CSSNumericValue`, written with the same values and units, and `false` otherwise
    - [CSSNumericValue.to](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/to) - Converts `value` into another one with the specified _unit._
    - [CSSNumericValue.toSum](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/toSum)
    - [CSSNumericValue.type](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/type)
    - [CSSNumericValue.parse](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/parse_static) - Returns a number parsed from a CSS string

- [CSSPositionValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSPositionValue)
  - : Represents values for properties that take a position, for example object-position.
- [CSSTransformValue](Web-API-CSSTransformValue--f07d411b16.md)
  - : An interface representing a list of [transform](../web-css/Web-CSS-Reference-Properties-transform--5b65cb0acf.md) list values. They "contain" one or more [CSSTransformComponent](Web-API-CSSTransformComponent--afe9d9326c.md)s, which represent individual `transform` function values.
- [CSSUnitValue](Web-API-CSSUnitValue--933ef64299.md)
  - : An interface representing numeric values that can be represented as a single unit, or a named number and percentage.
- [CSSUnparsedValue](Web-API-CSSUnparsedValue--f2fb6a9488.md)
  - : Represents property values that reference [custom properties](../web-css/Web-CSS-Reference-Properties--bc5a3da729.md). It consists of a list of string fragments and variable references.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Typed_OM_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Typed_OM_API)

## See also

- [CSS Painting API](Web-API-CSS_Painting_API--b1974a3ce8.md)
- [Using the CSS Typed Object Model](Web-API-CSS_Typed_OM_API-Guide--207bca4a54.md)
- [CSS Houdini](Web-API-Houdini_APIs--160601f317.md)
