---
title: MDN — CSSKeyframesRule
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSKeyframesRule
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d6957c6e07bd54360fcf60709cdf9a4c5d883b8b1b5359524b40e4b504678781
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 236
---

# MDN — CSSKeyframesRule

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md) · [CSSRuleList](Web-API-CSSRuleList--57b9f27c03.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [At-rules](../web-css/Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) · [`@keyframes` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) · [`animation-name` CSS property](../web-css/Web-CSS-Reference-Properties-animation-name--ab72a78739.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSKeyframesRule) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csskeyframesrule/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csskeyframesrule/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSKeyframesRule`

## Reference text

The **`CSSKeyframesRule`** interface describes an object representing a complete set of keyframes for a CSS animation. It corresponds to the contents of a whole [@keyframes](../web-css/Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) [at-rule](../web-css/Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSKeyframesRule)

## Instance properties

_Inherits properties from its ancestor [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md)._

- [CSSKeyframesRule.name](https://developer.mozilla.org/en-US/docs/Web/API/CSSKeyframesRule/name)
  - : Represents the name of the keyframes, used by the [animation-name](../web-css/Web-CSS-Reference-Properties-animation-name--ab72a78739.md) property.
- [CSSKeyframesRule.cssRules](https://developer.mozilla.org/en-US/docs/Web/API/CSSKeyframesRule/cssRules) *[read-only]*
  - : Returns a [CSSRuleList](Web-API-CSSRuleList--57b9f27c03.md) of the keyframes in the list.
- [CSSKeyframesRule.length](https://developer.mozilla.org/en-US/docs/Web/API/CSSKeyframesRule/length) *[read-only]*
  - : Returns the number of keyframes in the list.

## Instance methods

_Inherits methods from its ancestor [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md)._

- [CSSKeyframesRule.appendRule()](https://developer.mozilla.org/en-US/docs/Web/API/CSSKeyframesRule/appendRule)
  - : Inserts a new keyframe rule into the current CSSKeyframesRule. The parameter is a string containing a keyframe in the same format as an entry of a [@keyframes](../web-css/Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) at-rule. If it contains more than one keyframe rule, a [DOMException](Web-API-DOMException--e2b088cb9e.md) with a `SYNTAX_ERR` is thrown.
- [CSSKeyframesRule.deleteRule()](https://developer.mozilla.org/en-US/docs/Web/API/CSSKeyframesRule/deleteRule)
  - : Deletes a keyframe rule from the current CSSKeyframesRule. The parameter is the index of the keyframe to be deleted, expressed as a string resolving as a number between `0%` and `100%`.
- [CSSKeyframesRule.findRule()](https://developer.mozilla.org/en-US/docs/Web/API/CSSKeyframesRule/findRule)
  - : Returns a keyframe rule corresponding to the given key. The key is a string containing an index of the keyframe to be returned, resolving to a percentage between `0%` and `100%`. If no such keyframe exists, `findRule` returns `null`.

## Example

### Using CSSKeyframesRule

The CSS includes a keyframes at-rule. This will be the first [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md) returned by `document.styleSheets[0].cssRules`.
`myRules[0]` returns a `CSSKeyframesRule` object.

```css
@keyframes slide-in {
  from {
    transform: translateX(0%);
  }

  to {
    transform: translateX(100%);
  }
}
```

```js
const myRules = document.styleSheets[0].cssRules;
const keyframes = myRules[0]; // a CSSKeyframesRule
```

### Accessing indexes

`CSSKeyframesRule` can be indexed like an array, and functions similar to its [cssRules](https://developer.mozilla.org/en-US/docs/Web/API/CSSKeyframesRule/cssRules) property.

```js
const keyframes = document.styleSheets[0].cssRules[0];

for (let i = 0; i < keyframes.length; i++) {
  console.log(keyframes[i].keyText);
}

// Output:
// 0%
// 100%
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSKeyframesRule)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSKeyframesRule)

## See also

- [@keyframes](../web-css/Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md)
- [CSSKeyFrameRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSKeyFrameRule)
