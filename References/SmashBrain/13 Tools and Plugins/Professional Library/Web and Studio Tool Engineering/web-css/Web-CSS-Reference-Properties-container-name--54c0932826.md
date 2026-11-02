---
title: MDN — `container-name` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/container-name
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 949cb31a0a67ce85e309ce8cfc0a6d06b540d22e8df568f95fc98b60290b86c4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 657
---

# MDN — `container-name` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using container scroll-state queries](Web-CSS-Guides-Conditional_rules-Container_scroll-state_queries--e7e62f5d54.md) · [CSS container queries](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md) · [Using container size and style queries](Web-CSS-Guides-Containment-Container_size_and_style_queries--6c0ebf8f25.md) · [`@container` CSS at-rule](Web-CSS-Reference-At-rules--container--a7e66e5148.md) · [`container` CSS property](Web-CSS-Reference-Properties-container--bc8d4ea37b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/container-name) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/container-name/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/container-name/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.container-name`

## Reference text

The **container-name** [CSS](Web-CSS--2f6ea8623d.md) property specifies a list of query container names used by the [@container](Web-CSS-Reference-At-rules--container--a7e66e5148.md) at-rule in a [container query](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md).

## Syntax

```css
container-name: none;

/* A single name */
container-name: my-layout;

/* Multiple names */
container-name: my-page-layout my-component-library;

/* Global Values */
container-name: inherit;
container-name: initial;
container-name: revert;
container-name: revert-layer;
container-name: unset;
```

### Values

This property is specified as a space-separated list of `<custom-ident>` values or the keyword `none`:

- `none`
  - : The default value. The query container has no name.

- [custom-ident](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md)
  - : A case-sensitive string that is used to identify the container.
    The following conditions apply:
    - The name must not equal `or`, `and`, `not`, or `default`.
    - The name value must not be in quotes.
    - The dashed ident intended to denote author-defined identifiers (e.g., `--container-name`) is permitted.
    - A list of multiple names separated by a space is allowed.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/container-name)

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/container-name)

## Description

With no name specified, a container query will apply styles to elements based on attributes such as the [size](Web-CSS-Guides-Containment-Container_size_and_style_queries--6c0ebf8f25.md) or [scroll-state](Web-CSS-Guides-Conditional_rules-Container_scroll-state_queries--e7e62f5d54.md) of the nearest ancestor with a [containment context](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md).

> [!NOTE]
> Size containers' descendants can be sized using [container query length units](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md).

When a containment context is given a name, it can be specifically targeted by setting that name on a [@container](Web-CSS-Reference-At-rules--container--a7e66e5148.md) at-rule.

It is possible to create a query container by assigning a `container-name` to an element, and then query only the existence of that name in the associated `@container` at-rule, with no query expression specified. These so-called [**name-only container queries**](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md) enable selectively applying styles to elements based only on whether they have an ancestor with a specific `container-name` set.

## Examples

### Using a container name

Given the following HTML example which is a card component with a title and some text:

```html
<div class="card">
  <div class="post-meta">
    <h2>Card title</h2>
    <p>My post details.</p>
  </div>
  <div class="post-excerpt">
    <p>
      A preview of my <a href="https://example.com">blog post</a> about cats.
    </p>
  </div>
</div>
```

To create a containment context, add the `container-type` property to an element in CSS.
The following example creates two containment contexts, one for the card meta information and one for the post excerpt:

> [!NOTE]
> A shorthand syntax for these declarations are described in the [container](Web-CSS-Reference-Properties-container--bc8d4ea37b.md) page.

```css
.post-meta {
  container-type: inline-size;
}

.post-excerpt {
  container-type: inline-size;
  container-name: excerpt;
}
```

Writing a container query via the [@container](Web-CSS-Reference-At-rules--container--a7e66e5148.md) at-rule will apply styles to the elements of the container when the query evaluates to true.
The following example has two container queries, one that will apply only to the contents of the `.post-excerpt` element and one that will apply to both the `.post-meta` and `.post-excerpt` contents:

```css
@container excerpt (width >= 400px) {
  p {
    visibility: hidden;
  }
}

@container (width >= 400px) {
  p {
    font-size: 2rem;
  }
}
```

For more information on writing container queries, see the [CSS Container Queries](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md) page.

### Using multiple container names

You can also provide multiple names to a container context separated by a space:

```css
.post-meta {
  container-type: inline-size;
  container-name: meta card;
}
```

This will allow you to target the container using either name in the [@container](Web-CSS-Reference-At-rules--container--a7e66e5148.md) at-rule.
This is useful if you want to target the same container with multiple container queries where either condition could be true:

```css
@container meta (width <= 500px) {
  p {
    visibility: hidden;
  }
}

@container card (width <= 200px) {
  h2 {
    font-size: 1.5em;
  }
}
```

### Using a name-only container query

This example demonstrates how to use a [name-only container query](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md).

#### HTML

We include a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) with an `id` of `container`, and three [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) elements, two inside the container, and one outside the container:

```html live-sample_name-only
<div id="container">
  <p>I'm in the container.</p>
  <p>I'm also in the container.</p>
</div>
<p>I'm not in the container.</p>
```

#### CSS

We assign a name to the container:

```css live-sample_name-only
#container {
  container-name: my-container;
}
```

We can then selectively apply styles only to elements inside containers with that name set, as shown in the next snippet.

```css live-sample_name-only
@container my-container {
  p {
    background-color: lime;
    font-size: 1.3rem;
    width: 50vw;
    padding: 0.5rem;
    font-family: sans-serif;
  }
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/container-name)

The specified styles should be applied only to the first and second [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) elements, but not to the third.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/container-name)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/container-name)

## See also

- [CSS container queries](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md)
- [Using container size and style queries](Web-CSS-Guides-Containment-Container_size_and_style_queries--6c0ebf8f25.md)
- [Using container scroll-state queries](Web-CSS-Guides-Conditional_rules-Container_scroll-state_queries--e7e62f5d54.md)
- [@container](Web-CSS-Reference-At-rules--container--a7e66e5148.md) at-rule
- CSS [container](Web-CSS-Reference-Properties-container--bc8d4ea37b.md) shorthand property
- CSS [container-type](Web-CSS-Reference-Properties-container-type--5900aa71a5.md) property
- CSS [content-visibility](Web-CSS-Reference-Properties-content-visibility--14e369d9af.md) property
