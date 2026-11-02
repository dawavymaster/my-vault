---
title: MDN — `:link` CSS pseudo-class
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:link
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c8c51e52a2b974090b6cb1eb674b96e2e289c61bc5844d9bff726d058f6f3260
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 190
---

# MDN — `:link` CSS pseudo-class

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`background-color` CSS property](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) · [`:active` CSS pseudo-class](Web-CSS-Reference-Selectors--active--c517ff6cc6.md) · [`:hover` CSS pseudo-class](Web-CSS-Reference-Selectors--hover--6ff31c8f66.md) · [`:visited` CSS pseudo-class](Web-CSS-Reference-Selectors--visited--df4170ec5a.md) · [Pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:link) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_link/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_link/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-class`
- browser-compat: `css.selectors.link`

## Reference text

The **`:link`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-class](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) represents an element that has not yet been visited. It matches every unvisited [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) or [area](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md) element that has an `href` attribute.

[MDN InteractiveExample — CSS Demo: :link](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:link)

```css interactive-example
p {
  font-weight: bold;
}

a:link {
  color: forestgreen;
  text-decoration-color: hotpink;
}
```

```html interactive-example
<p>Pages that you might have visited:</p>
<ul>
  <li>
    <a href="https://developer.mozilla.org">MDN Web Docs</a>
  </li>
  <li>
    <a href="https://www.youtube.com/">YouTube</a>
  </li>
</ul>
<p>Pages unlikely to be in your history:</p>
<ul>
  <li>
    <a href="https://developer.mozilla.org/missing-2">Random MDN page</a>
  </li>
  <li>
    <a href="https://example.com/missing-2">Random Example page</a>
  </li>
</ul>
```

Styles defined by the `:link` and [:visited](Web-CSS-Reference-Selectors--visited--df4170ec5a.md) pseudo-classes can be overridden by any subsequent user-action pseudo-classes ([:hover](Web-CSS-Reference-Selectors--hover--6ff31c8f66.md) or [:active](Web-CSS-Reference-Selectors--active--c517ff6cc6.md)) that have at least equal specificity. To style links appropriately, put the `:link` rule before all other link-related rules, as defined by the _LVHA-order_: `:link` — `:visited` — `:hover` — `:active`. The `:visited` pseudo-class and `:link` pseudo-class are mutually exclusive.

> [!NOTE]
> Use [:any-link](https://developer.mozilla.org/en-US/docs/Web/CSS/:any-link) to select an element independent of whether it has been visited or not.

## Syntax

```css
:link {
  /* ... */
}
```

## Examples

By default, most browsers apply a special [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) value to visited links. Thus, the links in this example will probably have special font colors only before you visit them. (After that, you'll need to clear your browser history to see them again.) However, the [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) values are likely to remain, as most browsers do not set that property on visited links by default.

### HTML

```html
<a href="#ordinary-target">This is an ordinary link.</a><br />
<a href="">You've already visited this link.</a><br />
<a>Placeholder link (won't get styled)</a>
```

### CSS

```css
a:link {
  background-color: gold;
  color: green;
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:link)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:link)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:link)

## See also

- Link-related pseudo-classes: [:visited](Web-CSS-Reference-Selectors--visited--df4170ec5a.md), [:hover](Web-CSS-Reference-Selectors--hover--6ff31c8f66.md), [:active](Web-CSS-Reference-Selectors--active--c517ff6cc6.md)
