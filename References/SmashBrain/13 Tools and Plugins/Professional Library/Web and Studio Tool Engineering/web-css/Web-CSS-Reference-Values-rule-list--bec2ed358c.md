---
title: MDN — `<rule-list>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/rule-list
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ec46f7f8fba234a785958ef59644d729f373d1efec765f5193a4efbf3b9e93ff
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 313
---

# MDN — `<rule-list>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`@custom-media` CSS at-rule](Web-CSS-Reference-At-rules--custom-media--0113dc7e25.md) · [`@media` CSS at-rule](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) · [`@supports` CSS at-rule](Web-CSS-Reference-At-rules--supports--839e2c398e.md) · [CSS data types](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/rule-list) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/rule-list/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/rule-list/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- spec-urls: `https://drafts.csswg.org/css-syntax-3/#typedef-rule-list`

## Reference text

The **`<rule-list>`** [CSS](Web-CSS--2f6ea8623d.md) [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) represents a sequence of **zero or more CSS rules**. It is used to define places in CSS where multiple rules may appear, such as the top level of a stylesheet or inside grouping at-rules like `@media` or `@supports`.

A `<rule-list>` is not written directly. Instead, it describes how the CSS parser collects and interprets rules inside a block or stylesheet.

## Syntax

A `<rule-list>` is defined as a sequence of **zero or more**:

- **Style rules** (e.g., `p { color: red; }`).
- **Qualified at-rules** (e.g., `@media (width < 600px) { ... }`).
- **Ignored statements** (e.g., parse errors handled by the parser, which the parser automatically skips).

All whitespace, comments, and invalid or malformed constructs are handled according to the CSS parser rules.

## Description

The `<rule-list>` type appears in the specification anywhere CSS is defined to contain a "list of rules."

Examples include:

- The **top level** of a stylesheet.
- The body of **grouping at-rules** like `@media`, `@custom-media`, `@supports`, `@layer`, `@container`.
- The contents of **nesting selectors** (CSS Nesting).

Although authors cannot explicitly write `<rule-list>`, understanding it is crucial when interpreting how CSS parses nested structures, how invalid rules are dropped, and how the cascade forms within conditional blocks.

## Examples

### A `<rule-list>` in a stylesheet

The following stylesheet is treated as a `<rule-list>` containing two style rules and an at-rule.

```css
p {
  margin: 0;
}

h1 {
  font-size: 2rem;
}

@media (width < 600px) {
  body {
    background: lightgray;
  }
}
```

### A `<rule-list>` inside `@media` at-rule

The block contained inside an `@media` at-rule is a `<rule-list>` containing one or more style rules. The following example contains two style rules.

```css
@media (prefers-color-scheme: dark) {
  main {
    background: black;
    color: white;
  }

  a {
    color: skyblue;
  }
}
```

### Invalid rules inside a `<rule-list>`

The invalid token sequence (`!invalid-rule`) is ignored by the parser. The rest of the rules form a valid `<rule-list>`.

```plain
body {
  color: black;
}

!invalid-rule

@supports (display: grid) {
  section {
    display: grid;
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/rule-list)

## See also

- CSS [@supports](Web-CSS-Reference-At-rules--supports--839e2c398e.md) at-rule
- CSS [@media](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) at-rule
- CSS [@custom-media](Web-CSS-Reference-At-rules--custom-media--0113dc7e25.md) at-rule
