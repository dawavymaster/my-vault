---
title: MDN — & nesting selector
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Nesting_selector
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cf88c95081f0c7e6eb98cd8f24a29e9be8fdfca2026ad3458b078436274c2dee
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 564
---

# MDN — & nesting selector

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](../web-api/Web-API-Document--50ea3a2869.md) · [CSS nesting](Web-CSS-Guides-Nesting--06bde183d7.md) · [CSS nesting at-rules](Web-CSS-Guides-Nesting-At-rules--e9993ae506.md) · [CSS nesting and specificity](Web-CSS-Guides-Nesting-Nesting_and_specificity--01c4ab1346.md) · [Using CSS nesting](Web-CSS-Guides-Nesting-Using--369e006ea9.md) · [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Nesting_selector) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/nesting_selector/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/nesting_selector/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-selector`
- browser-compat: `css.selectors.nesting`

## Reference text

The CSS **`&` nesting selector** explicitly states the relationship between parent and child rules when using [CSS nesting](Web-CSS-Guides-Nesting--06bde183d7.md). It makes the nested child rule selectors _relative to the parent element_. Without the `&` nesting selector, the child rule selector selects child elements. The child rule selectors have the same [specificity](Web-CSS-Guides-Nesting-Nesting_and_specificity--01c4ab1346.md) weight as if they were within [:is()](Web-CSS-Reference-Selectors--is--4becd998bb.md).

> [!NOTE]
> _Child rule_ does not mean _child element selector_. A child rule can target parent element or child elements depending on use of the `&` nesting selector.

If not used in nested style rule, the `&` nesting selector represents the [scoping root](Web-CSS-Reference-Selectors--scope--3142de7e72.md).

## Syntax

```css-nolint
/* Nested directly — adds whitespace (descendant) */
parentRule {
  & childRule { }
}

/* Attached to parent — no whitespace (e.g., pseudo-class, compound selector) */
parentRule {
  &:pseudo-class { }
}

/* Reversed context — & placed after another selector */
parentRule {
  otherRule & { }
}
```

## Description

### `&` nesting selector and whitespace

Consider the following code where nesting is done _without_ the `&` nesting selector.

```css
.parent-rule {
  /* parent rule properties */
  .child-rule {
    /* child rule properties */
  }
}
```

When the browser parses the nested selectors, it automatically adds whitespace between the selectors to create a new CSS selector rule. The following code shows the equivalent non-nested rules:

```css
.parent-rule {
  /* parent rule style properties */
}

.parent-rule .child-rule {
  /* style properties for .child-rule descendants for .parent-rule ancestors */
}
```

When the nested rule needs to be attached (with no whitespace) to the parent rule, such as when using a [pseudo-class](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) or creating [compound selectors](Web-CSS-Guides-Selectors-Selector_structure--812e621b00.md), the `&` nesting selector must be immediately prepended to achieve the desired effect.

Consider an example where we want to style an element, providing styles to be applied at all times, and also nesting some styles to be applied only on hover. If the `&` nesting selector is not included, whitespace is added and we end up with a ruleset that applies the nested styles to any _hovered descendant of the parent rule selector_. This is, however, not what we want.

```css
.parent-rule {
  /* parent rule properties */
  :hover {
    /* child rule properties */
  }
}

/* the browser parses the above nested rules as shown below */
.parent-rule {
  /* parent rule properties */
}

.parent-rule *:hover {
  /* child rule properties */
}
```

With the `&` nesting selector added with no whitespace, the elements matched by the parent rule will be styled when hovered.

```css
.parent-rule {
  /* parent rule properties */
  &:hover {
    /* child rule properties */
  }
}

/* the browser parses the above nested rules as shown below */
.parent-rule {
  /* parent rule properties */
}

.parent-rule:hover {
  /* child rule properties */
}
```

### Appending the `&` nesting selector

The `&` nesting selector can also be appended to reverse the context of the rules.

```css
.card {
  /* .card styles */
  .featured & {
    /* .featured .card styles */
  }
}

/* the browser parses above nested rules as */

.card {
  /* .card styles */
}

.featured .card {
  /* .featured .card styles */
}
```

The `&` nesting selector can be placed multiple times:

```css
.card {
  /* .card styles */
  .featured & & & {
    /* .featured .card .card .card styles */
  }
}

/* the browser parses above nested rules as */

.card {
  /* .card styles */
}

.featured .card .card .card {
  /* .featured .card .card .card styles */
}
```

### Cannot represent pseudo-elements

The `&` selector is equivalent to the [:is()](Web-CSS-Reference-Selectors--is--4becd998bb.md) selector, and has the same limitation that it cannot represent pseudo-elements.

For example, with the following style rule, no generated content will be styled red, even when nested in `<div class="important">`, because `.important :is(.foo::before)` cannot match anything.

```css
.foo::before {
  content: "Hello";

  .important & {
    color: red;
  }
}
```

This limitation also applies to [nested at-rules](Web-CSS-Guides-Nesting-At-rules--e9993ae506.md), whose properties are implicitly wrapped in an `&` selector. For example, with the following rule, no generated content will be styled red, even on a small screen, because the `color: red` property is implicitly wrapped in an `&` selector, which in this case is `:is(.foo::before)`.

```css
.foo::before {
  content: "Hello";

  @media (width < 600px) {
    color: red;
  }
}
```

## Examples

Both of the following examples produce the same output. The first one uses normal CSS styles and the second one uses the `&` nesting selector.

### Using normal CSS styles

This example uses normal CSS styling.

#### HTML

```html
<p class="example">
  This paragraph <a href="#">contains a link</a>, try hovering or focusing it.
</p>
```

#### CSS

```css
.example {
  font-family: system-ui;
  font-size: 1.2rem;
}

.example > a {
  color: tomato;
}

.example > a:hover,
.example > a:focus {
  color: ivory;
  background-color: tomato;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Nesting_selector)

### Using `&` in nested CSS styles

This example uses nested CSS styling.

#### HTML

```html
<p class="example">
  This paragraph <a href="#">contains a link</a>, try hovering or focusing it.
</p>
```

#### CSS

```css
.example {
  font-family: system-ui;
  font-size: 1.2rem;
  & > a {
    color: tomato;
    &:hover,
    &:focus {
      color: ivory;
      background-color: tomato;
    }
  }
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Nesting_selector)

### Using `&` outside nested rule

If not used in a nested style rule, `&` represents the [scoping root](Web-CSS-Reference-Selectors--scope--3142de7e72.md). In this case, all styles apply to the [document](../web-api/Web-API-Document--50ea3a2869.md).

```html
<p>Hover over the output box to change document's background color.</p>
```

```css
& {
  color: blue;
  font-weight: bold;
}

&:hover {
  background-color: wheat;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Nesting_selector)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Nesting_selector)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Nesting_selector)

## See also

- [Using CSS nesting](Web-CSS-Guides-Nesting-Using--369e006ea9.md)
- [CSS nesting](Web-CSS-Guides-Nesting--06bde183d7.md) module
- [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md) module
