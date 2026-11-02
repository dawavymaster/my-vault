---
title: MDN — CSSUnparsedValue
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSUnparsedValue
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4fdb179f9f43303b6f54dc9ddf1997f8f547215072e58f2baf133b19a0e8bcec
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 512
---

# MDN — CSSUnparsedValue

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSImageValue](Web-API-CSSImageValue--1c55720565.md) · [CSSKeywordValue](Web-API-CSSKeywordValue--bfc7ba42ad.md) · [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) · [CSSStyleValue: parse() static method](Web-API-CSSStyleValue-parse_static--6598633f48.md) · [CSSStyleValue: toString() method](Web-API-CSSStyleValue-toString--f2bfcdb89d.md) · [CSSTransformValue](Web-API-CSSTransformValue--f07d411b16.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSUnparsedValue) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssunparsedvalue/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssunparsedvalue/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSUnparsedValue`

## Reference text

*[worker availability: see upstream page]*

The **`CSSUnparsedValue`** interface of the [CSS Typed Object Model API](Web-API-CSS_Object_Model--bfdc281145.md) represents a property value that can't be parsed into a more specific type — typically the value of a [custom property](../web-css/Web-CSS-Guides-Cascading_variables-Using_custom_properties--46efc5bf2c.md).

The object is an iterable that may contain string fragments and variable references.

The items can be accessed and set by index (`unparsedValue[0]`), and as an iterable it can be used with a [for...of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for///of) loop or the spread syntax.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSUnparsedValue)

## Constructor

- [CSSUnparsedValue()](https://developer.mozilla.org/en-US/docs/Web/API/CSSUnparsedValue/CSSUnparsedValue)
  - : Creates a new `CSSUnparsedValue` object.

## Instance properties

- [CSSUnparsedValue.length](https://developer.mozilla.org/en-US/docs/Web/API/CSSUnparsedValue/length) *[read-only]*
  - : Returns the number of items in the object.

## Instance methods

_Also inherits methods from its parent interface, [CSSStyleValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleValue)._

- [CSSUnparsedValue.entries()](https://developer.mozilla.org/en-US/docs/Web/API/CSSUnparsedValue/entries)
  - : Returns a new _array iterator_ that yields `[index, value]` pairs for each item in the object.
- [CSSUnparsedValue.forEach()](https://developer.mozilla.org/en-US/docs/Web/API/CSSUnparsedValue/forEach)
  - : Executes a provided function once for each item in the object.
- [CSSUnparsedValue.keys()](https://developer.mozilla.org/en-US/docs/Web/API/CSSUnparsedValue/keys)
  - : Returns a new _array iterator_ that yields the index of each item in the object.
- [CSSUnparsedValue.values()](https://developer.mozilla.org/en-US/docs/Web/API/CSSUnparsedValue/values)
  - : Returns a new _array iterator_ that yields each item in the object.

## Description

A `CSSUnparsedValue` instance is an iterable of items, where each item is either a string representing a fragment of CSS text that wasn't further parsed, or a [CSSVariableReferenceValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSVariableReferenceValue) object representing a [var()](../web-css/Web-CSS-Reference-Values-var--5d74ca948d.md) function in the value (if any were specified).

For example, given the custom property:

```css
--foo: 10px var(--bar, blue);
```

The `CSSUnparsedValue` for `--foo` has two items:

- `"10px "`: a plain string fragment.
- A `CSSVariableReferenceValue`: representing `var(--bar, blue)`, with its own [variable](https://developer.mozilla.org/en-US/docs/Web/API/CSSVariableReferenceValue/variable) (`"--bar"`) and [fallback](https://developer.mozilla.org/en-US/docs/Web/API/CSSVariableReferenceValue/fallback) (a nested `CSSUnparsedValue` for `blue`).

### Parsing a `CSSUnparsedValue` further

`CSSUnparsedValue` preserves the raw, unparsed text of a value: it doesn't interpret that text as a length, a color, or any other more specific type.

If you know what kind of value the text represents, you can parse it further using the static `parse()` method of the type you expect, such as [CSSNumericValue.parse()](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/parse_static) for a numeric value with a unit, or the more general [CSSStyleValue.parse()](Web-API-CSSStyleValue-parse_static--6598633f48.md), which additionally requires you to specify the target CSS property name.

These `parse()` methods take a CSS text string, not a `CSSUnparsedValue` object.
However since `CSSUnparsedValue` inherits the [CSSStyleValue.toString()](Web-API-CSSStyleValue-toString--f2bfcdb89d.md) stringifier, it can be passed directly wherever a string is expected.
Parsing throws a `SyntaxError` if the text doesn't match the syntax expected by the type you're parsing it as.

## Examples

### Creating, reading, and updating a `CSSUnparsedValue`

This example creates a `CSSUnparsedValue`, then reads its items via `length`, indexed access, and iteration, and finally updates one of the items by assigning to its index.

```js
const value = new CSSUnparsedValue(["1em", "#445566", "-45px"]);

console.log(value.length); // 3
console.log(value[0]); // "1em"

for (const fragment of value) {
  console.log(fragment);
}
// "1em"
// "#445566"
// "-45px"

value[0] = "2em";
console.log(value[0]); // "2em"
```

### Reading and parsing a custom property's value

A `CSSUnparsedValue` is what you get back when you read the value of a custom property from a [StylePropertyMapReadOnly](Web-API-StylePropertyMapReadOnly--e04c2d4314.md), since the browser cannot know in advance what kind of value the property holds.
This example reads the `--unit` custom property from an element's computed style map, then parses it into a [CSSUnitValue](Web-API-CSSUnitValue--933ef64299.md) using [CSSNumericValue.parse()](https://developer.mozilla.org/en-US/docs/Web/API/CSSNumericValue/parse_static).

```html
<button id="btn">Styled button</button>
```

```css
#btn {
  --unit: 1.2rem;
  padding: var(--unit);
}
```

```js
const styleMap = document.getElementById("btn").computedStyleMap();
const unit = styleMap.get("--unit");

console.log(unit); // CSSUnparsedValue {0: " 1.2rem", length: 1}
console.log(unit[0]); // " 1.2rem"

const parsedUnit = CSSNumericValue.parse(unit);
console.log(parsedUnit.value); // 1.2
console.log(parsedUnit.unit); // "rem"
```

See the [`CSSUnparsedValue` section](Web-API-CSS_Typed_OM_API-Guide--207bca4a54.md) of the _CSS Typed OM guide_ for more detail on this example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSUnparsedValue)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSUnparsedValue)

## See also

- [CSSVariableReferenceValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSVariableReferenceValue)
- [CSSImageValue](Web-API-CSSImageValue--1c55720565.md)
- [CSSKeywordValue](Web-API-CSSKeywordValue--bfc7ba42ad.md)
- [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md)
- [CSSPositionValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSPositionValue)
- [CSSTransformValue](Web-API-CSSTransformValue--f07d411b16.md)
- [Using the CSS Typed OM](Web-API-CSS_Typed_OM_API-Guide--207bca4a54.md)
- [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md)
