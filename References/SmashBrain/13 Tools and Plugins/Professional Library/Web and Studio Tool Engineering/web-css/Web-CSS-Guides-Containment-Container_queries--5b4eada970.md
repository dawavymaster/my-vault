---
title: MDN — CSS container queries
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Container_queries
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 82b37766a4607a3cc0efe9939848e54d344f2eda59d5b1d1681203a410ca75ad
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1121
---

# MDN — CSS container queries

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) · [Using anchored container queries](Web-CSS-Guides-Anchor_positioning-Anchored_container_queries--5b0742fa9d.md) · [Fallback options and conditional hiding for overflow](Web-CSS-Guides-Anchor_positioning-Try_options_hiding--b1c1b27caa.md) · [Using container scroll-state queries](Web-CSS-Guides-Conditional_rules-Container_scroll-state_queries--e7e62f5d54.md) · [Using container size and style queries](Web-CSS-Guides-Containment-Container_size_and_style_queries--6c0ebf8f25.md) · [Using CSS containment](Web-CSS-Guides-Containment-Using--8bc61fe8bf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Container_queries) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/containment/container_queries/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/containment/container_queries/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

Container queries enable you to apply styles to an element based on certain attributes of its container:

- The [container-name](Web-CSS-Reference-Properties-container-name--54c0932826.md).
- The container's size.
- Styles applied to the container.
- The container's scroll-state or that of its scrolling ancestor.
- Whether the container is [anchor-positioned](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) and has a [position-try fallback option](Web-CSS-Guides-Anchor_positioning-Try_options_hiding--b1c1b27caa.md) applied to it.

Container queries are an alternative to [media queries](Web-CSS-Guides-Media_queries--5f79203313.md), which apply styles to elements based on viewport size or other device characteristics.

This article provides an introduction to using container queries, specifically focusing on size container queries. Other guides discuss [style](Web-CSS-Guides-Containment-Container_size_and_style_queries--6c0ebf8f25.md), [scroll-state](Web-CSS-Guides-Conditional_rules-Container_scroll-state_queries--e7e62f5d54.md), and [anchored](Web-CSS-Guides-Anchor_positioning-Anchored_container_queries--5b0742fa9d.md) container queries in detail.

[Source image: Two different query types. First, a media query based on the viewport's width, which is the full width of the browser. Second, a container query based on the width of a container element.](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Container_queries/container-query.svg)

## Using container size queries

While container queries apply styles based on the container name or type, container size queries apply styles specifically based on the container's dimensions. To use container size queries, you need to declare a [containment context](#naming_containment_contexts) on an element so that the browser knows you might want to query the dimensions of this container later.
To do this, use the [container-type](Web-CSS-Reference-Properties-container-type--5900aa71a5.md) property with a value of `size`, `inline-size`, or `normal`.

These values have the following effects:

- `size`
  - : The query will be based on the [inline and block](Web-CSS-Guides-Logical_properties_and_values-Basic_concepts--64ccc6c1a0.md) dimensions of the container.
    Applies layout, style, and size [containment](Web-CSS-Guides-Containment-Using--8bc61fe8bf.md) to the container.
- `inline-size`
  - : The query will be based on the [inline](Web-CSS-Guides-Logical_properties_and_values-Basic_concepts--64ccc6c1a0.md) dimensions of the container.
    Applies layout, style, and inline-size containment to the element.
- `normal`
  - : The default value. The element is not a query container for any container size queries, but can still be used as a query container for [name-only container queries](#name-only_container_queries) or container style queries.

Consider the following example of a card component for a blog post with a title and some text:

```html
<div class="post">
  <div class="card">
    <h2>Card title</h2>
    <p>Card content</p>
  </div>
</div>
```

You can create a containment context using the `container-type` property:

```css
.post {
  container-type: inline-size;
}
```

Next, use the [@container](Web-CSS-Reference-At-rules--container--a7e66e5148.md) at-rule to define a container query.
The query in the following example will apply styles to elements based on the size of the nearest ancestor with a containment context.
Specifically, this query will apply a larger font size for the card title if the container is wider than `700px`:

```css
/* Default heading styles for the card title */
.card h2 {
  font-size: 1em;
}

/* If the container is larger than 700px */
@container (width > 700px) {
  .card h2 {
    font-size: 2em;
  }
}
```

Using container queries, the card can be reused in multiple areas of a page without needing to know specifically where it will be placed each time.
If the container with the card is narrower than `700px`, the font of the card title will be small, and if the card is in a container that's wider than `700px`, the font of the card title will be bigger.

For more information on the syntax of container queries, see the [@container](Web-CSS-Reference-At-rules--container--a7e66e5148.md) page.

## Naming containment contexts

In the previous section, a container query applied styles based on the nearest ancestor with a containment context.
It's possible to give a containment context a name using the [container-name](Web-CSS-Reference-Properties-container-name--54c0932826.md) property. Once named, the name can be used in a `@container` query so as to target a specific container.
The following example creates a containment context with the name `sidebar`:

```css
.post {
  container-type: inline-size;
  container-name: sidebar;
}
```

You can then target this containment context using the `@container` at-rule:

```css
@container sidebar (width > 700px) {
  .card {
    font-size: 2em;
  }
}
```

More information on naming containment contexts is available on the [container-name](Web-CSS-Reference-Properties-container-name--54c0932826.md) page.

## Name-only container queries

As well as using a [container-name](Web-CSS-Reference-Properties-container-name--54c0932826.md) along with a [`<container-query>`](Web-CSS-Reference-At-rules--container--a7e66e5148.md), you can query a container using just its name. These so-called **name-only container queries** enable selectively applying styles to elements based on whether they have an ancestor with a specific `container-name` set.

For example, consider the following HTML:

```html
<div id="container">
  <p>I'm in the container.</p>
  <p>I'm also in the container.</p>
</div>
<p>I'm not in the container.</p>
```

If we assign a name to the container:

```css
#container {
  container-name: my-container;
}
```

We can then selectively apply styles only to elements inside that container:

```css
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

In this example, the specified styles would be applied only to the first and second [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) elements, but not to the third.

## Shorthand container syntax

The shorthand way of declaring a containment context is to use the `container` property:

```css
.post {
  container: sidebar / inline-size;
}
```

For more information on this property, see the [container](Web-CSS-Reference-Properties-container--bc8d4ea37b.md) reference.

## Container query length units

When applying styles to the descendants of a container using size container queries (that is, its [container-type](Web-CSS-Reference-Properties-container-type--5900aa71a5.md) is set to `size` or `inline-size`), you can use container query length units.
These units specify a length relative to the dimensions of a query container.
Components that use units of length relative to their container are more flexible to use in different containers without having to recalculate concrete length values.

If no eligible container is available for the query, the container query length unit defaults to the [small viewport unit](Web-CSS-Reference-Values-length--3aea6e399e.md) for that axis (`sv*`).

The container query length units are:

- `cqw`: 1% of a query container's width
- `cqh`: 1% of a query container's height
- `cqi`: 1% of a query container's inline size
- `cqb`: 1% of a query container's block size
- `cqmin`: The smaller value of either `cqi` or `cqb`
- `cqmax`: The larger value of either `cqi` or `cqb`

The following example uses the `cqi` unit to set the font size of a heading based on the inline size of the container:

```css
@container (width > 700px) {
  .card h2 {
    font-size: max(1.5em, 1.23em + 2cqi);
  }
}
```

For more information on these units, see the [Container query length units](Web-CSS-Reference-Values-length--3aea6e399e.md) reference.

## Fallbacks for container queries

For browsers that don't yet support container queries, [grid](Web-CSS-Reference-Properties-grid--92e48df561.md) and [flex](Web-CSS-Reference-Properties-flex--8a44a2eb92.md) can be used to create a similar effect for the card component used on this page.
The following example uses a [grid-template-columns](Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md) declaration to create a two-column layout for the card component.

```css
.card {
  display: grid;
  grid-template-columns: 2fr 1fr;
}
```

If you want to use a single-column layout for devices with a smaller viewport, you can use a media query to change the grid template:

```css
@media (width <= 700px) {
  .card {
    grid-template-columns: 1fr;
  }
}
```

## See also

- [Media queries](Web-CSS-Guides-Media_queries--5f79203313.md)
- CSS [@container](Web-CSS-Reference-At-rules--container--a7e66e5148.md) at-rule
- CSS [contain](Web-CSS-Reference-Properties-contain--d523e131ee.md) property
- CSS [container](Web-CSS-Reference-Properties-container--bc8d4ea37b.md) shorthand property
- CSS [container-name](Web-CSS-Reference-Properties-container-name--54c0932826.md) property
- CSS [content-visibility](Web-CSS-Reference-Properties-content-visibility--14e369d9af.md) property
- [Using container size and style queries](Web-CSS-Guides-Containment-Container_size_and_style_queries--6c0ebf8f25.md)
- [Using container scroll-state queries](Web-CSS-Guides-Conditional_rules-Container_scroll-state_queries--e7e62f5d54.md)
- [Using anchored container queries](Web-CSS-Guides-Anchor_positioning-Anchored_container_queries--5b0742fa9d.md)
- [Say Hello to CSS Container Queries](https://ishadeed.com/article/say-hello-to-css-container-queries/) by Ahmad Shadeed
- [Container Queries: a Quick Start Guide](https://www.oddbird.net/2021/04/05/containerqueries/)
- [Collection of Container Queries articles](https://github.com/sturobson/Awesome-Container-Queries)
