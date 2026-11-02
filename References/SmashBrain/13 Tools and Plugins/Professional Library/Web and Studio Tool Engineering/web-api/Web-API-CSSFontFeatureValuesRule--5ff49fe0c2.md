---
title: MDN — CSSFontFeatureValuesRule
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesRule
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 70203556d15d20be9e5973a6f3274489d48cf8753e23791e7029ef5ca82576f3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 351
---

# MDN — CSSFontFeatureValuesRule

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSFontFeatureValuesMap](Web-API-CSSFontFeatureValuesMap--894e3090a7.md) · [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md) · [OpenType font features](../web-css/Web-CSS-Guides-Fonts-OpenType_fonts--401d541763.md) · [At-rules](../web-css/Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) · [`@font-feature-values` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--font-feature-values--46a6ee02b0.md) · [`font-variant-alternates` CSS property](../web-css/Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesRule) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssfontfeaturevaluesrule/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssfontfeaturevaluesrule/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSFontFeatureValuesRule`

## Reference text

The **`CSSFontFeatureValuesRule`** interface represents an [@font-feature-values](../web-css/Web-CSS-Reference-At-rules--font-feature-values--46a6ee02b0.md) [at-rule](../web-css/Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md). The values of its instance properties can be accessed with the [`CSSFontFeatureValuesMap`](Web-API-CSSFontFeatureValuesMap--894e3090a7.md) interface.

`@font-feature-values` allows developers to associate, for a given font face, a human-readable name with a numeric index that controls a particular [OpenType font feature](../web-css/Web-CSS-Guides-Fonts-OpenType_fonts--401d541763.md).
For features that select alternative glyphs (stylistic, styleset, character-variant, swash, ornament or annotation), the [font-variant-alternates](../web-css/Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md) property can then reference the human-readable name in order to apply the associated feature.
This is convenient, because it allows the same name to be used of represent a set of alternative glyphs across a number of fonts.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesRule)

## Instance properties

_Inherits properties from its ancestor [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md)._

- [CSSFontFeatureValuesRule.annotation](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesRule/annotation) *[read-only]* *[experimental]*
  - : A user-defined value definition and value that applies an alternate annotation of the font.
- [CSSFontFeatureValuesRule.characterVariant](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesRule/characterVariant) *[read-only]* *[experimental]*
  - : A user-defined value definition and value that applies stylistic alternatives for characters of the font.
- [CSSFontFeatureValuesRule.fontFamily](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesRule/fontFamily)
  - : A string that identifies the font family this rule applies to.
- [CSSFontFeatureValuesRule.ornaments](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesRule/ornaments) *[read-only]* *[experimental]*
  - : A user-defined value definition and value that applies alternative ornaments of the font.
- [CSSFontFeatureValuesRule.styleset](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesRule/styleset) *[read-only]* *[experimental]*
  - : A user-defined value definition and value that applies alternate style sets of the font.
- [CSSFontFeatureValuesRule.stylistic](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesRule/stylistic) *[read-only]* *[experimental]*
  - : A user-defined value definition and value that applies alternative glyphs of the font.
- [CSSFontFeatureValuesRule.swash](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesRule/swash) *[read-only]* *[experimental]*
  - : A user-defined value definition and value that applies alternative swashes of the font.

## Instance methods

_Inherits methods from its ancestor [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md)._

## Examples

### Read font family

In this example, we declare two [@font-feature-values](../web-css/Web-CSS-Reference-At-rules--font-feature-values--46a6ee02b0.md) one for the _Font One_ font family, and the other for _Font Two_.
In both declarations we define that the name "nice-style" can be used to represent the styleset alternate glyphs for both of the fonts, specifying the index for that alternate in each font family.
The alternate glyphs are then applied for any `.nice-look` class, using [font-variant-alternates](../web-css/Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md) and passing the name to the [`styleset()`](../web-css/Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md) function.

We then use the CSSOM to read these declaration as `CSSFontFeatureValuesRule` instances, displaying them into the log.

#### CSS

```css
/* At-rule for "nice-style" in Font One */
@font-feature-values Font One {
  @styleset {
    nice-style: 12; /* name used to represent the alternate set of glyphs at index 12 */
  }
}

/* At-rule for "nice-style" in Font Two */
@font-feature-values Font Two {
  @styleset {
    nice-style: 4;
  }
}

/* Apply the at-rules with a single declaration */
.nice-look {
  font-variant-alternates: styleset(
    nice-style
  ); /* name selects different index for same alternate in different fonts */
}
```

```html hidden
<pre id="log"></pre>
```

```css hidden
#log {
  height: 40px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

#### JavaScript

```js
const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

```js
const rules = document.getElementById("css-output").sheet.cssRules;

const fontOne = rules[0]; // A CSSFontFeatureValuesRule
log(`The 1st '@font-feature-values' family: "${fontOne.fontFamily}".`);

const fontTwo = rules[1]; // Another CSSFontFeatureValuesRule
log(`The 2nd '@font-feature-values' family: "${fontTwo.fontFamily}"`);
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesRule)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesRule)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFeatureValuesRule)

## See also

- [@font-feature-values](../web-css/Web-CSS-Reference-At-rules--font-feature-values--46a6ee02b0.md)
