---
title: 'MDN — Element: part property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/part
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 660011edeb3fd5588ce0808055dfe0c7c0740793b6af96222d859ccbe7e1f6e7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 189
---

# MDN — Element: part property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) · [DOMTokenList: toggle() method](Web-API-DOMTokenList-toggle--eab8f1e3bc.md) · [Element](Web-API-Element--269bf6482f.md) · [`::part()` CSS pseudo-element](../web-css/Web-CSS-Reference-Selectors--part--625ff4ec86.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/part) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/part/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/part/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Element.part`

## Reference text

The read-only **`part`** property of the [Element](Web-API-Element--269bf6482f.md) interface contains a [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) object representing the part identifier(s) of the element. It reflects the element's [`part`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/part) content attribute. These can be used to style parts of a shadow DOM, via the [::part](../web-css/Web-CSS-Reference-Selectors--part--625ff4ec86.md) pseudo-element.

## Value

A [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) object. If the `part` attribute is not set or empty, it returns an empty `DOMTokenList`, i.e., a `DOMTokenList` with the `length` property equal to `0`.

Although the `part` property itself is read-only in the sense that you can't replace the `DOMTokenList` object, you can still assign to the `part` property directly, which is equivalent to assigning to its [value](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList/value) property. You can also modify the `DOMTokenList` object using the [add()](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList/add), [remove()](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList/remove), [replace()](https://developer.mozilla.org/en-US/docs/Web/API/DOMTokenList/replace), and [toggle()](Web-API-DOMTokenList-toggle--eab8f1e3bc.md) methods.

## Examples

The following excerpt is from our [shadow-part](https://mdn.github.io/web-components-examples/shadow-part/)
example. Here the `part` attribute is used to find the shadow parts, and the
`part` property is then used to change the part identifiers of each tab so
the correct styling is applied to the active tab when tabs are clicked.

```js
const tabs = [];
const children = this.shadowRoot.children;

for (const elem of children) {
  if (elem.getAttribute("part")) {
    tabs.push(elem);
  }
}

tabs.forEach((tab) => {
  tab.addEventListener("click", (e) => {
    tabs.forEach((tab) => {
      tab.part = "tab";
    });
    e.target.part = "tab active";
  });

  console.log(tab.part);
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/part)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/part)

## See also

- [::part](../web-css/Web-CSS-Reference-Selectors--part--625ff4ec86.md)
- [part](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/part)
