---
title: 'MDN — Element: closest() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/closest
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2d3033691f3d6e9b52760284bbaa98e03c3a794a3a97db1ea9db57bf341aee2c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 153
---

# MDN — Element: closest() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Basic CSS selectors](../learn_web_development/Learn_web_development-Core-Styling_basics-Basic_selectors--408f881c39.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document](Web-API-Document--50ea3a2869.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: querySelector() method](Web-API-Element-querySelector--c6f3d1849d.md) · [Element: querySelectorAll() method](Web-API-Element-querySelectorAll--5eda510524.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/closest) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/closest/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/closest/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Element.closest`

## Reference text

The **`closest()`** method of the [Element](Web-API-Element--269bf6482f.md) interface traverses the element and its parents (heading toward the document root) until it finds a node that matches the specified [CSS selector](../learn_web_development/Learn_web_development-Core-Styling_basics-Basic_selectors--408f881c39.md).

## Syntax

```js-nolint
closest(selectors)
```

### Parameters

- `selectors`
  - : A string of valid [CSS selectors](../learn_web_development/Learn_web_development-Core-Styling_basics-Basic_selectors--408f881c39.md) to match the [Element](Web-API-Element--269bf6482f.md) and its ancestors against.

### Return value

The closest ancestor [Element](Web-API-Element--269bf6482f.md) or itself, which matches the `selectors`. If there is no such element, `null` is returned.

### Exceptions

- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `selectors` is not a valid CSS selector.

## Examples

### HTML

```html
<article>
  <div id="div-01">
    Here is div-01
    <div id="div-02">
      Here is div-02
      <div id="div-03">Here is div-03</div>
    </div>
  </div>
</article>
```

### JavaScript

```js
const el = document.getElementById("div-03");

// the closest ancestor with the id of "div-02"
console.log(el.closest("#div-02")); // <div id="div-02">

// the closest ancestor which is a div in a div
console.log(el.closest("div div")); // <div id="div-03">

// the closest ancestor which is a div and has a parent article
console.log(el.closest("article > div")); // <div id="div-01">

// the closest ancestor which is not a div
console.log(el.closest(":not(div)")); // <article>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/closest)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/closest)

### Compatibility notes

- In Edge 15-18 `document.createElement(tagName).closest(tagName)` will
  return `null` if the element is not first connected (directly or
  indirectly) to the context object, for example the [Document](Web-API-Document--50ea3a2869.md) object in
  the case of the normal DOM.

## See also

- [CSS selectors](../web-css/Web-CSS-Guides-Selectors--7e03e72fb3.md) module
- Other [Element](Web-API-Element--269bf6482f.md) methods that take selectors: [Element.querySelector()](Web-API-Element-querySelector--c6f3d1849d.md), [Element.querySelectorAll()](Web-API-Element-querySelectorAll--5eda510524.md), and [Element.matches()](https://developer.mozilla.org/en-US/docs/Web/API/Element/matches).
