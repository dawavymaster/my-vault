---
title: MDN — `:visited` CSS pseudo-class
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:visited
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0d7d55565985ef1da0f1d400e85e8750b72c5de968f7b1a19e1c822bbc811870
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 419
---

# MDN — `:visited` CSS pseudo-class

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: querySelector() method](../web-api/Web-API-Document-querySelector--9e4e04059a.md) · [Document: querySelectorAll() method](../web-api/Web-API-Document-querySelectorAll--02146c012d.md) · [NodeList](../web-api/Web-API-NodeList--2c2c092e66.md) · [Window: getComputedStyle() method](../web-api/Web-API-Window-getComputedStyle--102473702f.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Privacy and the :visited selector](Web-CSS-Guides-Selectors-Privacy_and_-visited--16adf5276f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:visited) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_visited/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_visited/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-class`
- browser-compat: `css.selectors.visited`

## Reference text

The **`:visited`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-class](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) applies once the link has been visited by the user. For privacy reasons, the styles that can be modified using this selector are very limited. The `:visited` pseudo-class applies only to [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) and [area](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md) elements that have an `href` attribute.

Styles defined by the `:visited` and unvisited [:link](Web-CSS-Reference-Selectors--link--3a3d0d6009.md) pseudo-classes can be overridden by any subsequent user-action pseudo-classes ([:hover](Web-CSS-Reference-Selectors--hover--6ff31c8f66.md) or [:active](Web-CSS-Reference-Selectors--active--c517ff6cc6.md)) that have at least equal specificity. To style links appropriately, put the `:visited` rule after the `:link` rule but before the `:hover` and `:active` rules, as defined by the _LVHA-order_: `:link` — `:visited` — `:hover` — `:active`. The `:visited` pseudo-class and `:link` pseudo-class are mutually exclusive.

[MDN InteractiveExample — CSS Demo: :visited](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:visited)

```css interactive-example
p {
  font-weight: bold;
}

a:visited {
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
    <a href="https://developer.mozilla.org/missing-1">Random MDN page</a>
  </li>
  <li>
    <a href="https://example.com/missing-1">Random Example page</a>
  </li>
</ul>
```

## Privacy restrictions

For privacy reasons, browsers strictly limit which styles you can apply using this pseudo-class, and how they can be used:

- Allowable CSS properties are [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color), [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md), [border-color](Web-CSS-Reference-Properties-border-color--f1fc4640ec.md), [border-bottom-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-color), [border-left-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-left-color), [border-right-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-right-color), [border-top-color](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-color), [column-rule-color](Web-CSS-Reference-Properties-column-rule-color--dd165974e2.md), [outline-color](Web-CSS-Reference-Properties-outline-color--133091f0ae.md), [text-decoration-color](Web-CSS-Reference-Properties-text-decoration-color--8a0268d7b8.md), and [text-emphasis-color](https://developer.mozilla.org/en-US/docs/Web/CSS/text-emphasis-color).
- Allowable SVG attributes are [fill](../web-svg/Web-SVG-Reference-Attribute-fill--913823b09f.md) and [stroke](../web-svg/Web-SVG-Reference-Attribute-stroke--ddfb30d3e1.md).
- The alpha component of the allowed styles will be ignored. The alpha component of the element's non-`:visited` state will be used instead. In Firefox when the alpha component is `0`, the style set in `:visited` will be ignored entirely.
- Although these styles can change the appearance of colors to the end user, the [window.getComputedStyle](../web-api/Web-API-Window-getComputedStyle--102473702f.md) method will lie and always return the value of the non-`:visited` color.
- The [`<link>`](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) element is never matched by `:visited`.
- DOM methods that match elements via CSS selectors — such as [`querySelector()`](../web-api/Web-API-Document-querySelector--9e4e04059a.md) and [`querySelectorAll()`](../web-api/Web-API-Document-querySelectorAll--02146c012d.md) — will always return an "empty" result even if there are visited links in a document. For the aforementioned methods, this will be `null` or an empty [`NodeList`](../web-api/Web-API-NodeList--2c2c092e66.md), respectively.

> [!NOTE]
> For more information on these limitations and the reasons behind them, see [Privacy and the :visited selector](Web-CSS-Guides-Selectors-Privacy_and_-visited--16adf5276f.md).

## Syntax

```css
:visited {
  /* ... */
}
```

## Examples

Properties that would otherwise have no color or be transparent cannot be modified with `:visited`. Of the properties that can be set with this pseudo-class, your browser probably has a default value for `color` and `column-rule-color` only. Thus, if you want to modify the other properties, you'll need to give them a base value outside the `:visited` selector.

### HTML

```html
<a href="#test-visited-link">Have you visited this link yet?</a><br />
<a href="">You've already visited this link.</a>
```

### CSS

```css
a {
  /* Specify non-transparent defaults to certain properties,
     allowing them to be styled with the :visited state */
  background-color: white;
  border: 1px solid white;
}

a:visited {
  background-color: yellow;
  border-color: hotpink;
  color: hotpink;
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:visited)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:visited)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:visited)

## See also

- [Privacy and the :visited selector](Web-CSS-Guides-Selectors-Privacy_and_-visited--16adf5276f.md)
- Link-related pseudo-classes: [:link](Web-CSS-Reference-Selectors--link--3a3d0d6009.md), [:active](Web-CSS-Reference-Selectors--active--c517ff6cc6.md), [:hover](Web-CSS-Reference-Selectors--hover--6ff31c8f66.md)
