---
title: MDN — CSSFontFeatureValuesMap
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesMap
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bbbf5d1fe0eb1fef667868d70412e9ccd90766d369e114ee27a41b9ebc1673d4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 571
upstream_status:
- experimental
---

# MDN — CSSFontFeatureValuesMap

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSFontFeatureValuesMap: Symbol.iterator() method](Web-API-CSSFontFeatureValuesMap-Symbol-iterator--42d6d85d36.md) · [CSSFontFeatureValuesRule](Web-API-CSSFontFeatureValuesRule--5ff49fe0c2.md) · [CSS Object Model (CSSOM)](Web-API-CSS_Object_Model--bfdc281145.md) · [`@font-feature-values` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--font-feature-values--46a6ee02b0.md) · [`font-variant-alternates` CSS property](../web-css/Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md) · [Map](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesMap) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssfontfeaturevaluesmap/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssfontfeaturevaluesmap/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSFontFeatureValuesMap`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesMap)

The **`CSSFontFeatureValuesMap`** interface of the [CSS Object Model (CSSOM)](Web-API-CSS_Object_Model--bfdc281145.md) represents an iterable and read-only set of the [CSSFontFeatureValuesRule](Web-API-CSSFontFeatureValuesRule--5ff49fe0c2.md) properties, such as [`swash`](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesRule/swash), [`annotation`](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesRule/annotation), [`ornaments`](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesRule/ornaments), etc.

A `CSSFontFeatureValuesMap` instance is a read-only [Map-like object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md), in which each key is the user-defined name used to reference a font feature, and the corresponding value is the index for the font feature within the font.

## Instance properties

- [CSSFontFeatureValuesMap.size](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesMap/size) *[experimental]*
  - : Returns a positive integer containing the size of the `CSSFontFeatureValuesMap` object.

## Instance methods

- [CSSFontFeatureValuesMap.clear()](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesMap/clear) *[experimental]*
  - : Removes all declarations in the `CSSFontFeatureValuesMap`.
- [CSSFontFeatureValuesMap.delete()](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesMap/delete) *[experimental]*
  - : Removes the CSS declaration with the given property in the `CSSFontFeatureValuesMap`.
- [CSSFontFeatureValuesMap.entries()](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesMap/entries) *[experimental]*
  - : Returns a new [map iterator](Web-API-CSSFontFeatureValuesMap-Symbol-iterator--42d6d85d36.md) object that contains the `[key, value]` pairs for each declaration in this `CSSFontFeatureValuesMap` in insertion order.
- [CSSFontFeatureValuesMap.forEach()](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesMap/forEach) *[experimental]*
  - : Executes a provided function once per each key/value pair in this `CSSFontFeatureValuesMap` in insertion order.
- [CSSFontFeatureValuesMap.get()](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesMap/get) *[experimental]*
  - : Returns value corresponding to the key in this `CSSFontFeatureValuesMap`, or `undefined` if there is none.
- [CSSFontFeatureValuesMap.has()](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesMap/has) *[experimental]*
  - : Returns a boolean indicating whether an entry with the specified key exists in this `CSSFontFeatureValuesMap` or not.
- [CSSFontFeatureValuesMap.keys()](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesMap/keys) *[experimental]*
  - : Returns a new [map iterator](Web-API-CSSFontFeatureValuesMap-Symbol-iterator--42d6d85d36.md) object that contains the `key` for each declaration in this `CSSFontFeatureValuesMap` in insertion order.
- [CSSFontFeatureValuesMap.set()](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesMap/set) *[experimental]*
  - : Adds a new entry with a specified key and value to this `CSSFontFeatureValuesMap`, or updates an existing entry if the key already exists.
- [CSSFontFeatureValuesMap.values()](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesMap/values) *[experimental]*
  - : Returns a new [map iterator](Web-API-CSSFontFeatureValuesMap-Symbol-iterator--42d6d85d36.md) object that contains the `value` for each declaration in this `CSSFontFeatureValuesMap` in insertion order.
- [`CSSFontFeatureValuesMap.[Symbol.iterator]()`](Web-API-CSSFontFeatureValuesMap-Symbol-iterator--42d6d85d36.md)
  - : Returns the iterator object itself. This allows iterator objects to also be iterable.

## Examples

### Logging user-defined names

This example shows how you can log the user-defined names (and their mapped index) stored in a `CSSFontFeatureValuesMap` (for particular `CSSFontFeatureValuesRule` properties).

#### CSS

First we declare a [@font-feature-values](../web-css/Web-CSS-Reference-At-rules--font-feature-values--46a6ee02b0.md) for the _Font One_ font family.
This includes the declaration of the names "nice-style" and "odd-style" that can be used to represent the `styleset` alternate glyphs for _Font One_ and specify the index values for those alternates.
It also includes the declaration of the name "swishy" that can be used to represent the `swash` alternate glyphs for _Font One_ and specify the index for that alternate.

The "nice-style" alternate glyphs are then applied for any `.nice-look` class, using [font-variant-alternates](../web-css/Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md) property and passing the name to the [`styleset()`](../web-css/Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md) function.
The same is done for the name "swishy" for the `swash` alternate glyphs, which is then passed to the [`swash()`](../web-css/Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md) function.
The "odd-style" glyphs are not used (they are just added to demonstrate that multiple values may be defined in the map.)

```css
/* At-rule for "nice-style", "odd-style", and "swishy" in Font One */
@font-feature-values Font One {
  @styleset {
    nice-style: 12; /* name used to represent the alternate set of glyphs at index 12 */
    odd-style: 10; /* name used to represent the alternate set of glyphs at index 10 */
  }
  @swash {
    swishy: 1; /* name used to represent the alternate set of glyphs at index 1 */
  }
}

/* Apply the at-rules to the appropriate selectors */
.nice-look {
  font-variant-alternates: styleset(nice-style);
}
.swoosh {
  font-variant-alternates: swash(swishy);
}
```

```html hidden
<pre id="log"></pre>
```

```css hidden
#log {
  height: 100px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

#### JavaScript

The code below finds the corresponding `CSSFontFeatureValuesRule` for the CSS `@font-feature-values` at-rule added above.
It then iterates the values of the `styleset` and `swash` properties, which are represented by `CSSFontFeatureValuesMap` instances, using the [`forEach()`](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesMap/forEach) method.
On each step it logs the user-defined names and index values.

```js
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

```js
const rules = document.querySelector("#css-output").sheet.cssRules;
const fontOne = rules[0]; // A CSSFontFeatureValuesRule
if (fontOne.styleset) {
  // styleset property is supported
  log(
    "The user has defined the following name(s)/index(s) for CSSFontFeatureValuesRule.styleset:",
  );
  fontOne.styleset.forEach((value, key) => log(` ${key} : ${value}`));
} else {
  log("Browser does not support CSSFontFeatureValuesMap.styleset property.");
}

if (fontOne.swash) {
  log(
    "The user has defined the following name(s)/index(s) for CSSFontFeatureValuesRule.swash:",
  );
  fontOne.swash.forEach((value, key) => log(` ${key} : ${value}`));
} else {
  log("Browser does not support CSSFontFeatureValuesMap.swash property.");
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesMap)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesMap)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesMap)

## See also

- [@font-feature-values](../web-css/Web-CSS-Reference-At-rules--font-feature-values--46a6ee02b0.md)
