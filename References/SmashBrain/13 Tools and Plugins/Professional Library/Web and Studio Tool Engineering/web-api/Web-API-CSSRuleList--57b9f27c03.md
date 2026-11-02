---
title: MDN — CSSRuleList
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSRuleList
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d75ab5640ab2fb6c8d71db10ea5d8144e7b8826cc8ef5acd36fff00c4309269f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 257
---

# MDN — CSSRuleList

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md) · [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) · [CSSStyleSheet: insertRule() method](Web-API-CSSStyleSheet-insertRule--34e1738300.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSRuleList) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssrulelist/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssrulelist/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSRuleList`

## Reference text

A `CSSRuleList` represents an ordered collection of read-only [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md) objects.

While the `CSSRuleList` object is read-only, and cannot be directly modified, it is considered a `live` object, as the content can change over time.

To edit the underlying rules returned by `CSSRule` objects, use [CSSStyleSheet.insertRule()](Web-API-CSSStyleSheet-insertRule--34e1738300.md) and [CSSStyleSheet.deleteRule()](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/deleteRule), which are methods of [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md).

This interface was an [attempt to create an unmodifiable list](https://stackoverflow.com/questions/74630989/why-use-domstringlist-rather-than-an-array/74641156#74641156) and only continues to be supported to not break code that's already using it. Modern APIs represent list structures using types based on JavaScript [arrays](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md), thus making many array methods available, and at the same time imposing additional semantics on their usage (such as making their items read-only).

These historical reasons do not mean that you as a developer should avoid `CSSRuleList`. You don't create `CSSRuleList` objects yourself, but you get them from APIs such as [CSSStyleSheet.cssRules](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/cssRules) and [CSSKeyframesRule.cssRules](https://developer.mozilla.org/en-US/docs/Web/API/CSSKeyframesRule/cssRules), and these APIs are not deprecated. However, be careful of the semantic differences from a real array.

## Instance properties

- [CSSRuleList.length](https://developer.mozilla.org/en-US/docs/Web/API/CSSRuleList/length) *[read-only]*
  - : Returns an integer representing the number of [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md) objects in the collection.

## Instance methods

- [CSSRuleList.item()](https://developer.mozilla.org/en-US/docs/Web/API/CSSRuleList/item)
  - : Gets a single [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md).

## Examples

In the following example there is a stylesheet with three rules. Using [CSSStyleSheet.cssRules](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleSheet/cssRules) returns a `CSSRuleList`, which is printed to the console.

The number of rules in the list is printed to the console using [CSSRuleList.length](https://developer.mozilla.org/en-US/docs/Web/API/CSSRuleList/length). The first [CSSRule](Web-API-CSSRule--b0ce4dbfc0.md) can be returned by using `0` as the parameter for [CSSRuleList.item](https://developer.mozilla.org/en-US/docs/Web/API/CSSRuleList/item), in the example this will return the rules set for the `body` selector.

### CSS

```css
body {
  font-family:
    system-ui,
    -apple-system,
    sans-serif;
  margin: 2em;
}

.container {
  display: grid;
  grid-template-columns: repeat(auto-fill, 200px);
}

.container > * {
  background-color: #3740ff;
  color: white;
}
```

### JavaScript

```js
let myRules = document.styleSheets[0].cssRules;
console.log(myRules);
console.log(myRules.length);
console.log(myRules[0]);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSRuleList)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSRuleList)

## See also

- [`CSSRule`](Web-API-CSSRule--b0ce4dbfc0.md)
