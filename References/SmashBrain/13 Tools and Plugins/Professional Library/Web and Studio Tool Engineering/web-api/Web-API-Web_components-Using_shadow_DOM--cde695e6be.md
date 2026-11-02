---
title: MDN — Using shadow DOM
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_shadow_DOM
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 40cfcb4e157d36e9fe76495f205d6353babe5a3b6f7cb2e7e4f39cba811a111c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1812
---

# MDN — Using shadow DOM

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [Shadow tree](../glossary/Glossary-Shadow_tree--e6682f756e.md) · [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) · [CSSStyleSheet: replace() method](Web-API-CSSStyleSheet-replace--2ca7ad05de.md) · [CSSStyleSheet: replaceSync() method](Web-API-CSSStyleSheet-replaceSync--99bd7bc5ab.md) · [Document: querySelectorAll() method](Web-API-Document-querySelectorAll--02146c012d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_shadow_DOM) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_components/using_shadow_dom/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_components/using_shadow_dom/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — Web Components](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_shadow_DOM)

An important aspect of custom elements is encapsulation, because a custom element, by definition, is a piece of reusable functionality: it might be dropped into any web page and be expected to work. So it's important that code running in the page should not be able to accidentally break a custom element by modifying its internal implementation. Shadow DOM enables you to attach a DOM tree to an element, and have the internals of this tree hidden from JavaScript and CSS running in the page.

This article covers the basics of using the shadow DOM.

## High-level view

This article assumes you are already familiar with the concept of the [DOM (Document Object Model)](Web-API-Document_Object_Model--aeb1a18583.md) — a tree-like structure of connected nodes that represents the different elements and strings of text appearing in a markup document (usually an HTML document in the case of web documents). As an example, consider the following HTML fragment:

```html
<html lang="en-US">
  <head>
    <meta charset="utf-8" />
    <title>DOM example</title>
  </head>
  <body>
    <section>
      <img src="dinosaur.png" alt="A red Tyrannosaurus Rex." />
      <p>
        Here we will add a link to the
        <a href="https://www.mozilla.org/">Mozilla homepage</a>
      </p>
    </section>
  </body>
</html>
```

This fragment produces the following DOM structure (excluding whitespace-only text nodes):

```plain
- HTML
    - HEAD
        - META charset="utf-8"
        - TITLE
            - #text: DOM example
    - BODY
        - SECTION
            - IMG src="dinosaur.png" alt="A red Tyrannosaurus Rex."
            - P
                - #text: Here we will add a link to the
                - A href="https://www.mozilla.org/"
                    - #text: Mozilla homepage
```

_Shadow_ DOM allows hidden DOM trees to be attached to elements in the regular DOM tree — this shadow DOM tree starts with a shadow root, underneath which you can attach any element, in the same way as the normal DOM.

[Source image: SVG version of the diagram showing the interaction of document, shadow root and shadow host.](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_shadow_DOM/shadowdom.svg)

There are some bits of shadow DOM terminology to be aware of:

- **Shadow host**: The regular DOM node that the shadow DOM is attached to.
- **Shadow tree**: The DOM tree inside the shadow DOM.
- **Shadow boundary**: the place where the shadow DOM ends, and the regular DOM begins.
- **Shadow root**: The root node of the shadow tree.

You can affect the nodes in the shadow DOM in exactly the same way as non-shadow nodes — for example appending children or setting attributes, styling individual nodes using element.style.foo, or adding style to the entire shadow DOM tree inside a [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) element. The difference is that none of the code inside a shadow DOM can affect anything outside it, allowing for handy encapsulation.

Before shadow DOM was made available to web developers, browsers were already using it to encapsulate the inner structure of an element. Think for example of a [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element, with the default browser controls exposed. All you see in the DOM is the `<video>` element, but it contains a series of buttons and other controls inside its shadow DOM. The shadow DOM spec enables you to manipulate the shadow DOM of your own custom elements.

### Attribute inheritance

Language and text directionality, set using [`lang`](../web-html/Web-HTML-Reference-Global_attributes-lang--0d2ec34950.md) and [`dir`](../web-html/Web-HTML-Reference-Global_attributes-dir--8cc75033fd.md), are generally inherited from an element's parent node. When that parent is a shadow root, they are inherited from the shadow host instead.

Assigning an element to a [slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) does not change its parent node, so an assigned element inherits from its parent outside the shadow tree, not from the slot. The slot and its fallback content inherit within the shadow tree, like any other element there:

```html
<div dir="rtl" lang="ar">
  <!-- my-element's shadow tree:
    <div dir="ltr" lang="en"><slot></slot></div> -->
  <my-element><span>Assigned content</span></my-element>
</div>
```

The `<span>` matches `:dir(rtl)` and `:lang(ar)`, inherited from the `<div>` containing `<my-element>`. The `<slot>` matches `:dir(ltr)` and `:lang(en)`, inherited from its parent in the shadow tree.

> [!NOTE]
> CSS inherits the [direction](../web-css/Web-CSS-Reference-Properties-direction--2b4002ad01.md) property through the flattened tree, so an assigned element with no `dir` attribute of its own is _rendered_ using the direction in effect at the slot, even though [:dir](../web-css/Web-CSS-Reference-Selectors--dir--09037649a1.md) reports the direction inherited from its parent node.

## Creating a shadow DOM

### Imperatively with JavaScript

The following page contains two elements, a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element with an [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) of `"host"`, and a [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) element containing some text:

```html
<div id="host"></div>
<span>I'm not in the shadow DOM</span>
```

We're going to use the `"host"` element as the shadow host. We call [attachShadow()](Web-API-Element-attachShadow--bf9aad782b.md) on the host to create the shadow DOM, and can then add nodes to the shadow DOM just like we would to the main DOM. In this example we add a single `<span>` element:

```js
const host = document.querySelector("#host");
const shadow = host.attachShadow({ mode: "open" });
const span = document.createElement("span");
span.textContent = "I'm in the shadow DOM";
shadow.appendChild(span);
```

The result looks like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_shadow_DOM)

### Declaratively with HTML

Creating a shadow DOM via JavaScript API might be a good option for client-side rendered applications. For other applications, a server-side rendered UI might have better performance and, therefore, a better user experience. In such cases, you can use the [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) element to declaratively define the shadow DOM. The key to this behavior is the [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) `shadowrootmode` attribute, which can be set to either `open` or `closed`, the same values as the `mode` option of [attachShadow()](Web-API-Element-attachShadow--bf9aad782b.md) method.

```html
<div id="host">
  <template shadowrootmode="open">
    <span>I'm in the shadow DOM</span>
  </template>
</div>
```

[Interactive GitHub sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_shadow_DOM)

> [!NOTE]
> By default, contents of `<template>` are not displayed. In this case, because the `shadowrootmode="open"` was included, the shadow root is rendered. In supporting browsers, the visible contents within that shadow root are displayed.

After the browser parses the HTML, it replaces [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) element with its content wrapped in a [shadow root](../glossary/Glossary-Shadow_tree--e6682f756e.md) that's attached to the parent element, the `<div id="host">` in our example. The resulting DOM tree looks like this (there's no `<template>` element in the DOM tree):

```plain
- DIV id="host"
  - #shadow-root
    - SPAN
      - #text: I'm in the shadow DOM
```

Note that in addition to the `shadowrootmode`, you can use `<template>` attributes such as `shadowrootclonable` and `shadowrootdelegatesfocus` to specify other properties of the generated shadow root.

## Encapsulation from JavaScript

So far this might not look like much. But let's see what happens if code running in the page tries to access elements in the shadow DOM.

This page is just like the last one, except we've added two [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) elements.

```html
<div id="host"></div>
<span>I'm not in the shadow DOM</span>
<br />

<button id="upper" type="button">Uppercase span elements</button>
<button id="reload" type="button">Reload</button>
```

Clicking the "Uppercase span elements" button finds all `<span>` elements in the page and changes their text to uppercase.
Clicking the "Reload" button just reloads the page, so you can try again.

```js
const host = document.querySelector("#host");
const shadow = host.attachShadow({ mode: "open" });
const span = document.createElement("span");
span.textContent = "I'm in the shadow DOM";
shadow.appendChild(span);

const upper = document.querySelector("button#upper");
upper.addEventListener("click", () => {
  const spans = Array.from(document.querySelectorAll("span"));
  for (const span of spans) {
    span.textContent = span.textContent.toUpperCase();
  }
});

const reload = document.querySelector("#reload");
reload.addEventListener("click", () => document.location.reload());
```

If you click "Uppercase span elements", you'll see that [Document.querySelectorAll()](Web-API-Document-querySelectorAll--02146c012d.md) doesn't find the elements in our shadow DOM: they are effectively hidden from JavaScript in the page:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_shadow_DOM)

## Element.shadowRoot and the "mode" option

In the example above, we pass an argument `{ mode: "open" }` to `attachShadow()`. With `mode` set to `"open"`, the JavaScript in the page is able to access the internals of your shadow DOM through the [shadowRoot](Web-API-Element-shadowRoot--b736c65181.md) property of the shadow host.

In this example, as before, the HTML contains the shadow host, a `<span>` element in the main DOM tree, and two buttons:

```html
<div id="host"></div>
<span>I'm not in the shadow DOM</span>
<br />

<button id="upper" type="button">Uppercase shadow DOM span elements</button>
<button id="reload" type="button">Reload</button>
```

This time the "Uppercase" button uses `shadowRoot` to find the `<span>` elements in the DOM:

```js
const host = document.querySelector("#host");
const shadow = host.attachShadow({ mode: "open" });
const span = document.createElement("span");
span.textContent = "I'm in the shadow DOM";
shadow.appendChild(span);

const upper = document.querySelector("button#upper");
upper.addEventListener("click", () => {
  const spans = Array.from(host.shadowRoot.querySelectorAll("span"));
  for (const span of spans) {
    span.textContent = span.textContent.toUpperCase();
  }
});

const reload = document.querySelector("#reload");
reload.addEventListener("click", () => document.location.reload());
```

This time, the JavaScript running in the page can access the shadow DOM internals:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_shadow_DOM)

The `{mode: "open"}` argument gives the page a way to break the encapsulation of your shadow DOM. If you don't want to give the page this ability, pass `{mode: "closed"}` instead, and then `shadowRoot` returns `null`.

However, you should not consider this a strong security mechanism, because there are ways it can be evaded, for example by browser extensions running in the page. It's more of an indication that the page should not access the internals of your shadow DOM tree.

## Encapsulation from CSS

In this version of the page, the HTML is the same as the original:

```html
<div id="host"></div>
<span>I'm not in the shadow DOM</span>
```

In the JavaScript, we create the shadow DOM:

```js
const host = document.querySelector("#host");
const shadow = host.attachShadow({ mode: "open" });
const span = document.createElement("span");
span.textContent = "I'm in the shadow DOM";
shadow.appendChild(span);
```

This time, we'll have some CSS targeting `<span>` elements in the page:

```css
span {
  color: blue;
  border: 1px solid black;
}
```

The page CSS does not affect nodes inside the shadow DOM:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_shadow_DOM)

## Applying styles inside the shadow DOM

In this section we'll look at two different ways to apply styles inside a shadow DOM tree:

- [_Programmatically_](#constructable_stylesheets), by constructing a [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) object and attaching it to the shadow root.
- [_Declaratively_](#adding_style_elements_in_template_declarations), by adding a [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) element in a [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) element's declaration.

In both cases, the styles defined in the shadow DOM tree are scoped to that tree, so just as page styles don't affect elements in the shadow DOM, shadow DOM styles don't affect elements in the rest of the page.

### Constructable stylesheets

To style page elements in the shadow DOM with constructable stylesheets, we can:

1. Create an empty [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) object
2. Set its content using [CSSStyleSheet.replace()](Web-API-CSSStyleSheet-replace--2ca7ad05de.md) or [CSSStyleSheet.replaceSync()](Web-API-CSSStyleSheet-replaceSync--99bd7bc5ab.md)
3. Add it to the shadow root by assigning it to [ShadowRoot.adoptedStyleSheets](Web-API-ShadowRoot-adoptedStyleSheets--ac70580a45.md)

Rules defined in the `CSSStyleSheet` will be scoped to the shadow DOM tree, as well as any other DOM trees to which we have assigned it.

Here, again, is the HTML containing our host and a `<span>`:

```html
<div id="host"></div>
<span>I'm not in the shadow DOM</span>
```

This time we will create the shadow DOM and assign a `CSSStyleSheet` object to it:

```js
const sheet = new CSSStyleSheet();
sheet.replaceSync("span { color: red; border: 2px dotted black;}");

const host = document.querySelector("#host");

const shadow = host.attachShadow({ mode: "open" });
shadow.adoptedStyleSheets = [sheet];

const span = document.createElement("span");
span.textContent = "I'm in the shadow DOM";
shadow.appendChild(span);
```

The styles defined in the shadow DOM tree are not applied in the rest of the page:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_shadow_DOM)

### Adding `<style>` elements in `<template>` declarations

An alternative to constructing `CSSStyleSheet` objects is to include a [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) element inside the [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) element used to define a web component.

In this case the HTML includes the `<template>` declaration

```html
<template id="my-element">
  <style>
    span {
      color: red;
      border: 2px dotted black;
    }
  </style>
  <span>I'm in the shadow DOM</span>
</template>

<div id="host"></div>
<span>I'm not in the shadow DOM</span>
```

In the JavaScript, we will create the shadow DOM and add the content of the `<template>` to it:

```js
const host = document.querySelector("#host");
const shadow = host.attachShadow({ mode: "open" });
const template = document.getElementById("my-element");

shadow.appendChild(template.content);
```

Again, the styles defined in the `<template>` are applied only within the shadow DOM tree, and not in the rest of the page:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_shadow_DOM)

### Choosing between programmatic and declarative options

Which of these options to use is dependent on your application and personal preference.

Creating a `CSSStyleSheet` and assigning it to the shadow root using `adoptedStyleSheets` allows you to create a single stylesheet and share it among many DOM trees. For example, a component library could create a single stylesheet and then share it among all the custom elements belonging to that library. The browser will parse that stylesheet once. Also, you can make dynamic changes to the stylesheet and have them propagate to all components that use the sheet.

The approach of attaching a `<style>` element is great if you want to be declarative, have few styles, and don't need to share styles across different components.

## Shadow DOM and custom elements

Without the encapsulation provided by shadow DOM, [custom elements](Web-API-Web_components-Using_custom_elements--210be53cd4.md) would be impossibly fragile. It would be too easy for a page to accidentally break a custom element's behavior or layout by running some page JavaScript or CSS. As a custom element developer, you'd never know whether the selectors applicable inside your custom element conflicted with those that applied in a page that chose to use your custom element.

Custom elements are implemented as a class which extends either the base [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) or a built-in HTML element such as [HTMLParagraphElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLParagraphElement). Typically, the custom element itself is a shadow host, and the element creates multiple elements under that root, to provide the internal implementation of the element.

The example below creates a `<filled-circle>` custom element that just renders a circle filled with a solid color.

```js
class FilledCircle extends HTMLElement {
  constructor() {
    super();
  }
  connectedCallback() {
    // Create a shadow root
    // The custom element itself is the shadow host
    const shadow = this.attachShadow({ mode: "open" });

    // create the internal implementation
    const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
    const circle = document.createElementNS(
      "http://www.w3.org/2000/svg",
      "circle",
    );
    circle.setAttribute("cx", "50");
    circle.setAttribute("cy", "50");
    circle.setAttribute("r", "50");
    circle.setAttribute("fill", this.getAttribute("color"));
    svg.appendChild(circle);

    shadow.appendChild(svg);
  }
}

customElements.define("filled-circle", FilledCircle);
```

```html
<filled-circle color="blue"></filled-circle>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_shadow_DOM)

For more examples, illustrating different aspects of custom element implementation, see our [guide to custom elements](Web-API-Web_components-Using_custom_elements--210be53cd4.md).

## See also

- [Using custom elements](Web-API-Web_components-Using_custom_elements--210be53cd4.md)
- [Using templates and slots](Web-API-Web_components-Using_templates_and_slots--35b78cee69.md)
- [Element.attachShadow()](Web-API-Element-attachShadow--bf9aad782b.md)
- [ShadowRoot.adoptedStyleSheets](Web-API-ShadowRoot-adoptedStyleSheets--ac70580a45.md)
- [CSSStyleSheet.replace()](Web-API-CSSStyleSheet-replace--2ca7ad05de.md)
- [CSSStyleSheet.replaceSync()](Web-API-CSSStyleSheet-replaceSync--99bd7bc5ab.md)
- [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md)
- [CSS scoping](../web-css/Web-CSS-Guides-Scoping--cc160388a4.md) module
- [:host](../web-css/Web-CSS-Reference-Selectors--host--38d10f8446.md)
- [:host()](../web-css/Web-CSS-Reference-Selectors--host--38d10f8446.md)
- [:host-context()](https://developer.mozilla.org/en-US/docs/Web/CSS/:host-context)
- [::slotted()](../web-css/Web-CSS-Reference-Selectors--slotted--f44f75f69b.md)
- [CSS shadow parts](../web-css/Web-CSS-Guides-Shadow_parts--d695c26759.md) module
- [::part](../web-css/Web-CSS-Reference-Selectors--part--625ff4ec86.md)
