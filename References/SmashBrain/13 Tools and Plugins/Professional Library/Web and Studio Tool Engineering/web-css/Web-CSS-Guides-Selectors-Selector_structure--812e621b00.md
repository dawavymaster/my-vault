---
title: MDN — CSS selector structure
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Selectors/Selector_structure
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c60a0988027a46338cf65f8511f17d1f06dcb6b5d3a96aaaf2a16c1de704bf19
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 672
---

# MDN — CSS selector structure

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: querySelector() method](../web-api/Web-API-Document-querySelector--9e4e04059a.md) · [Document: querySelectorAll() method](../web-api/Web-API-Document-querySelectorAll--02146c012d.md) · [CSS pseudo-elements](Web-CSS-Guides-Pseudo-elements--65c0340b34.md) · [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md) · [CSS selectors and combinators](Web-CSS-Guides-Selectors-Selectors_and_combinators--a61fcb71e4.md) · [`:has()` CSS pseudo-class](Web-CSS-Reference-Selectors--has--96d5097472.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Selectors/Selector_structure) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/selectors/selector_structure/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/selectors/selector_structure/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`
- spec-urls: `https://drafts.csswg.org/selectors/`

## Reference text

The CSS selector represents a particular pattern of element or elements in a tree structure. The term "selector" can refer to a [simple selector](#simple_selector), a [compound selector](#compound_selector), or a [complex selector](#complex_selector). When included in the `:has()` pseudo-class as a parameter, these selectors are referred to as [relative selectors](#relative_selector), representing elements relative to one or more anchor elements.

These selectors can be combined into a comma-separated [selector list](#selector_list). If any selector in a [non-forgiving selector](Web-CSS-Reference-Selectors-Selector_list--074a40ebe6.md) list is invalid, the entire selector list is invalidated.

## Simple selector

A **simple selector** is a selector with a single component, such as a single type selector, attribute selector, or pseudo-class, that's not used in combination with or contains any other selector component or combinator. A given element is said to match a simple selector when that simple selector accurately describes the element. Any selector that contains a single [basic selector](Web-CSS-Guides-Selectors-Selectors_and_combinators--a61fcb71e4.md), [attribute selector](Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md), [pseudo-class](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md), or [pseudo-element](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) selector is a simple selector.

```css
#myId {
}

[pattern*="\d"] {
}
```

## Compound selector

A **compound selector** is a sequence of [simple selectors](#simple_selector) that are not separated by a [combinator](Web-CSS-Guides-Selectors-Selectors_and_combinators--a61fcb71e4.md). A compound selector represents a set of simultaneous conditions on a single element. A given element is said to match a compound selector when the element matches all the simple selectors in the compound selector.

```css
a#selected {
}

[type="checkbox"]:checked:focus {
}
```

In a compound selector, the [type selector](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Type_selectors) or [universal selector](Web-CSS-Reference-Selectors-Universal_selectors--3f06e8f3b1.md) must come first in the sequence of selectors. Only one type selector or universal selector is allowed in the sequence. As whitespace represents the [descendant combinator](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Descendant_combinator), no whitespace is allowed between the simple selectors that make up a compound selector.

## Complex selector

A **complex selector** is a sequence of one or more simple and/or compound selectors that are separated by combinators, including the white space [descendant combinator](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Descendant_combinator).

A complex selector represents a set of simultaneous conditions on a set of elements.

```css
a#selected > .icon {
}

.box h2 + p {
}
```

Selectors can be read from right to left. For example, `a#selected > .icon` matches all elements with a class of `icon` that are the direct children of the `<a>` element with the id `selected`. The selector `.box h2 + p` matches the first `<p>`s to come immediately after any `<h2>` elements that are descendants of any element with the class of `box`.

## Selector list

A [**selector list**](Web-CSS-Reference-Selectors-Selector_list--074a40ebe6.md) is a comma-separated list of simple, compound, and/or complex selectors. A given element is said to match a selector list when the element matches any (at least one) of the selectors in that selector list.

```css
#main,
article.heading {
}
```

If any selector in a [non-forgiving selector](Web-CSS-Reference-Selectors-Selector_list--074a40ebe6.md) list is invalid, the entire selector list is invalidated.

```css
#main,
:bad-pseudoclass,
.validClass {
  /* `:bad-pseudoclass` is invalid, invalidating this style block */
}
```

The [:is()](Web-CSS-Reference-Selectors--is--4becd998bb.md) and [:where()](Web-CSS-Reference-Selectors--where--034a76ae5c.md) pseudo-classes can be used to construct [forgiving selector lists](Web-CSS-Reference-Selectors-Selector_list--074a40ebe6.md).

## Relative selector

A **relative selector** is a selector representing an element relative to one or more anchor elements preceded by a combinator. Relative selectors that don't begin with an explicit combinator have an implied [descendant combinator](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Descendant_combinator).

Relative selectors cannot be used in a selector list. Rather, it is accepted within certain contexts, such as the [:has()](Web-CSS-Reference-Selectors--has--96d5097472.md) pseudo-class.

```css
:has(+ div#topic > #reference) {
}

:has(> .icon) {
}

dt:has(+ img) ~ dd {
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Selectors/Selector_structure)

## See also

- [CSS selectors and combinators](Web-CSS-Guides-Selectors-Selectors_and_combinators--a61fcb71e4.md)
- [Forgiving selector list](Web-CSS-Reference-Selectors-Selector_list--074a40ebe6.md)
- [Document.querySelector()](../web-api/Web-API-Document-querySelector--9e4e04059a.md)
- [Document.querySelectorAll()](../web-api/Web-API-Document-querySelectorAll--02146c012d.md)
- [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md) module
- [CSS pseudo-elements](Web-CSS-Guides-Pseudo-elements--65c0340b34.md) module
