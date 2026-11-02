---
title: MDN — CSS Object Model (CSSOM)
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSS_Object_Model
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a14a13f9c1a0c25a633bc0b23ec640880d5bff67ad2e513ea277d451d6cd0c5d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 157
---

# MDN — CSS Object Model (CSSOM)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AnimationEvent](Web-API-AnimationEvent--b6f27cb49f.md) · [CSS](Web-API-CSS--1356f1370b.md) · [CSSCounterStyleRule](Web-API-CSSCounterStyleRule--57e2e96389.md) · [CSSFontFaceDescriptors](Web-API-CSSFontFaceDescriptors--a38fdb413c.md) · [CSSFontFeatureValuesMap](Web-API-CSSFontFeatureValuesMap--894e3090a7.md) · [CSSFontFeatureValuesRule](Web-API-CSSFontFeatureValuesRule--5ff49fe0c2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Object_Model) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/css_object_model/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/css_object_model/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- spec-urls: `['https://drafts.csswg.org/cssom/', 'https://drafts.csswg.org/cssom-view/', 'https://drafts.css-houdini.org/css-typed-om/']`

## Reference text

[MDN DefaultAPISidebar — CSSOM](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Object_Model)

The **CSS Object Model** is a set of APIs allowing the manipulation of CSS from JavaScript. It is much like the DOM, but for the CSS rather than the HTML. It allows users to read and modify CSS style dynamically.

The values of CSS are represented untyped, that is using [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) objects.

## Reference

- [AnimationEvent](Web-API-AnimationEvent--b6f27cb49f.md)
- [CaretPosition](https://developer.mozilla.org/en-US/docs/Web/API/CaretPosition)
- [CSS](Web-API-CSS--1356f1370b.md)
- [CSSConditionRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSConditionRule)
- [CSSCounterStyleRule](Web-API-CSSCounterStyleRule--57e2e96389.md)
- [CSSFontFaceDescriptors](Web-API-CSSFontFaceDescriptors--a38fdb413c.md)
- [CSSFontFaceRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFaceRule)
- [CSSFontFeatureValuesMap](Web-API-CSSFontFeatureValuesMap--894e3090a7.md)
- [CSSFontFeatureValuesRule](Web-API-CSSFontFeatureValuesRule--5ff49fe0c2.md)
- [CSSFunctionDeclarations](Web-API-CSSFunctionDeclarations--66cde73cd7.md)
- [CSSFunctionDescriptors](Web-API-CSSFunctionDescriptors--5e89877188.md)
- [CSSFunctionRule](Web-API-CSSFunctionRule--2b92dcd7ed.md)
- [CSSGroupingRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSGroupingRule)
- [CSSImportRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSImportRule)
- [CSSKeyframeRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSKeyframeRule)
- [CSSKeyframesRule](Web-API-CSSKeyframesRule--3942b02b0d.md)
- [CSSMarginRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSMarginRule)
- [CSSMediaRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSMediaRule)
- [CSSNamespaceRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSNamespaceRule)
- [CSSPageRule](Web-API-CSSPageRule--43caab0b86.md)
- [CSSPositionTryRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSPositionTryRule)
- [CSSPositionTryDescriptors](Web-API-CSSPositionTryDescriptors--e950dd3ddf.md)
- [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md)
- [CSSRuleList](Web-API-CSSRuleList--57b9f27c03.md)
- [CSSStartingStyleRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSStartingStyleRule)
- [CSSStyleDeclaration](Web-API-CSSStyleDeclaration--15c4761d27.md)
- [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md)
- [CSSStyleRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleRule)
- [CSSSupportsRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSSupportsRule)
- [CSSNestedDeclarations](Web-API-CSSNestedDeclarations--72697d2521.md)
- [FontFace](Web-API-FontFace--fe6f71f7fa.md)
- [FontFaceSet](Web-API-FontFaceSet--82dc585964.md)
- [FontFaceSetLoadEvent](https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSetLoadEvent)
- [MediaList](Web-API-MediaList--7e15f21003.md)
- [MediaQueryList](Web-API-MediaQueryList--fc68bb5536.md)
- [MediaQueryListEvent](https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryListEvent)
- [Screen](Web-API-Screen--917ff84eff.md)
- [StyleSheet](https://developer.mozilla.org/en-US/docs/Web/API/StyleSheet)
- [StyleSheetList](https://developer.mozilla.org/en-US/docs/Web/API/StyleSheetList)
- [TransitionEvent](Web-API-TransitionEvent--df0923b7a8.md)
- [VisualViewport](Web-API-VisualViewport--29d9bf0474.md)

Several other interfaces are also extended by the CSSOM-related specifications: [Document](Web-API-Document--50ea3a2869.md), [Window](Web-API-Window--0813be973f.md), [Element](Web-API-Element--269bf6482f.md), [HTMLElement](Web-API-HTMLElement--e83df8ee38.md), [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md), [Range](Web-API-Range--ab92e795b9.md), [MouseEvent](Web-API-MouseEvent--5b838f2f0a.md), and [SVGElement](Web-API-SVGElement--3f498e5b8b.md).

### CSS Typed Object Model

- [CSSImageValue](Web-API-CSSImageValue--1c55720565.md)
- [CSSKeywordValue](Web-API-CSSKeywordValue--bfc7ba42ad.md)
- [CSSMathClamp](Web-API-CSSMathClamp--56b53ae4dc.md)
- [CSSMathInvert](Web-API-CSSMathInvert--31d117ee0e.md)
- [CSSMathMax](Web-API-CSSMathMax--04ef9718b3.md)
- [CSSMathMin](Web-API-CSSMathMin--8c25312be7.md)
- [CSSMathNegate](Web-API-CSSMathNegate--8dda015f0c.md)
- [CSSMathProduct](Web-API-CSSMathProduct--ce564d8f31.md)
- [CSSMathSum](Web-API-CSSMathSum--a00f97c593.md)
- [CSSMathValue](Web-API-CSSMathValue--106e03b669.md)
- [CSSMatrixComponent](https://developer.mozilla.org/en-US/docs/Web/API/CSSMatrixComponent)
- [CSSNumericArray](Web-API-CSSNumericArray--2150ed415d.md)
- [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md)
- [CSSPerspective](https://developer.mozilla.org/en-US/docs/Web/API/CSSPerspective)
- [CSSPositionValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSPositionValue)
- [CSSRotate](Web-API-CSSRotate--f0ae8e976a.md)
- [CSSScale](https://developer.mozilla.org/en-US/docs/Web/API/CSSScale)
- [CSSSkew](https://developer.mozilla.org/en-US/docs/Web/API/CSSSkew)
- [CSSSkewX](https://developer.mozilla.org/en-US/docs/Web/API/CSSSkewX)
- [CSSSkewY](https://developer.mozilla.org/en-US/docs/Web/API/CSSSkewY)
- [CSSStyleValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleValue)
- [CSSTransformComponent](Web-API-CSSTransformComponent--afe9d9326c.md)
- [CSSTransformValue](Web-API-CSSTransformValue--f07d411b16.md)
- [CSSTranslate](https://developer.mozilla.org/en-US/docs/Web/API/CSSTranslate)
- [CSSUnitValue](Web-API-CSSUnitValue--933ef64299.md)
- [CSSUnparsedValue](Web-API-CSSUnparsedValue--f2fb6a9488.md)
- [CSSVariableReferenceValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSVariableReferenceValue)
- [StylePropertyMap](https://developer.mozilla.org/en-US/docs/Web/API/StylePropertyMap)
- [StylePropertyMapReadOnly](Web-API-StylePropertyMapReadOnly--e04c2d4314.md)

### Obsolete CSSOM interfaces *[deprecated]*

- [CSSPrimitiveValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSPrimitiveValue) *[deprecated]*
- [CSSValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSValue) *[deprecated]*
- [CSSValueList](https://developer.mozilla.org/en-US/docs/Web/API/CSSValueList) *[deprecated]*

## Tutorials

- [Determining the dimensions of elements](Web-API-CSS_Object_Model-Determining_the_dimensions_of_elements--69a95d5336.md)
- [Managing screen orientation](Web-API-CSS_Object_Model-Managing_screen_orientation--a7f0cdb9f0.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Object_Model)

## Browser compatibility

All these features have been added little by little over the years to the different browsers: it was a quite complex process that can't be summarized in a simple table. Please refer to the specific interfaces for its availability.

## See also

- [Document Object Model (DOM)](Web-API-Document_Object_Model--aeb1a18583.md)
- [Houdini APIs](Web-API-Houdini_APIs--160601f317.md)
