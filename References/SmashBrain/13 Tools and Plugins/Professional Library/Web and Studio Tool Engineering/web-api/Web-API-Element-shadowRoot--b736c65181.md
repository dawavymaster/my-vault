---
title: 'MDN — Element: shadowRoot property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/shadowRoot
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8a943810a06e97ea0caa05737edc3c29e3ba6c2aa499b9115e332d8bfe1b086b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 197
---

# MDN — Element: shadowRoot property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: attachShadow() method](Web-API-Element-attachShadow--bf9aad782b.md) · [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) · [ShadowRoot: mode property](Web-API-ShadowRoot-mode--2d105d6d07.md) · [`<img>` HTML image embed element](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) · [`<input>` HTML input element](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) · [`<style>` HTML style information element](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/shadowRoot) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/shadowroot/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/shadowroot/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Element.shadowRoot`

## Reference text

The `Element.shadowRoot` read-only property
represents the shadow root hosted by the element.

Use [Element.attachShadow()](Web-API-Element-attachShadow--bf9aad782b.md) to add a shadow root to an existing element.

## Value

A [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) object instance, or `null` if the associated
shadow root was attached with its [mode](Web-API-ShadowRoot-mode--2d105d6d07.md) set to
`closed`. (See [Element.attachShadow()](Web-API-Element-attachShadow--bf9aad782b.md) for further details).

Some built-in elements, such as [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) and [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md), have user-agent shadow roots that are closed to script. Therefore, their `shadowRoot` property is always `null`.

## Examples

The following snippets are taken from our [life-cycle-callbacks](https://github.com/mdn/web-components-examples/tree/main/life-cycle-callbacks)
example ([see it live also](https://mdn.github.io/web-components-examples/life-cycle-callbacks/)), which creates an element that displays a square of a size and color
specified in the element's attributes.

Inside the `<custom-square>` element's class definition we include
some life cycle callbacks that make a call to an external function,
`updateStyle()`, which actually applies the size and color to the element.
You'll see that we are passing it `this` (the custom element itself) as a
parameter.

```js
class Square extends HTMLElement {
  connectedCallback() {
    console.log("Custom square element added to page.");
    updateStyle(this);
  }

  attributeChangedCallback(name, oldValue, newValue) {
    console.log("Custom square element attributes changed.");
    updateStyle(this);
  }
}
```

In the `updateStyle()` function itself, we get a reference to the shadow DOM
using `Element.shadowRoot`. From here we use standard DOM traversal
techniques to find the [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) element inside the shadow DOM and then
update the CSS found inside it:

```js
function updateStyle(elem) {
  const shadow = elem.shadowRoot;
  const childNodes = Array.from(shadow.childNodes);

  childNodes.forEach((childNode) => {
    if (childNode.nodeName === "STYLE") {
      childNode.textContent = `
        div {
          width: ${elem.getAttribute("l")}px;
          height: ${elem.getAttribute("l")}px;
          background-color: ${elem.getAttribute("c")};
        }
      `;
    }
  });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/shadowRoot)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/shadowRoot)
