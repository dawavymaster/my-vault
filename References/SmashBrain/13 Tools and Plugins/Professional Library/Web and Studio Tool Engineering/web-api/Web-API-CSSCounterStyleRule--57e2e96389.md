---
title: MDN — CSSCounterStyleRule
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSCounterStyleRule
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 33cea943c44bc077ba8fb1e25055b1d557d0ad961d02d66ab47fd3a01ce38c70
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 388
---

# MDN — CSSCounterStyleRule

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md) · [CSS counter styles](../web-css/Web-CSS-Guides-Counter_styles--14e515aa8a.md) · [Using CSS counters](../web-css/Web-CSS-Guides-Counter_styles-Using_counters--f761d1b90a.md) · [At-rules](../web-css/Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) · [`@counter-style` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--counter-style--09535adf42.md) · [`additive-symbols` CSS at-rule descriptor](../web-css/Web-CSS-Reference-At-rules--counter-style-additive-symbols--d327afaeb0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSCounterStyleRule) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csscounterstylerule/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csscounterstylerule/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSCounterStyleRule`

## Reference text

The **`CSSCounterStyleRule`** interface represents an [@counter-style](../web-css/Web-CSS-Reference-At-rules--counter-style--09535adf42.md) [at-rule](../web-css/Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSCounterStyleRule)

## Instance properties

_This interface also inherits properties from its parent [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md)._

- [CSSCounterStyleRule.name](https://developer.mozilla.org/en-US/docs/Web/API/CSSCounterStyleRule/name)
  - : A string that contains the serialization of the [&lt;custom-ident&gt;](../web-css/Web-CSS-Reference-Values-custom-ident--632ccc44ab.md) defined as the `name` for the associated rule.
- [CSSCounterStyleRule.system](https://developer.mozilla.org/en-US/docs/Web/API/CSSCounterStyleRule/system)
  - : A string that contains the serialization of the [system](../web-css/Web-CSS-Reference-At-rules--counter-style-system--9273f33f24.md) descriptor defined for the associated rule. If the descriptor was not specified in the associated rule, the attribute returns an empty string.
- [CSSCounterStyleRule.symbols](https://developer.mozilla.org/en-US/docs/Web/API/CSSCounterStyleRule/symbols)
  - : A string that contains the serialization of the [symbols](../web-css/Web-CSS-Reference-At-rules--counter-style-symbols--a5fb6a2aee.md) descriptor defined for the associated rule. If the descriptor was not specified in the associated rule, the attribute returns an empty string.
- [CSSCounterStyleRule.additiveSymbols](https://developer.mozilla.org/en-US/docs/Web/API/CSSCounterStyleRule/additiveSymbols)
  - : A string that contains the serialization of the [additive-symbols](../web-css/Web-CSS-Reference-At-rules--counter-style-additive-symbols--d327afaeb0.md) descriptor defined for the associated rule. If the descriptor was not specified in the associated rule, the attribute returns an empty string.
- [CSSCounterStyleRule.negative](https://developer.mozilla.org/en-US/docs/Web/API/CSSCounterStyleRule/negative)
  - : A string that contains the serialization of the [negative](../web-css/Web-CSS-Reference-At-rules--counter-style-negative--3ab97d84cc.md) descriptor defined for the associated rule. If the descriptor was not specified in the associated rule, the attribute returns an empty string.
- [CSSCounterStyleRule.prefix](https://developer.mozilla.org/en-US/docs/Web/API/CSSCounterStyleRule/prefix)
  - : A string that contains the serialization of the [prefix](https://developer.mozilla.org/en-US/docs/Web/CSS/@counter-style/prefix) descriptor defined for the associated rule. If the descriptor was not specified in the associated rule, the attribute returns an empty string.
- [CSSCounterStyleRule.suffix](https://developer.mozilla.org/en-US/docs/Web/API/CSSCounterStyleRule/suffix)
  - : A string that contains the serialization of the [suffix](https://developer.mozilla.org/en-US/docs/Web/CSS/@counter-style/suffix) descriptor defined for the associated rule. If the descriptor was not specified in the associated rule, the attribute returns an empty string.
- [CSSCounterStyleRule.range](https://developer.mozilla.org/en-US/docs/Web/API/CSSCounterStyleRule/range)
  - : A string that contains the serialization of the [range](../web-css/Web-CSS-Reference-At-rules--counter-style-range--b8faeb3c5c.md) descriptor defined for the associated rule. If the descriptor was not specified in the associated rule, the attribute returns an empty string.
- [CSSCounterStyleRule.pad](https://developer.mozilla.org/en-US/docs/Web/API/CSSCounterStyleRule/pad)
  - : A string that contains the serialization of the [pad](../web-css/Web-CSS-Reference-At-rules--counter-style-pad--827dfe3433.md) descriptor defined for the associated rule. If the descriptor was not specified in the associated rule, the attribute returns an empty string.
- [CSSCounterStyleRule.speakAs](https://developer.mozilla.org/en-US/docs/Web/API/CSSCounterStyleRule/speakAs)
  - : A string that contains the serialization of the [speak-as](../web-css/Web-CSS-Reference-At-rules--counter-style-speak-as--f185867959.md) descriptor defined for the associated rule. If the descriptor was not specified in the associated rule, the attribute returns an empty string.
- [CSSCounterStyleRule.fallback](https://developer.mozilla.org/en-US/docs/Web/API/CSSCounterStyleRule/fallback)
  - : A string that contains the serialization of the [fallback](../web-css/Web-CSS-Reference-At-rules--counter-style-fallback--8a9b7aa94a.md) descriptor defined for the associated rule. If the descriptor was not specified in the associated rule, the attribute returns an empty string.

## Instance methods

_This interface doesn't implement any specific method but inherits methods from its parent [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md)._

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSCounterStyleRule)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSCounterStyleRule)

## See also

- [@counter-style](../web-css/Web-CSS-Reference-At-rules--counter-style--09535adf42.md)
- [CSS counter styles](../web-css/Web-CSS-Guides-Counter_styles--14e515aa8a.md) module
- [Using CSS counters](../web-css/Web-CSS-Guides-Counter_styles-Using_counters--f761d1b90a.md) guide
