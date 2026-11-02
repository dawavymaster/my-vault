---
title: MDN — CSS custom functions and mixins
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Custom_functions_and_mixins
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 86b3c3b3f3105fea31b091a11d6bbc0cd0ed12671fa5673ea3344dbec417fcd5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 274
---

# MDN — CSS custom functions and mixins

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSFunctionDeclarations](../web-api/Web-API-CSSFunctionDeclarations--66cde73cd7.md) · [CSSFunctionDescriptors](../web-api/Web-API-CSSFunctionDescriptors--5e89877188.md) · [CSSFunctionRule](../web-api/Web-API-CSSFunctionRule--2b92dcd7ed.md) · [Using CSS custom functions](Web-CSS-Guides-Custom_functions_and_mixins-Using_custom_functions--3610d2e9cc.md) · [CSS values and units](Web-CSS-Guides-Values_and_units--907911575e.md) · [`@function` CSS at-rule](Web-CSS-Reference-At-rules--function--8f78c6ac1e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Custom_functions_and_mixins) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/custom_functions_and_mixins/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/custom_functions_and_mixins/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/css-mixins-1/`

## Reference text

The **CSS custom functions and mixins** module allows developers to create reusable blocks of CSS code that can accept arguments, contain complex logic (defined using features such as CSS [if()](Web-CSS-Reference-Values-if--e4f2759e8b.md) functions and [@media](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) at-rules), and return values based on that logic.

CSS custom functions are defined in [@function](Web-CSS-Reference-At-rules--function--8f78c6ac1e.md) at-rules and called using [&lt;dashed-function&gt;](Web-CSS-Reference-Values-dashed-function--8ca26bc1f5.md) syntax, which looks very similar to [CSS custom property](Web-CSS-Reference-Properties--bc5a3da729.md) syntax except that it includes parentheses at the end containing arguments (for example, `--my-function(30px, 3)`). CSS custom functions can be called within any property value, and will return a value based on the arguments passed into the function and the logic inside it.

CSS mixins are defined in `@mixin` at-rules and applied using `@apply` at-rules nested inside rulesets. CSS mixins define a set of properties that can be reused inside multiple rulesets and customized with arguments and logic.

CSS custom functions and mixins can be assigned optional data types for their arguments and return values, to restrict the values passed into them and returned from them.

> [!NOTE]
> Currently, only CSS custom functions have browser support. CSS mixins are not currently supported in any browser.

## Reference

### At-rules and descriptors

- [@function](Web-CSS-Reference-At-rules--function--8f78c6ac1e.md)
  - [result](https://developer.mozilla.org/en-US/docs/Web/CSS/@function#result)

The CSS custom functions and mixins module also introduces the `@mixin`, `@apply`, `@contents`, and `@env` at-rules. Currently, no browsers support these features.

### Data types and values

- [dashed-function](Web-CSS-Reference-Values-dashed-function--8ca26bc1f5.md)

### Functions

- [type](Web-CSS-Reference-Values-type--a1da9b3e8b.md)

### Interfaces

- [CSSFunctionRule](../web-api/Web-API-CSSFunctionRule--2b92dcd7ed.md)
- [CSSFunctionDeclarations](../web-api/Web-API-CSSFunctionDeclarations--66cde73cd7.md)
- [CSSFunctionDescriptors](../web-api/Web-API-CSSFunctionDescriptors--5e89877188.md)

## Guides

- [Using CSS custom functions](Web-CSS-Guides-Custom_functions_and_mixins-Using_custom_functions--3610d2e9cc.md)
  - : This guide teaches you how to use CSS custom functions and presents some typical use cases.

## Related concepts

[CSS values and units](Web-CSS-Guides-Values_and_units--907911575e.md)

- [abs()](Web-CSS-Reference-Values-abs--3fb1fd84a2.md)
- [acos()](https://developer.mozilla.org/en-US/docs/Web/CSS/acos)
- [asin()](https://developer.mozilla.org/en-US/docs/Web/CSS/asin)
- [atan()](Web-CSS-Reference-Values-atan--319c60f122.md)
- [atan2()](Web-CSS-Reference-Values-atan2--e9ef0e02d9.md)
- [calc()](Web-CSS-Reference-Values-calc--245cca13e0.md)
- [clamp()](Web-CSS-Reference-Values-clamp--d7af24e866.md)
- [cos()](Web-CSS-Reference-Values-cos--c81a2d6e82.md)
- [exp()](Web-CSS-Reference-Values-exp--8d9ba07c95.md)
- [log()](Web-CSS-Reference-Values-log--cc677d6942.md)
- [max()](Web-CSS-Reference-Values-max--d4ae5c5429.md)
- [min()](Web-CSS-Reference-Values-min--9752f840bf.md)
- [mod()](Web-CSS-Reference-Values-mod--20c33b51e3.md)
- [pow()](Web-CSS-Reference-Values-pow--440101e5d8.md)
- [rem()](Web-CSS-Reference-Values-rem--e21cb9efe7.md)
- [round()](Web-CSS-Reference-Values-round--f2a8f9a672.md)
- [sign()](Web-CSS-Reference-Values-sign--38521c2422.md)
- [sin()](Web-CSS-Reference-Values-sin--834b32da6a.md)
- [sqrt()](Web-CSS-Reference-Values-sqrt--3c45dac766.md)
- [tan()](Web-CSS-Reference-Values-tan--632120ea6e.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Custom_functions_and_mixins)

## See also

- [if()](Web-CSS-Reference-Values-if--e4f2759e8b.md)
- [@media](Web-CSS-Reference-At-rules--media--680d5f3b8d.md)
