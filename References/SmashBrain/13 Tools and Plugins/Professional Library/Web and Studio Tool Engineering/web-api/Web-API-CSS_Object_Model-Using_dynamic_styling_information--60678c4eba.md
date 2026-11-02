---
title: MDN — Using dynamic styling information
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSS_Object_Model/Using_dynamic_styling_information
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 714aa4697b1df4c5e77633f50d717b8c6f2d684d9af70827000e931876a60b4e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 630
---

# MDN — Using dynamic styling information

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSStyleSheet](Web-API-CSSStyleSheet--9048d4dd2e.md) · [Element: className property](Web-API-Element-className--599118da3e.md) · [Element: setAttribute() method](Web-API-Element-setAttribute--94bc409c95.md) · [HTMLElement: style property](Web-API-HTMLElement-style--e3fa4f3b49.md) · [Window: getComputedStyle() method](Web-API-Window-getComputedStyle--102473702f.md) · [CSS reference](../web-css/Web-CSS-Reference--80e800cf7b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Object_Model/Using_dynamic_styling_information) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/css_object_model/using_dynamic_styling_information/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/css_object_model/using_dynamic_styling_information/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — CSSOM](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Object_Model/Using_dynamic_styling_information)

The CSS Object Model (CSSOM), part of the DOM, exposes specific interfaces allowing manipulation of a wide amount of information regarding CSS. Initially defined in the _DOM Level 2 Style_ recommendation, these interfaces forms now a specification, _CSS Object Model (CSSOM)_ which aims at superseding it.

In many cases, and where possible, it is best practice to dynamically manipulate classes via the [className](Web-API-Element-className--599118da3e.md) property since the ultimate appearance of all of the styling hooks can be controlled in a single stylesheet. One's JavaScript code also becomes cleaner since instead of being dedicated to styling details, it can focus on the overall semantics of each section it is creating or manipulating, leaving the precise style details to the stylesheet. However, there are cases where actually obtaining or manipulating the rules can be useful (whether for whole stylesheets or individual elements), and that is described in further detail below. Note also that, as with individual element's DOM styles, when speaking of manipulating the stylesheets, this is not actually manipulating the physical document(s), but merely the internal representation of the document.

The basic `style` object exposes the [Stylesheet](https://developer.mozilla.org/en-US/docs/Web/API/Stylesheet) and the [CSSStylesheet](Web-API-CSSStyleSheet--9048d4dd2e.md) interfaces. Those interfaces contain members like `insertRule`, `selectorText`, and `parentStyleSheet` for accessing and manipulating the individual style rules that make up a CSS stylesheet.

To get to the `style` objects from the `document`, you can use the [Document.styleSheets](https://developer.mozilla.org/en-US/docs/Web/API/Document/styleSheets) property and access the individual objects by index (e.g., `document.styleSheets[0]` is the first stylesheet defined for the document, etc.). You can also access the [sheet](https://developer.mozilla.org/en-US/docs/Web/API/HTMLStyleElement/sheet) property on a specific `<style>` element to get its associated stylesheet object.

## Modify a stylesheet rule with CSSOM

In this example the background of the page is set to `red` using CSS. The JavaScript then accesses the property using the CSSOM and changes the background to `cornflowerblue`.

```html live-sample___modify-rule
<p>The stylesheet declaration for the body is modified via JavaScript.</p>
```

```css live-sample___modify-rule
body {
  background-color: red;
  font: 1.2em / 1.5 sans-serif;
  color: white;
  padding: 1em;
}
```

```js live-sample___modify-rule
const stylesheet = document.getElementById("css-output").sheet;
stylesheet.cssRules[0].style.backgroundColor = "cornflowerblue";
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Object_Model/Using_dynamic_styling_information)

The list of properties available in the DOM from the `style` property is given on the [DOM CSS Properties List](../web-css/Web-CSS-Reference--80e800cf7b.md) page.

To modify styles to a document using CSS syntax, one can insert rules or insert [style](../web-html/Web-HTML-Reference-Elements-style--95c6887f65.md) tags whose `innerHTML` property is set to the desired CSS.

## Modify an element's style

The element [style](Web-API-HTMLElement-style--e3fa4f3b49.md) property (see also the section "DOM Style Object" below) can also be used to get and set the styles on an element. However, this property only returns style attributes that have been set _in-line_ (e.g., accessing `element.style.color` on an element defined as `<td style="background-color: lightblue">` returns the string `""`, even though the element may have a `color` declared via a stylesheet).

Also, when you set this property on an element, you override any styles that have been set elsewhere for that element's particular property you are setting. Setting the `border` property, for example, will override settings made elsewhere for that element's `border` property in the head section, or external style sheets. However, this will not affect any other property declarations for that element's styles, such as padding or margin or font, for example.

To change a particular element's style, you can adapt the following example for the element(s) you want to style.

```html
<p id="p1">Click here to change background color.</p>
<button>Reset background color</button>
```

```css
#p1 {
  border: solid blue 2px;
}
```

```js
const p1 = document.getElementById("p1");
const button = document.querySelector("button");

p1.addEventListener("click", () => {
  p1.style.background = "green";
});
button.addEventListener("click", () => {
  p1.style.background = "white";
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Object_Model/Using_dynamic_styling_information)

The [getComputedStyle()](Web-API-Window-getComputedStyle--102473702f.md) method on the `document.defaultView` object returns all styles that have actually been computed for an element.

### Using the setAttribute method

Note that you can also change style of an element by getting a reference to it and then use its [`setAttribute`](Web-API-Element-setAttribute--94bc409c95.md) method to specify the CSS property and its value.

```js
const el = document.getElementById("some-element");
el.setAttribute("style", "background-color:darkblue;");
```

Be aware, however, that `setAttribute` removes all other `style` properties that may already have been defined in the element's `style` object. If the `some-element` element above had an in–line `style` attribute of say `style="font-size: 18px"`, that value would be removed by the use of `setAttribute`.
