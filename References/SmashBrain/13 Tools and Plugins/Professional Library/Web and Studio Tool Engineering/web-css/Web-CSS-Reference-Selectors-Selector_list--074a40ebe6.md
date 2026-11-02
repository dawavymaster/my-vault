---
title: MDN — Selector list
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Selector_list
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 68f637171b6061823ffab00cd01e8b80f2fd5c9048306d88bd103668ab2f1c40
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 548
---

# MDN — Selector list

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md) · [CSS selector structure](Web-CSS-Guides-Selectors-Selector_structure--812e621b00.md) · [CSS selectors and combinators](Web-CSS-Guides-Selectors-Selectors_and_combinators--a61fcb71e4.md) · [`:has()` CSS pseudo-class](Web-CSS-Reference-Selectors--has--96d5097472.md) · [`:is()` CSS pseudo-class](Web-CSS-Reference-Selectors--is--4becd998bb.md) · [`:not()` CSS pseudo-class](Web-CSS-Reference-Selectors--not--ec30b6377e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Selector_list) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/selector_list/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/selector_list/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-selector`
- browser-compat: `css.selectors.list`

## Reference text

The CSS **selector list** (`,`) selects all the matching nodes. A selector list is a comma-separated list of selectors.

## Description

When multiple selectors share the same declarations, they can be grouped together into a comma-separated list. Selector lists can also be passed as parameters to some functional CSS pseudo-classes. White space may appear before and/or after the comma.

The following three declarations are equivalent:

```css
span {
  border: red 2px solid;
}
div {
  border: red 2px solid;
}
```

```css
span,
div {
  border: red 2px solid;
}
```

```css
:is(span, div) {
  border: red 2px solid;
}
```

## Examples

When applying the same styles to elements matching different criteria, grouping the selectors in a comma-separated list can improve consistency while reducing the size of style sheets.

### Single line grouping

This example shows grouping selectors in a single line using a comma-separated list.

```css-nolint
h1, h2, h3, h4, h5, h6 {
  font-family: "Helvetica", "Arial";
}
```

### Multi line grouping

This example shows grouping selectors in multiple lines using a comma-separated list.

```css
#main,
.content,
article,
h1 + p {
  font-size: 1.1em;
}
```

## Valid and invalid selector lists

An invalid selector represents, and therefore matches, nothing. When a selector list contains an invalid selector, the entire style block is ignored, except for the [:is()](Web-CSS-Reference-Selectors--is--4becd998bb.md) and [:where()](Web-CSS-Reference-Selectors--where--034a76ae5c.md) pseudo-classes that accept [forgiving selector lists](#forgiving_selector_list).

### Invalid selector list

A downside to using a selector list is that a single unsupported selector in the selector list invalidates the entire rule.

Consider the following two CSS rule sets:

```css
h1 {
  font-family: sans-serif;
}
h2:invalid-pseudo {
  font-family: sans-serif;
}
h3 {
  font-family: sans-serif;
}
```

```css
h1,
h2:invalid-pseudo,
h3 {
  font-family: sans-serif;
}
```

They are not equivalent. In the first rule set, styles will be applied on the `h1` and `h3` elements, but the `h2:invalid-pseudo` rule will not be parsed. In the second rule set, because one selector in the list is invalid, the entire rule will not be parsed. Because of this, no style will be applied to the `h1` and `h3` elements as when any selector in a list of selectors in invalid, the entire style block will be ignored.

### Forgiving selector list

A way to remedy the [invalid selector list](#invalid_selector_list) problem is to use the [:is()](Web-CSS-Reference-Selectors--is--4becd998bb.md) or the [:where()](Web-CSS-Reference-Selectors--where--034a76ae5c.md) pseudo-class, which accept a forgiving selector list. Each selector in a forgiving selector list is parsed individually. So any invalid selectors in the list are ignored and the valid ones are used.

Carrying on from the previous example, the following two CSS rule sets are now equivalent:

```css
h1 {
  font-family: sans-serif;
}
h2:maybe-unsupported {
  font-family: sans-serif;
}
h3 {
  font-family: sans-serif;
}
```

```css
:is(h1, h2:maybe-unsupported, h3) {
  font-family: sans-serif;
}
```

The difference between the two is that the specificity of `:is()` is its most specific argument, whereas the `:where()` selector and the forgiving selector list parameter do not add any specificity weight.

### Relative selector list

A relative selector list is a comma-separated selector list parsed as [relative selectors](Web-CSS-Guides-Selectors-Selector_structure--812e621b00.md), which begin with an explicit or implied combinator.

```css
h2:has(+ p, + ul.red) {
  font-style: italic;
}
```

In the above example, the italic style will be applied to any `h2` heading that is immediately followed by `<p>` or `<ul class="red">`. Note that pseudo-elements and the `:has()` selector are not valid within the [`:has()`](Web-CSS-Reference-Selectors--has--96d5097472.md) relative selector list.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Selector_list)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Selector_list)

## See also

- The [`:is()`](Web-CSS-Reference-Selectors--is--4becd998bb.md) and [`:where()`](Web-CSS-Reference-Selectors--where--034a76ae5c.md) pseudo-classes accept forgiving selector lists.
- The [`:not()`](Web-CSS-Reference-Selectors--not--ec30b6377e.md) pseudo-class accepts a regular selector list
- The [`:has()`](Web-CSS-Reference-Selectors--has--96d5097472.md) pseudo-class accepts a relative selector list.
- [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md) module
- [Selectors and combinators](Web-CSS-Guides-Selectors-Selectors_and_combinators--a61fcb71e4.md)
