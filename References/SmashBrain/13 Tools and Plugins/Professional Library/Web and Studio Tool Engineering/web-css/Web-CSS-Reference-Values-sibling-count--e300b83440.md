---
title: MDN — `sibling-count()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/sibling-count
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bb78123cddf2dd0a6f00fb25e6da72195be7380412c6be7e65173d066a4b4065
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 184
---

# MDN — `sibling-count()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS generated content](Web-CSS-Guides-Generated_content--c763742bd2.md) · [`background-color` CSS property](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) · [`width` CSS property](Web-CSS-Reference-Properties-width--b5ceaed3be.md) · [CSS value functions](Web-CSS-Reference-Values-Functions--3a99218b28.md) · [`calc()` CSS function](Web-CSS-Reference-Values-calc--245cca13e0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/sibling-count) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/sibling-count/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/sibling-count/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.sibling-count`

## Reference text

The **`sibling-count()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) returns an integer representing the total number of sibling DOM elements (direct children of the parent) of the element on which it is used, including itself.

> [!NOTE]
> The [counter()](Web-CSS-Reference-Values-counter--8e0cf4597c.md) function provides a similar result but it returns a `<string>` (which is more suitable for [generated content](Web-CSS-Guides-Generated_content--c763742bd2.md), while `sibling-count()` returns an `<integer>` (which can be used for calculations).

## Syntax

```css-nolint
sibling-count()
```

### Parameters

The `sibling-count()` function doesn't accept parameters.

### Return value

An integer; the total number of sibling DOM elements including the element itself.

## Examples

### Dynamic column count

This example demonstrates setting the width of each item in a list based on the number of items, enabling placing each child in its own column.

#### HTML

We include a [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) container and several [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) elements children.

```html
<ul>
  <li>One</li>
  <li>Two</li>
  <li>Three</li>
  <li>Four</li>
  <li>Five</li>
</ul>
```

#### CSS

We divide the [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md) of each list item by the number of direct children the list contains. We also set every odd element to have a [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) to better demonstrate the resulting effect.

```css
ul {
  list-style-type: none;
  padding: 0;
  margin: 0;
  text-align: center;
  display: flex;
}

li {
  width: calc(100% / sibling-count());
}

li:nth-of-type(odd) {
  background-color: rgb(0 0 0 / 0.05);
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/sibling-count)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/sibling-count)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/sibling-count)

## See also

- [sibling-index()](Web-CSS-Reference-Values-sibling-index--2845f66b82.md)
- [calc](Web-CSS-Reference-Values-calc--245cca13e0.md)
