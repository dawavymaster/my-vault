---
title: MDN — CSSRule
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSRule
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 17c473ff07d0cc05f6336fc5b5c49e99a2a0350aa90baf3dee3cdd62e527dbb9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 179
---

# MDN — CSSRule

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSCounterStyleRule](Web-API-CSSCounterStyleRule--57e2e96389.md) · [CSSFontFeatureValuesRule](Web-API-CSSFontFeatureValuesRule--5ff49fe0c2.md) · [CSSFontPaletteValuesRule](Web-API-CSSFontPaletteValuesRule--402ebf54ef.md) · [CSSFunctionDeclarations](Web-API-CSSFunctionDeclarations--66cde73cd7.md) · [CSSKeyframesRule](Web-API-CSSKeyframesRule--3942b02b0d.md) · [CSSNestedDeclarations](Web-API-CSSNestedDeclarations--72697d2521.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSRule) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssrule/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssrule/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSRule`

## Reference text

The **`CSSRule`** interface represents a single CSS rule. There are several types of rules which inherit properties from `CSSRule`.

- [CSSGroupingRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSGroupingRule)
- [CSSStyleRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleRule)
- [CSSImportRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSImportRule)
- [CSSMediaRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSMediaRule)
- [CSSFontFaceRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFaceRule)
- [CSSFunctionDeclarations](Web-API-CSSFunctionDeclarations--66cde73cd7.md)
- [CSSPageRule](Web-API-CSSPageRule--43caab0b86.md)
- [CSSNamespaceRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSNamespaceRule)
- [CSSKeyframesRule](Web-API-CSSKeyframesRule--3942b02b0d.md)
- [CSSKeyframeRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSKeyframeRule)
- [CSSCounterStyleRule](Web-API-CSSCounterStyleRule--57e2e96389.md)
- [CSSSupportsRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSSupportsRule)
- [CSSFontFeatureValuesRule](Web-API-CSSFontFeatureValuesRule--5ff49fe0c2.md)
- [CSSFontPaletteValuesRule](Web-API-CSSFontPaletteValuesRule--402ebf54ef.md)
- [CSSLayerBlockRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSLayerBlockRule)
- [CSSLayerStatementRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSLayerStatementRule)
- [CSSPropertyRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSPropertyRule)
- [CSSNestedDeclarations](Web-API-CSSNestedDeclarations--72697d2521.md)
- [CSSViewTransitionRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSViewTransitionRule)

## Instance properties

The `CSSRule` interface specifies the properties common to all rules, while properties unique to specific rule types are specified in the more specialized interfaces for those rules' respective types.

- [CSSRule.cssText](https://developer.mozilla.org/en-US/docs/Web/API/CSSRule/cssText)
  - : Represents the textual representation of the rule, e.g., `"h1,h2 { font-size: 16pt }"` or `"@import 'url'"`. To access or modify parts of the rule (e.g., the value of "font-size" in the example) use the properties on the specialized interface for the rule's type (see above).
- [CSSRule.parentRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSRule/parentRule) *[read-only]*
  - : Returns the containing rule, otherwise `null`. E.g. if this rule is a style rule inside an [@media](../web-css/Web-CSS-Reference-At-rules--media--680d5f3b8d.md) block, the parent rule would be that [CSSMediaRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSMediaRule).
- [CSSRule.parentStyleSheet](https://developer.mozilla.org/en-US/docs/Web/API/CSSRule/parentStyleSheet) *[read-only]*
  - : Returns the [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) object for the style sheet that contains this rule
- [CSSRule.type](https://developer.mozilla.org/en-US/docs/Web/API/CSSRule/type) *[read-only]* *[deprecated]*
  - : Returns one of the Type constants to determine which type of rule is represented.

## Examples

References to a `CSSRule` may be obtained by looking at a [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md)'s `cssRules` list.

```js
let myRules = document.styleSheets[0].cssRules; // Returns a CSSRuleList
console.log(myRules);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSRule)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSRule)

## See also

- [Using dynamic styling information](Web-API-CSS_Object_Model-Using_dynamic_styling_information--60678c4eba.md)
