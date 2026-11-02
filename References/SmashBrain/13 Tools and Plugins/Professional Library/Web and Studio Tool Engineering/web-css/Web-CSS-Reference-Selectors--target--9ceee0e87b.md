---
title: MDN — `:target` CSS pseudo-class
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:target
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f56f5eeddca3605d7c06af9c32e22d738c6b0761f0ef77aa03343aa3b064f577
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 329
---

# MDN — `:target` CSS pseudo-class

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [History: go() method](../web-api/Web-API-History-go--8aaeee6304.md) · [History: pushState() method](../web-api/Web-API-History-pushState--0aca46369f.md) · [History: replaceState() method](../web-api/Web-API-History-replaceState--d480054be2.md) · [ShadowRoot](../web-api/Web-API-ShadowRoot--5907a1a93f.md) · [Web Components](../web-api/Web-API-Web_components--580fd5e452.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:target) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_target/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_target/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-class`
- browser-compat: `css.selectors.target`

## Reference text

The **`:target`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-class](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) selects the _target element of the document_. When the document is loaded, the target element is derived using the document's [URL fragment identifier](../web-uri/Web-URI-Reference-Fragment--4ebdbf920a.md).

```css
/* Selects document's target element */
:target {
  border: 2px solid black;
}
```

For example, the following URL has a fragment identifier (denoted by the _#_ sign) that marks the element with the [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) of `setup` as the document's target element:

```url
http://www.example.com/help/#setup
```

The following element would be selected by a `:target` selector when the current URL is equal to the above:

```html
<section id="setup">Installation instructions</section>
```

## Syntax

```css
:target {
  /* ... */
}
```

## Description

When an HTML document loads, the browser sets its target element. The element is identified using the URL fragment identifier. Without the URL fragment identifier, the document has no target element. The `:target` pseudo-class allows styling the document's target element. The element could be focused, highlighted, animated, etc.

The target element is set at document load and [`history.back()`](https://developer.mozilla.org/en-US/docs/Web/API/History/back), [`history.forward()`](https://developer.mozilla.org/en-US/docs/Web/API/History/forward), and [`history.go()`](../web-api/Web-API-History-go--8aaeee6304.md) method calls. But it is _not_ changed when [`history.pushState()`](../web-api/Web-API-History-pushState--0aca46369f.md) and [`history.replaceState()`](../web-api/Web-API-History-replaceState--d480054be2.md) methods are called.

> [!NOTE]
> Due to [a possible bug in the CSS specification](https://discourse.wicg.io/t/target-css-does-not-work-because-shadowroot-does-not-set-a-target-element/2070/), `:target` doesn't work within a [web component](../web-api/Web-API-Web_components--580fd5e452.md) because the [shadow root](../web-api/Web-API-ShadowRoot--5907a1a93f.md) doesn't pass the target element down to the shadow tree.

## Examples

### A table of contents

The `:target` pseudo-class can be used to highlight the portion of a page that has been linked to from a table of contents.

#### HTML

```html
<h3>Table of Contents</h3>
<ol>
  <li><a href="#p1">Jump to the first paragraph!</a></li>
  <li><a href="#p2">Jump to the second paragraph!</a></li>
  <li>
    <a href="#nowhere">
      This link goes nowhere, because the target doesn't exist.
    </a>
  </li>
</ol>

<h3>My Fun Article</h3>
<p id="p1">
  You can target <i>this paragraph</i> using a URL fragment. Click on the first
  link above to try out!
</p>
<p id="p2">
  This is <i>another paragraph</i>, also accessible from the second link above.
  Isn't that delightful?
</p>
```

#### CSS

```css
p:target {
  background-color: gold;
}

/* Add a pseudo-element inside the target element */
p:target::before {
  font: 70% sans-serif;
  content: "►";
  color: limegreen;
  margin-right: 0.25em;
}

/* Style italic elements within the target element */
p:target i {
  color: red;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:target)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:target)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:target)

## See also

- [Using the :target pseudo-class in selectors](Web-CSS-Guides-Selectors-Using_-target--2dea7ea95f.md)
- [::target-text](https://developer.mozilla.org/en-US/docs/Web/CSS/::target-text) (for highlighting text fragments)
