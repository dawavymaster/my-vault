---
title: 'MDN — CSS: supports() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSS/supports_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a9e63a772a38b36a2a69aae2a4362e6cab9bb35d11aaaae5e714cbf765a77a02
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 153
---

# MDN — CSS: supports() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`@supports` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--supports--839e2c398e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSS/supports_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/css/supports_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/css/supports_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.CSS.supports_static`

## Reference text

The **`CSS.supports()`** static method returns a boolean value
indicating if the browser supports a given CSS feature, or not.

## Syntax

```js-nolint
CSS.supports(propertyName, value)
CSS.supports(supportCondition)
```

### Parameters

There are two distinct sets of parameters. The first one allows you to test the support of
a pair _property-value_:

- `propertyName`
  - : A string containing the name of the CSS property to check.
- `value`
  - : A string containing the value of the CSS property to check.

The second syntax takes one parameter matching the condition of
[@supports](../web-css/Web-CSS-Reference-At-rules--supports--839e2c398e.md):

- `supportCondition`
  - : A string containing the condition to check.

### Return value

`true` if the browser supports the rule, otherwise `false`.

## Examples

In the following examples, `result` is a boolean value indicating if the browser supports the given CSS feature.

```js
result = CSS.supports("text-decoration-style", "blink");
result = CSS.supports("display: flex");
result = CSS.supports("(--foo: red)");
result = CSS.supports("selector(:has(a))");
result = CSS.supports(
  "(transform-style: preserve) or (-moz-transform-style: preserve) or (-webkit-transform-style: preserve)",
);
```

For more examples and syntax features, see the [@supports](../web-css/Web-CSS-Reference-At-rules--supports--839e2c398e.md) at-rule.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSS/supports_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSS/supports_static)

## See also

- The [@supports](../web-css/Web-CSS-Reference-At-rules--supports--839e2c398e.md) at-rule that allows for the same functionality but in a
  declarative way.
- The [CSSSupportsRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSSupportsRule) CSSOM class allowing you to manipulate
  [@supports](../web-css/Web-CSS-Reference-At-rules--supports--839e2c398e.md) at-rules.
