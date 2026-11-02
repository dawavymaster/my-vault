---
title: 'MDN — CSSFontFeatureValuesMap: [Symbol.iterator]() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesMap/Symbol.iterator
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 14df44b23cfeab5b575fcf9873267ee5da3bbebd169d6e1effdb2ccc78ce58ab
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 156
upstream_status:
- experimental
---

# MDN — CSSFontFeatureValuesMap: [Symbol.iterator]() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSFontFeatureValuesMap](Web-API-CSSFontFeatureValuesMap--894e3090a7.md) · [`@font-feature-values` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--font-feature-values--46a6ee02b0.md) · [Iterator](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) · [Iterator.prototypeSymbol.iterator()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator-Symbol-iterator--c7a118ceb6.md) · [Iteration protocols](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) · [Spread syntax (...)](../web-javascript/Web-JavaScript-Reference-Operators-Spread_syntax--70a72d0cb2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesMap/Symbol.iterator) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssfontfeaturevaluesmap/symbol.iterator/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssfontfeaturevaluesmap/symbol.iterator/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CSSFontFeatureValuesMap.@@iterator`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesMap/Symbol.iterator)

The **`[Symbol.iterator]()`** method of [CSSFontFeatureValuesMap](Web-API-CSSFontFeatureValuesMap--894e3090a7.md) interface implements the [iterable protocol](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) and allows built-in iterators to be consumed by most syntaxes expecting iterables, such as the [spread syntax](../web-javascript/Web-JavaScript-Reference-Operators-Spread_syntax--70a72d0cb2.md) and [for...of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for///of) loops. It returns the value of [`this`](../web-javascript/Web-JavaScript-Reference-Operators-this--623ce96d45.md), which is the iterator object itself.

## Syntax

```js-nolint
iterator[Symbol.iterator]()
```

### Parameters

None.

### Return value

The value of [`this`](../web-javascript/Web-JavaScript-Reference-Operators-this--623ce96d45.md), which is the iterator object itself.

## Examples

### Basic usage

The following example uses the built-in iterator of `CSSFontFeatureValuesMap` to log the values using a `for...of` loop. This example is using `@swash` but also works with other [feature value blocks](../web-css/Web-CSS-Reference-At-rules--font-feature-values--46a6ee02b0.md).

#### CSS

```css
@font-feature-values "MonteCarlo" {
  @swash {
    swishy: 1;
    swashy: 2;
  }
}
```

#### JavaScript

```js
// get the rules
const myRule = document.styleSheets[0].cssRules[0];
for (const value of myRule.swash.keys()) {
  console.log(value);
}
// Logs: "swishy", "swashy"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesMap/Symbol.iterator)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesMap/Symbol.iterator)

## See also

- [`Iterator.prototype[Symbol.iterator]()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator-Symbol-iterator--c7a118ceb6.md)
- [Iterator](../web-javascript/Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md)
