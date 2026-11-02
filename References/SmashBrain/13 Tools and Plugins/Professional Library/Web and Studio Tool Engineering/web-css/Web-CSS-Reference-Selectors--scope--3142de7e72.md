---
title: MDN — `:scope` CSS pseudo-class
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:scope
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7b818bfada41f94abb166d0796e75ce632cc7a2d557de6e8d4265dcbd479a9bf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 422
---

# MDN — `:scope` CSS pseudo-class

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: querySelector() method](../web-api/Web-API-Document-querySelector--9e4e04059a.md) · [Document: querySelectorAll() method](../web-api/Web-API-Document-querySelectorAll--02146c012d.md) · [DocumentFragment: querySelector() method](../web-api/Web-API-DocumentFragment-querySelector--00dad8d065.md) · [Selection and traversal on the DOM tree](../web-api/Web-API-Document_Object_Model-Selection_and_traversal_on_the_DOM_--d7b79360e4.md) · [Element](../web-api/Web-API-Element--269bf6482f.md) · [Element: closest() method](../web-api/Web-API-Element-closest--1bcde5569c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:scope) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_scope/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_scope/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-class`
- browser-compat: `css.selectors.scope`

## Reference text

The **`:scope`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-class](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) represents elements that are a reference point, or scope, for selectors to match against.

```css
/* Selects a scoped element */
:scope {
  background-color: lime;
}
```

Which element(s) `:scope` matches depends on the context in which it is used:

- When used at the root level of a stylesheet, `:scope` is equivalent to [:root](https://developer.mozilla.org/en-US/docs/Web/CSS/:root), which in a regular HTML document matches the [html](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md) element.
- When used inside a [@scope](Web-CSS-Reference-At-rules--scope--b8766e1f98.md) block, `:scope` matches the block's defined scope root. It provides a way to apply styles to the root of the scope from inside the `@scope` block itself.
- When used within a DOM API call — such as [querySelector()](../web-api/Web-API-Element-querySelector--c6f3d1849d.md), [querySelectorAll()](../web-api/Web-API-Element-querySelectorAll--5eda510524.md), [matches()](https://developer.mozilla.org/en-US/docs/Web/API/Element/matches), or [Element.closest()](../web-api/Web-API-Element-closest--1bcde5569c.md) — `:scope` matches the element on which the method was called.

## Syntax

```css
:scope {
  /* ... */
}
```

## Examples

### Using `:scope` as an alternative to `:root`

This example shows that `:scope` is equivalent to `:root` when used at the root level of a stylesheet. In this case, the provided CSS colors the background of the `<html>` element orange.

```css
:scope {
  background-color: orange;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:scope)

### Using `:scope` to style the scope root in a `@scope` block

In this example, we use two separate `@scope` blocks to match links inside elements with a `.light-scheme` and `.dark-scheme` class respectively. Note how `:scope` is used to select and provide styling to the scope roots themselves. In this example, the scope roots are the [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements that have the classes applied to them.

#### HTML

```html
<div class="light-scheme">
  <p>
    MDN contains lots of information about
    <a href="/en-US/docs/Web/HTML">HTML</a>,
    <a href="/en-US/docs/Web/CSS">CSS</a>, and
    <a href="/en-US/docs/Web/JavaScript">JavaScript</a>.
  </p>
</div>

<div class="dark-scheme">
  <p>
    MDN contains lots of information about
    <a href="/en-US/docs/Web/HTML">HTML</a>,
    <a href="/en-US/docs/Web/CSS">CSS</a>, and
    <a href="/en-US/docs/Web/JavaScript">JavaScript</a>.
  </p>
</div>
```

#### CSS

```css hidden
div {
  padding: 10px;
}
```

```css
@scope (.light-scheme) {
  :scope {
    background-color: plum;
  }

  a {
    color: indigo;
  }
}

@scope (.dark-scheme) {
  :scope {
    background-color: indigo;
    color: antiquewhite;
  }

  a {
    color: plum;
  }
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:scope)

### Using `:scope` in JavaScript

This example demonstrates using the `:scope` pseudo-class in JavaScript. This can be useful if you need to get a direct descendant of an already retrieved [Element](../web-api/Web-API-Element--269bf6482f.md).

#### HTML

```html
<div id="context">
  <div id="element-1">
    <div id="element-1-1"></div>
    <div id="element-1-2"></div>
  </div>
  <div id="element-2">
    <div id="element-2-1"></div>
  </div>
</div>
<p>
  Selected element ids :
  <span id="results"></span>
</p>
```

#### JavaScript

```js
const context = document.getElementById("context");
const selected = context.querySelectorAll(":scope > div");

document.getElementById("results").textContent = [...selected]
  .map((element) => `#${element.id}`)
  .join(", ");
```

#### Result

The scope of `context` is the element with the [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) of `context`. The selected elements are the `<div>` elements that are direct children of that context — `element-1` and `element-2` — but not their descendants.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:scope)

### Sibling combinators to the right of `:scope` never match

The relationship defined by `:scope` is always ancestor-to-descendant from the scope root. Because of that, putting a sibling combinator to the right of `:scope` creates a selector that can never match, because no element can both be within the selector scope and also be a sibling of `:scope`.

```css example-bad
:scope + p {
  color: red;
}

:scope ~ * {
  color: red;
}
```

Selectors that never match may trigger a warning in browser DevTools.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:scope)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:scope)

## See also

- The [@scope](Web-CSS-Reference-At-rules--scope--b8766e1f98.md) [at-rule](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md)
- The [:root](https://developer.mozilla.org/en-US/docs/Web/CSS/:root) [pseudo-class](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md)
- [Selection and traversal on the DOM tree](../web-api/Web-API-Document_Object_Model-Selection_and_traversal_on_the_DOM_--d7b79360e4.md)
- [Element.querySelector()](../web-api/Web-API-Element-querySelector--c6f3d1849d.md) and [Element.querySelectorAll()](../web-api/Web-API-Element-querySelectorAll--5eda510524.md)
- [Document.querySelector()](../web-api/Web-API-Document-querySelector--9e4e04059a.md) and [Document.querySelectorAll()](../web-api/Web-API-Document-querySelectorAll--02146c012d.md)
- [DocumentFragment.querySelector()](../web-api/Web-API-DocumentFragment-querySelector--00dad8d065.md) and [DocumentFragment.querySelectorAll()](https://developer.mozilla.org/en-US/docs/Web/API/DocumentFragment/querySelectorAll)
