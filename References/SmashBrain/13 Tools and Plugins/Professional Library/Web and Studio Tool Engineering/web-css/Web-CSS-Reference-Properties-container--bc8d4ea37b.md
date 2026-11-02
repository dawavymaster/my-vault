---
title: MDN — `container` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/container
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0376f82cb1aad97324fc88190cb20778627f0e55f3fcb60c2ac82da6da640a83
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 221
---

# MDN — `container` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) · [CSS container queries](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md) · [Using container size and style queries](Web-CSS-Guides-Containment-Container_size_and_style_queries--6c0ebf8f25.md) · [`@container` CSS at-rule](Web-CSS-Reference-At-rules--container--a7e66e5148.md) · [`contain` CSS property](Web-CSS-Reference-Properties-contain--d523e131ee.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/container) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/container/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/container/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-shorthand-property`
- browser-compat: `css.properties.container`

## Reference text

The **container** [shorthand](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) [CSS](Web-CSS--2f6ea8623d.md) property establishes the element as a query container and specifies the name and type of the [containment context](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md) used in a [container query](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md).

## Constituent properties

This property is a shorthand for the following CSS properties:

- [container-name](Web-CSS-Reference-Properties-container-name--54c0932826.md)
- [container-type](Web-CSS-Reference-Properties-container-type--5900aa71a5.md)

## Syntax

```css
/* <container-name> */
container: my-layout;

/* <container-name> / <container-type> */
container: my-layout / size;

/* Global Values */
container: inherit;
container: initial;
container: revert;
container: revert-layer;
container: unset;
```

### Values

- `<container-name>`
  - : A case-sensitive name for the containment context.
    More details on the syntax are covered in the [container-name](Web-CSS-Reference-Properties-container-name--54c0932826.md) property page.
- `<container-type>`
  - : The type of containment context.
    More details on the syntax are covered in the [container-type](Web-CSS-Reference-Properties-container-type--5900aa71a5.md) property page.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/container)

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/container)

## Examples

### Establishing inline size containment

Given the following HTML example which is a card component with an image, a title, and some text:

```html
<div class="post">
  <div class="card">
    <h2>Card title</h2>
    <p>Card content</p>
  </div>
</div>
```

The explicit way to create a container context is to declare a `container-type` with an optional `container-name`:

```css
.post {
  container-type: inline-size;
  container-name: sidebar;
}
```

The `container` shorthand is intended to make this definable in a single declaration:

```css
.post {
  container: sidebar / inline-size;
}
```

You can then target that container by name using the [@container](Web-CSS-Reference-At-rules--container--a7e66e5148.md) at-rule:

```css
@container sidebar (width >= 400px) {
  /* <stylesheet> */
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/container)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/container)

## See also

- [CSS container queries](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md)
- [Using container size and style queries](Web-CSS-Guides-Containment-Container_size_and_style_queries--6c0ebf8f25.md)
- [@container](Web-CSS-Reference-At-rules--container--a7e66e5148.md) at-rule
- CSS [contain](Web-CSS-Reference-Properties-contain--d523e131ee.md) property
- CSS [container-type](Web-CSS-Reference-Properties-container-type--5900aa71a5.md) property
- CSS [container-name](Web-CSS-Reference-Properties-container-name--54c0932826.md) property
- CSS [content-visibility](Web-CSS-Reference-Properties-content-visibility--14e369d9af.md) property
