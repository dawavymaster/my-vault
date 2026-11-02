---
title: MDN — CSS nesting at-rules
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Nesting/At-rules
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0d3e00e69474f015d31818955c14839a16eb46a7c76156066830ea4f424f4cb2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 322
---

# MDN — CSS nesting at-rules

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Using container size and style queries](Web-CSS-Guides-Containment-Container_size_and_style_queries--6c0ebf8f25.md) · [CSS nesting](Web-CSS-Guides-Nesting--06bde183d7.md) · [CSS nesting and specificity](Web-CSS-Guides-Nesting-Nesting_and_specificity--01c4ab1346.md) · [Using CSS nesting](Web-CSS-Guides-Nesting-Using--369e006ea9.md) · [At-rules](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) · [`@container` CSS at-rule](Web-CSS-Reference-At-rules--container--a7e66e5148.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Nesting/At-rules) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/nesting/at-rules/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/nesting/at-rules/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

Any [at-rule](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) whose body contains style rules can be nested inside another style rule using CSS nesting. Style rules nested inside at-rules take their nesting selector definition from the nearest ancestor style rule. Properties can be directly included inside a nested at-rule, acting as if they were nested in a `& {...}` block.

## at-rules that can be nested

- [@media](Web-CSS-Reference-At-rules--media--680d5f3b8d.md)
- [@supports](Web-CSS-Reference-At-rules--supports--839e2c398e.md)
- [@layer](Web-CSS-Reference-At-rules--layer--f3dc42e736.md)
- [@scope](Web-CSS-Reference-At-rules--scope--b8766e1f98.md)
- [@container](Web-CSS-Reference-At-rules--container--a7e66e5148.md)
- [@starting-style](Web-CSS-Reference-At-rules--starting-style--09664ab03a.md)

## Examples

### Nesting `@media` at-rule

In this example we see three blocks of CSS. The first one shows how to write typical at-rule nesting, the second is an expanded way of writing the nesting as the browser parses it, and the third one shows the non-nested equivalent.

#### Nested CSS

```css
.foo {
  display: grid;
  @media (orientation: landscape) {
    grid-auto-flow: column;
  }
}
```

#### Expanded nested CSS

```css
.foo {
  display: grid;
  @media (orientation: landscape) {
    & {
      grid-auto-flow: column;
    }
  }
}
```

#### Non-nested equivalent

```css
.foo {
  display: grid;
}

@media (orientation: landscape) {
  .foo {
    grid-auto-flow: column;
  }
}
```

### Multiple nested `@media` at-rules

At-rules can be nested within other at-rules. Below you can see an example of this, and how it would be written without nesting.

#### Nested at-rules

```css
.foo {
  display: grid;
  @media (orientation: landscape) {
    grid-auto-flow: column;
    @media (width >= 1024px) {
      max-inline-size: 1024px;
    }
  }
}
```

#### Non-nested equivalent

```css
.foo {
  display: grid;
}
@media (orientation: landscape) {
  .foo {
    grid-auto-flow: column;
  }
}
@media (orientation: landscape) and (width >= 1024px) {
  .foo {
    max-inline-size: 1024px;
  }
}
```

### Nesting Cascade Layers (`@layer`)

[Cascade Layers](Web-CSS-Reference-At-rules--layer--f3dc42e736.md) can be nested to [create child-layers](Web-CSS-Reference-At-rules--layer--f3dc42e736.md). These are joined with a `.` (dot).

#### Defining the parent & child layers

We start by defining the named cascade layers, prior to using them, without any style assignments.

```css
@layer base {
  @layer support;
}
```

#### Assigning rules to layers with nesting

Here the `.foo` selector assigns its rules to the **base** `@layer`. The nested **support** `@layer` creates the `base.support` sub-layer, and the `&` nesting selector is used to create the rules for the `.foo .bar` selector.

```css
.foo {
  @layer base {
    block-size: 100%;
    @layer support {
      & .bar {
        min-block-size: 100%;
      }
    }
  }
}
```

#### Equivalent without nesting

```css
@layer base {
  .foo {
    block-size: 100%;
  }
}
@layer base.support {
  .foo .bar {
    min-block-size: 100%;
  }
}
```

## See also

- [CSS Nesting](Web-CSS-Guides-Nesting--06bde183d7.md) module
- [`&` nesting selector](Web-CSS-Reference-Selectors-Nesting_selector--a4356351ae.md)
- [Using CSS nesting](Web-CSS-Guides-Nesting-Using--369e006ea9.md)
- [Nesting and specificity](Web-CSS-Guides-Nesting-Nesting_and_specificity--01c4ab1346.md)
- [Nesting container queries](Web-CSS-Guides-Containment-Container_size_and_style_queries--6c0ebf8f25.md)
