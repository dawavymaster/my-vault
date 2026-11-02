---
title: MDN — CSS at-rule functions
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/At-rule_functions
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 26b3ab70e3359649203bc031499682a6a2135da24909a37cf20ba83b2121485d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 298
---

# MDN — CSS at-rule functions

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS syntax](Web-CSS-Guides-Syntax--364bd38e93.md) · [At-rules](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) · [`@container` CSS at-rule](Web-CSS-Reference-At-rules--container--a7e66e5148.md) · [`@import` CSS at-rule](Web-CSS-Reference-At-rules--import--95293e565f.md) · [`@namespace` CSS at-rule](Web-CSS-Reference-At-rules--namespace--fe9df6c097.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/At-rule_functions) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/at-rule_functions/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/at-rule_functions/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `listing-page`

## Reference text

**[CSS](Web-CSS--2f6ea8623d.md) [at-rule](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) functions** are at-rule statements that represent complex rules or can invoke special data processing or calculations.

## Syntax

```plain
@identifier function([argument]? [, argument]!) {
}
```

The syntax begins with the at symbol `@` and an at-rule identifier, such as `import`. This is followed by the **name of the at-rule function**, such as `url`, followed by a pair of opening and closing parentheses. One or more arguments are specified inside the parentheses.

Some at-rule functions can take multiple arguments, which are formatted similar to CSS property values. White space is allowed, but it is optional inside the parentheses. Multiple arguments can be separated using a comma or a space.

## @import functions

The [@import](Web-CSS-Reference-At-rules--import--95293e565f.md) at-rule is used to import styles from other stylesheets.

- [@import url()](Web-CSS-Reference-At-rules--import--95293e565f.md)
  - : Imports a stylesheet file from the specified URL.
- [@import supports()](Web-CSS-Reference-At-rules--import--95293e565f.md)
  - : Imports a stylesheet file based on browser support.
- [`@import layer()`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@import/layer_function)
  - : Imports a stylesheet file into the specified cascade layer.

## @supports functions

The [@supports](Web-CSS-Reference-At-rules--supports--839e2c398e.md) at-rule checks for a browser's support for the specified CSS feature and then applies the CSS styling.

- [@supports selector()](Web-CSS-Reference-At-rules--supports--839e2c398e.md)
  - : Applies CSS rules after checking browser's support for the specified selector syntax.
- [@supports font-tech()](Web-CSS-Reference-At-rules--supports--839e2c398e.md)
  - : Applies CSS rules after checking browser's support for the specified font technology.
- [@supports font-format()](Web-CSS-Reference-At-rules--supports--839e2c398e.md)
  - : Applies CSS rules after checking browser's support for the specified font format.

## @namespace functions

The [@namespace](Web-CSS-Reference-At-rules--namespace--fe9df6c097.md) at-rule is used to specify XML namespaces to be used in a CSS stylesheet.

- [@namespace url()](Web-CSS-Reference-At-rules--namespace--fe9df6c097.md)
  - : Defines XML namespace from the specified URL.

## @container functions

The [@container](Web-CSS-Reference-At-rules--container--a7e66e5148.md) at-rule is used to specify styles for a containment context.

- [@container style()](Web-CSS-Reference-At-rules--container--a7e66e5148.md)
  - : Defines the containment context style.

## See also

- [CSS at-rules](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules)
- [CSS syntax](Web-CSS-Guides-Syntax--364bd38e93.md) module
