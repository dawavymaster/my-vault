---
title: MDN — `:not()` CSS pseudo-class
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:not
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 343314f2f9af8831e2db7a9e2384aead0d1eee2a30be6003ca8ccf828bdb614e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 645
---

# MDN — `:not()` CSS pseudo-class

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Pseudo-classes and pseudo-elements](../learn_web_development/Learn_web_development-Core-Styling_basics-Pseudo_classes_and_elem--49c81f49de.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md) · [CSS selector structure](Web-CSS-Guides-Selectors-Selector_structure--812e621b00.md) · [`:has()` CSS pseudo-class](Web-CSS-Reference-Selectors--has--96d5097472.md) · [`:is()` CSS pseudo-class](Web-CSS-Reference-Selectors--is--4becd998bb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:not) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_not/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_not/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-class`
- browser-compat: `css.selectors.not`

## Reference text

The **`:not()`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-class](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) represents elements that do not match a list of selectors. Since it prevents specific items from being selected, it is known as the _negation pseudo-class_.

The `:not()` pseudo-class has a number of [quirks, tricks, and unexpected results](#description) that you should be aware of before using it.

[MDN InteractiveExample — CSS Demo: :not](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:not)

```css interactive-example
p:not(.irrelevant) {
  font-weight: bold;
}

p > strong,
p > b.important {
  color: crimson;
}

p > :not(strong, b.important) {
  color: darkmagenta;
}
```

```html interactive-example
<p>
  <b>Mars</b> is one of the most Earth-like planets. <b>Mars</b> day is almost
  the same as an Earth day, only <strong>37 minutes</strong> longer.
</p>

<p class="irrelevant">
  <b class="important">NASA</b>'s Jet <del>Momentum</del> Propulsion Laboratory
  is designing mission concepts to survive the <b>Venus</b> extreme temperatures
  and atmospheric pressure.
</p>
```

## Syntax

```css-nolint
:not(<complex-selector-list>) {
  /* ... */
}
```

### Parameters

The `:not()` pseudo-class requires a [selector list](Web-CSS-Guides-Selectors-Selector_structure--812e621b00.md), a comma-separated list of one or more selectors, as its argument. The list must not contain a [pseudo-element](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md), but any other simple, compound, and complex selectors are allowed.

## Description

There are several unusual effects and outcomes when using `:not()` that you should keep in mind when using it:

- Useless selectors can be written using this pseudo-class. For example, `:not(*)` matches any element which is not an element, which is obviously nonsense, so the accompanying rule will never be applied.
- This pseudo-class can increase the [specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md) of a rule. For example, `#foo:not(#bar)` will match the same element as the simpler `#foo`, but has the higher specificity of two `id` selectors.
- The specificity of the `:not()` pseudo-class is replaced by the specificity of the most specific selector in its comma-separated argument of selectors; providing the same specificity as if it had been written [`:not(:is(argument))`](Web-CSS-Reference-Selectors--is--4becd998bb.md).
- `:not(.foo)` will match anything that isn't `.foo`, _including [html](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md) and [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md)._
- This selector will match everything that is "not an X". This may be surprising when used with [descendant combinators](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Descendant_combinator), since there are multiple paths to select a target element. For instance, `body :not(table) a` will still apply to links inside a [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md), since [tr](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md), [tbody](../web-html/Web-HTML-Reference-Elements-tbody--2055da80f5.md), [th](../web-html/Web-HTML-Reference-Elements-th--70adc90eee.md), [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md), [caption](../web-html/Web-HTML-Reference-Elements-caption--c22ea24ba7.md), etc. can all match the `:not(table)` part of the selector. To avoid this, you can use `body a:not(table a)` instead, which will only apply to links that are not descendants of a table.
- You can negate several selectors at the same time. Example: `:not(.foo, .bar)` is equivalent to `:not(.foo):not(.bar)`.
- If any selector passed to the `:not()` pseudo-class is invalid or not supported by the browser, the whole rule will be invalidated. The effective way to overcome this behavior is to use [`:is()`](Web-CSS-Reference-Selectors--is--4becd998bb.md) pseudo-class, which accepts a forgiving selector list. For example `:not(.foo, :invalid-pseudo-class)` will invalidate a whole rule, but `:not(:is(.foo, :invalid-pseudo-class))` will match any (_including [html](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md) and [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md)_) element that isn't `.foo`.

## Examples

### Using :not() with valid selectors

This example shows a few ways of using `:not()`.

#### HTML

```html
<p>I am a paragraph.</p>
<p class="fancy">I am so very fancy!</p>
<div>I am NOT a paragraph.</div>
<h2>
  <span class="foo">foo inside h2</span>
  <span class="bar">bar inside h2</span>
</h2>
```

#### CSS

```css
.fancy {
  text-shadow: 2px 2px 3px gold;
}

/* <p> elements that don't have a class `.fancy` */
p:not(.fancy) {
  color: green;
}

/* Elements that are not <p> elements */
body :not(p) {
  text-decoration: underline;
}

/* Elements that are not <div>s or `.fancy` */
body :not(div):not(.fancy) {
  font-weight: bold;
}

/* Elements that are not <div>s or `.fancy` */
body :not(div, .fancy) {
  text-decoration: overline underline;
}

/* Elements inside an <h2> that aren't a <span> with a class of `.foo` */
h2 :not(span.foo) {
  color: red;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:not)

### Using :not() with invalid selectors

This example shows the use of `:not()` with invalid selectors and how to prevent invalidation.

#### HTML

```html
<p class="foo">I am a paragraph with .foo</p>
<p class="bar">I am a paragraph with .bar</p>
<div>I am a div without a class</div>
<div class="foo">I am a div with .foo</div>
<div class="bar">I am a div with .bar</div>
<div class="foo bar">I am a div with .foo and .bar</div>
```

#### CSS

```css
/* Invalid rule, does nothing */
p:not(.foo, :invalid-pseudo-class) {
  color: red;
  font-style: italic;
}

/* Select all <p> elements without the `foo` class */
p:not(:is(.foo, :invalid-pseudo-class)) {
  color: green;
  border-top: dotted thin currentColor;
}

/* Select all <div> elements without the `foo` or the `bar` class */
div:not(.foo, .bar) {
  color: red;
  font-style: italic;
}

/* Select all <div> elements without the `foo` or the `bar` class */
div:not(:is(.foo, .bar)) {
  border-bottom: dotted thin currentColor;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:not)

The `p:not(.foo, :invalid-pseudo-class)` rule is invalid because it contains an invalid selector. The `:is()` pseudo-class accepts a forgiving selector list, so the `:is(.foo, :invalid-pseudo-class)` rule is valid and equivalent to `:is(.foo)`. Thus, the `p:not(:is(.foo, :invalid-pseudo-class))` rule is valid and equivalent to `p:not(.foo)`.

If `:invalid-pseudo-class` was a valid selector, the first two rules above would still be equivalent (the last two rules showcase that). The use of `:is()` makes the rule more robust.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:not)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:not)

## See also

- [Pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md)
- [Learn: Pseudo-classes and pseudo-elements](../learn_web_development/Learn_web_development-Core-Styling_basics-Pseudo_classes_and_elem--49c81f49de.md)
- Other functional CSS pseudo-classes:
  - [:has()](Web-CSS-Reference-Selectors--has--96d5097472.md)
  - [:is()](Web-CSS-Reference-Selectors--is--4becd998bb.md)
  - [:where()](Web-CSS-Reference-Selectors--where--034a76ae5c.md)

- [How :not() chains multiple selectors](https://developer.mozilla.org/en-US/blog/css-not-pseudo-multiple-selectors/) on MDN blog (2023)
