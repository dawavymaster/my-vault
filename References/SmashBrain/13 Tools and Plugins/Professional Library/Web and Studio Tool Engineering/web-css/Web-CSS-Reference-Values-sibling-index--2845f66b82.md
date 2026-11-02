---
title: MDN — `sibling-index()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/sibling-index
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 76dd64ebc2f0c10e9ea6198d9fba69d617de40e8af0d68c861596bbc530094d9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 270
---

# MDN — `sibling-index()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS generated content](Web-CSS-Guides-Generated_content--c763742bd2.md) · [`animation-delay` CSS property](Web-CSS-Reference-Properties-animation-delay--3a107b39e2.md) · [`animation-fill-mode` CSS property](Web-CSS-Reference-Properties-animation-fill-mode--63f7ee882e.md) · [`:nth-child()` CSS pseudo-class](Web-CSS-Reference-Selectors--nth-child--a0883583ca.md) · [CSS value functions](Web-CSS-Reference-Values-Functions--3a99218b28.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/sibling-index) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/sibling-index/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/sibling-index/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.sibling-index`

## Reference text

The **`sibling-index()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) returns an integer representing the position of the current element in the DOM tree relative to all its sibling elements. The returned value is the index number of the contextual child's position among all the sibling elements within a parent element, with the first child returning `1` and the last child, returning the `length` of [Element.children](https://developer.mozilla.org/en-US/docs/Web/API/Element/children).

> [!NOTE]
> Like the [:nth-child()](Web-CSS-Reference-Selectors--nth-child--a0883583ca.md) pseudo-class, `sibling-index()` starts from 1, not 0.

> [!NOTE]
> The [counter()](Web-CSS-Reference-Values-counter--8e0cf4597c.md) function provides a similar result but it returns a `<string>` (which is more suitable for [generated content](Web-CSS-Guides-Generated_content--c763742bd2.md), while `sibling-index()` returns an `<integer>` (which can be used for calculations).

[MDN InteractiveExample — CSS Demo: sibling-index()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/sibling-index)

```css interactive-example-choice
--width: calc(sibling-index() * 30px);
```

```css interactive-example-choice
--width: calc(sibling-index() * 20px);
```

```css interactive-example-choice
--width: calc(sibling-index() * 10px);
```

```css interactive-example-choice
--width: 100px;
```

```html interactive-example
<ul id="example-element">
  <li>1</li>
  <li>2</li>
  <li>3</li>
  <li>4</li>
  <li>5</li>
  <li>6</li>
  <li>7</li>
  <li>8</li>
  <li>9</li>
  <li>10</li>
</ul>
```

```css interactive-example
#example-element {
  list-style-type: none;
  padding: 0;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px;
}

#example-element > li {
  text-align: center;
  padding: 2px;
  border-radius: 8px;
  width: var(--width, calc(sibling-index() * 30px));
  color: white;
  background-color: hsl(
    calc(360deg / sibling-count() * sibling-index()) 50% 50%
  );
}
```

## Syntax

```css-nolint
sibling-index()
```

### Parameters

The `sibling-index()` function doesn't accept parameters.

### Return value

An integer; the position of the current element in the DOM tree's sibling order.

## Examples

### Dynamic list width

This example demonstrates how to dynamically increase the width of each [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) item in the [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) by `50px`.

#### HTML

```html
<ul>
  <li>One</li>
  <li>Two</li>
  <li>Three</li>
  <li>Four</li>
</ul>
```

#### CSS

```css
li {
  width: calc(sibling-index() * 50px);
  background-color: #ffaaaa;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/sibling-index)

### Sequential animations

Combining `sibling-index()` with CSS animations opens new possibilities. In this example, the opacity of elements in sequential order by setting an [animation-delay](Web-CSS-Reference-Properties-animation-delay--3a107b39e2.md) based on their order in the DOM.

#### HTML

We include a container element with four children:

```html
<ul>
  <li>One</li>
  <li>Two</li>
  <li>Three</li>
  <li>Four</li>
</ul>
```

#### CSS

We apply the `fade-in` animation to each element. We use the `sibling-index()` function within a [calc()](Web-CSS-Reference-Values-calc--245cca13e0.md) function to set the duration of the `animation-delay` based on the source element's position in the source order. The [animation-fill-mode](Web-CSS-Reference-Properties-animation-fill-mode--63f7ee882e.md) applies the animation's `0%` keyframe until the `animation-duration` expires.

```css
ul {
  list-style-type: none;
  padding: 0;
  margin: 0;
}

li {
  animation-name: fade-in;
  animation-duration: 1s;
  animation-iteration-count: 1;
  animation-timing-function: linear;
  animation-fill-mode: backwards;
  animation-delay: calc(1s * sibling-index());
}

@keyframes fade-in {
  from {
    opacity: 0;
  }
  to {
    opacity: 1;
  }
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/sibling-index)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/sibling-index)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/sibling-index)

## See also

- [sibling-count()](Web-CSS-Reference-Values-sibling-count--e300b83440.md)
- [counter()](Web-CSS-Reference-Values-counter--8e0cf4597c.md)
