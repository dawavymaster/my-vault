---
title: MDN — `class` HTML global attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/class
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 35c6a0abecba71350d24613468e5d724e14959fd69e82f652437c8cc8ec4a51a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 283
---

# MDN — `class` HTML global attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS styling basics](../learn_web_development/Learn_web_development-Core-Styling_basics--fe237d2fbc.md) · [Document: getElementsByClassName() method](../web-api/Web-API-Document-getElementsByClassName--cd9408fc37.md) · [Document: querySelector() method](../web-api/Web-API-Document-querySelector--9e4e04059a.md) · [Element: className property](../web-api/Web-API-Element-className--599118da3e.md) · [`<ident>` CSS type](../web-css/Web-CSS-Reference-Values-ident--c6a2a30b4d.md) · [Global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/class) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/class/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/class/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `html.global_attributes.class`

## Reference text

The **`class`** [global attribute](Web-HTML-Reference-Global_attributes--780384c16d.md) is a list of the classes of the element, separated by [ASCII whitespace](https://developer.mozilla.org/en-US/docs/Glossary/Whitespace#in_html).

[MDN InteractiveExample — HTML Demo: class](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/class)

```html interactive-example
<p>Narrator: This is the beginning of the play.</p>

<p class="note editorial">Above point sounds a bit obvious. Remove/rewrite?</p>

<p>Narrator: I must warn you now folks that this beginning is very exciting.</p>

<p class="note">[Lights go up and wind blows; Caspian enters stage right]</p>
```

```css interactive-example
.note {
  font-style: italic;
  font-weight: bold;
}

.editorial {
  background: rgb(255 0 0 / 0.25);
  padding: 10px;
}

.editorial::before {
  content: "Editor: ";
}
```

## Syntax

The `class` attribute is a list of class values separated by [ASCII whitespace](https://developer.mozilla.org/en-US/docs/Glossary/Whitespace#in_html).

Each class value may contain any Unicode characters (except, of course, ASCII whitespace). However, when used in CSS selectors, either from JavaScript using APIs like [Document.querySelector()](../web-api/Web-API-Document-querySelector--9e4e04059a.md) or in CSS stylesheets, class attribute values must be valid [CSS identifiers](../web-css/Web-CSS-Reference-Values-ident--c6a2a30b4d.md). This means that if a class attribute value is not a valid CSS identifier (for example, `my?class` or `1234`) then it must be escaped before being used in a selector, either using the [CSS.escape()](https://developer.mozilla.org/en-US/docs/Web/API/CSS/escape_static) method or [manually](../web-css/Web-CSS-Reference-Values-ident--c6a2a30b4d.md).

For this reason, it's recommended that developers choose values for class attributes that are valid CSS identifiers that don't require escaping.

## Description

Classes allow CSS and JavaScript to select and access specific elements via the [class selectors](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Class_selectors) or functions like the [document.getElementsByClassName()](../web-api/Web-API-Document-getElementsByClassName--cd9408fc37.md).

Though the specification doesn't put requirements on the name of classes, web developers are encouraged to use names that describe the semantic purpose of the element, rather than the presentation of the element. For example, _attribute_ to describe an attribute rather than _italics_, although an element of this class may be presented by _italics_. Semantic names remain logical even if the presentation of the page changes.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/class)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/class)

## See also

- All [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).
- [element.className](../web-api/Web-API-Element-className--599118da3e.md)
- [element.classList](https://developer.mozilla.org/en-US/docs/Web/API/element/classList)
- [Introduction to CSS](../learn_web_development/Learn_web_development-Core-Styling_basics--fe237d2fbc.md)
