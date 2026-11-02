---
title: MDN — `::slotted()` CSS pseudo-element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::slotted
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 72119aa5aec484409a455fa1fb022e767dbffc50cf5df52eed2a50a7db3b71fe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 246
---

# MDN — `::slotted()` CSS pseudo-element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Web Components](../web-api/Web-API-Web_components--580fd5e452.md) · [Using shadow DOM](../web-api/Web-API-Web_components-Using_shadow_DOM--cde695e6be.md) · [Using templates and slots](../web-api/Web-API-Web_components-Using_templates_and_slots--35b78cee69.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS scoping](Web-CSS-Guides-Scoping--cc160388a4.md) · [`:host` CSS pseudo-class](Web-CSS-Reference-Selectors--host--38d10f8446.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::slotted) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_slotted/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_slotted/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-element`
- browser-compat: `css.selectors.slotted`

## Reference text

The **`::slotted()`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-element](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) represents any element that has been placed into a slot inside an HTML template (see [Using templates and slots](../web-api/Web-API-Web_components-Using_templates_and_slots--35b78cee69.md) for more information).

This only works when used inside CSS placed within a [shadow DOM](../web-api/Web-API-Web_components-Using_shadow_DOM--cde695e6be.md). Note that this selector won't select a text node placed into a slot; it only targets actual elements.

[MDN InteractiveExample — CSS Demo: ::slotted()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::slotted)

```css interactive-example
/* This CSS is being applied inside the shadow DOM. */

::slotted(.content) {
  background-color: aqua;
}

h2 ::slotted(span) {
  background: silver;
}
```

```html interactive-example
<template id="card-template">
  <div>
    <h2><slot name="caption">title goes here</slot></h2>
    <slot name="content">content goes here</slot>
  </div>
</template>

<my-card>
  <span slot="caption">Error</span>
  <p class="content" slot="content">Build failed!</p>
</my-card>
```

```js interactive-example
customElements.define(
  "my-card",
  class extends HTMLElement {
    constructor() {
      super();

      const template = document.getElementById("card-template");
      const shadow = this.attachShadow({ mode: "open" });
      shadow.appendChild(document.importNode(template.content, true));

      const elementStyle = document.createElement("style");
      elementStyle.textContent = `
        div {
          width: 200px;
          border: 2px dotted red;
          border-radius: 4px;
        }`;
      shadow.appendChild(elementStyle);

      const cssTab = document.querySelector("#css-output");
      const editorStyle = document.createElement("style");
      editorStyle.textContent = cssTab.textContent;
      shadow.appendChild(editorStyle);
      cssTab.addEventListener("change", () => {
        editorStyle.textContent = cssTab.textContent;
      });
    }
  },
);
```

```css
/* Selects any element placed inside a slot */
::slotted(*) {
  font-weight: bold;
}

/* Selects any <span> placed inside a slot */
::slotted(span) {
  font-weight: bold;
}
```

## Syntax

```css-nolint
::slotted(<compound-selector>) {
  /* ... */
}
```

## Examples

### Highlighting slotted elements

In this example, we use a template with three slots:

```html
<template id="person-template">
  <div>
    <h2>Personal ID Card</h2>
    <slot name="person-name">NAME MISSING</slot>
    <ul>
      <li><slot name="person-age">AGE MISSING</slot></li>
      <li><slot name="person-occupation">OCCUPATION MISSING</slot></li>
    </ul>
  </div>
</template>
```

We define the `<person-details>` custom element. In this case, we add styles with JavaScript, though we could have added them in a [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) block within the [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) with the same effect:

```js
customElements.define(
  "person-details",
  class extends HTMLElement {
    constructor() {
      super();
      const template = document.getElementById("person-template");

      const shadowRoot = this.attachShadow({ mode: "open" });

      const style = document.createElement("style");
      style.textContent =
        "div { padding: 10px; border: 1px solid gray; width: 200px; margin: 10px; }" +
        "h2 { margin: 0 0 10px; }" +
        "ul { margin: 0; }" +
        "p { margin: 10px 0; }" +
        "::slotted(*) { color: gray; font-family: sans-serif; } " +
        "::slotted(span) {text-decoration: underline;} ";

      shadowRoot.appendChild(style);
      shadowRoot.appendChild(document.importNode(template.content, true));
    }
  },
);
```

When filling the `style` element with content, you'll see that we select all slotted elements (`::slotted(*)`) and give them a different font and color. This differentiates them from the slots that haven't been filled. We styled all the slotted [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md)s (`::slotted(span)`) to differentiate the `<span>`s from the [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md)s.

Our markup includes three custom elements, including a custom element with an invalid slot name in a source order that differs from the `<template>`:

```html
<person-details>
  <p slot="person-name">Wonder Woman</p>
  <span slot="person-age">Immortal</span>
  <span slot="person-occupation">Superhero</span>
</person-details>

<person-details>
  <p slot="person-name">Malala Yousafzai</p>
  <span slot="person-age">17</span>
  <span slot="person-occupation">Activist</span>
</person-details>

<person-details>
  <span slot="person-age">44</span>
  <span slot="not-a-slot-name">Time traveler</span>
  <p slot="person-name">Dr. Who</p>
</person-details>
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::slotted)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::slotted)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::slotted)

## See also

- [:host](Web-CSS-Reference-Selectors--host--38d10f8446.md)
- [:host()](Web-CSS-Reference-Selectors--host--38d10f8446.md)
- [:host-context()](https://developer.mozilla.org/en-US/docs/Web/CSS/:host-context)
- [:has-slotted](https://developer.mozilla.org/en-US/docs/Web/CSS/:has-slotted)
- [CSS scoping](Web-CSS-Guides-Scoping--cc160388a4.md) module
- HTML [`slot`](../web-html/Web-HTML-Reference-Global_attributes-slot--957543d162.md) attribute
- HTML [slot](../web-html/Web-HTML-Reference-Elements-slot--1bd9bf8307.md) element
- HTML [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) element
- [Web components](../web-api/Web-API-Web_components--580fd5e452.md)
