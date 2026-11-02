---
title: MDN — `container-type` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/container-type
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 57ba48b58e63962be88e69de155f1afa31b6eb2525624eee9d2040f06e31eb62
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1213
---

# MDN — `container-type` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) · [Using anchored container queries](Web-CSS-Guides-Anchor_positioning-Anchored_container_queries--5b0742fa9d.md) · [Fallback options and conditional hiding for overflow](Web-CSS-Guides-Anchor_positioning-Try_options_hiding--b1c1b27caa.md) · [Using container scroll-state queries](Web-CSS-Guides-Conditional_rules-Container_scroll-state_queries--e7e62f5d54.md) · [CSS container queries](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/container-type) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/container-type/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/container-type/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.container-type`
- spec-urls: `['https://drafts.csswg.org/css-conditional-5/#container-type', 'https://drafts.csswg.org/css-anchor-position-2/#container-type-anchored']`

## Reference text

The **container-type** [CSS](Web-CSS--2f6ea8623d.md) property specifies the type of container context used in a container query.

## Syntax

```css
/* Keyword values */
container-type: normal;
container-type: size;
container-type: inline-size;
container-type: scroll-state;
container-type: anchored;

/* Two values */
container-type: size scroll-state;

/* Global Values */
container-type: inherit;
container-type: initial;
container-type: revert;
container-type: revert-layer;
container-type: unset;
```

### Values

This property is specified as one or two keyword values from the following list. In the two-value case, one must be `scroll-state` and the other must be `inline-size` or `size`:

- `anchored`
  - : Establishes a query container for anchored container queries on the container. In this case, the size of the element is not computed in isolation; no [containment](Web-CSS-Guides-Containment-Using--8bc61fe8bf.md) is applied.
- `inline-size`
  - : Establishes a query container for dimensional queries on the [inline axis](Web-CSS-Guides-Logical_properties_and_values-Basic_concepts--64ccc6c1a0.md) of the container.
    Applies [style](Web-CSS-Reference-Properties-contain--d523e131ee.md) and [inline-size](Web-CSS-Reference-Properties-contain--d523e131ee.md) containment to the element. The inline size of the element can be [computed in isolation](Web-CSS-Guides-Containment-Using--8bc61fe8bf.md), ignoring the child elements (see [Using CSS containment](Web-CSS-Guides-Containment-Using--8bc61fe8bf.md)).

- `normal`
  - : Default value. The element is not a query container for any container size, scroll-state, or anchored queries, but can be used as a query container for [container style queries](Web-CSS-Reference-At-rules--container--a7e66e5148.md) and [name-only container queries](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md).

- `scroll-state`
  - : Establishes a query container for scroll-state queries on the container. In this case, the size of the element is not computed in isolation; no containment is applied.

- `size`
  - : Establishes a query container for container size queries in both the [inline and block](Web-CSS-Guides-Logical_properties_and_values-Basic_concepts--64ccc6c1a0.md) dimensions.
    Applies [style](Web-CSS-Reference-Properties-contain--d523e131ee.md) and [size](Web-CSS-Reference-Properties-contain--d523e131ee.md) containment to the element. Size containment is applied to the element in both the inline and block directions. The size of the element can be computed in isolation, ignoring the child elements.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/container-type)

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/container-type)

## Description

Container queries allow you to selectively apply styles inside a container based on conditional queries performed on the container. The [@container](Web-CSS-Reference-At-rules--container--a7e66e5148.md) at-rule is used to specify the tests performed on a container, and the rules that will apply to the container's contents if the query returns `true`.

Certain types of container query can only be performed on elements with specific `container-type` property values set, which establish specific container contexts on those containers:

- [Size](#container_size_queries): Enable selectively applying CSS rules to a container's children based on a general size or inline size condition such as a maximum or minimum dimension, aspect ratio, or orientation.
- [Scroll-state](#container_scroll-state_queries): Enable selectively applying CSS rules to a container's children based on a scroll-state condition such as whether the container is a scroll container that is partially scrolled or whether the container is a [snap target](https://developer.mozilla.org/en-US/docs/Glossary/Scroll_snap#snap_target) that is going to be snapped to its scroll snap container.
- [Anchored](#anchored_container_queries): Enable selectively applying CSS rules to a container's children based on whether the container is [anchor-positioned](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) and has a [position-try fallback option](Web-CSS-Guides-Anchor_positioning-Try_options_hiding--b1c1b27caa.md) applied to it.

If a `container-type` is not set on a container, the element is not a query container for container size, scroll-state, or anchored queries, but can still be used as a query container for [container style queries](Web-CSS-Reference-At-rules--container--a7e66e5148.md) and [name-only container queries](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md).

### Container size queries

[Container size queries](Web-CSS-Guides-Containment-Container_size_and_style_queries--6c0ebf8f25.md) allow you to selectively apply CSS rules to a container's descendants based on a size condition such as a maximum or minimum dimension, aspect ratio, or orientation.

Size containers additionally have size containment applied to them — this turns off the ability of an element to get size information from its contents, which is important for container queries to avoid infinite loops. If this were not the case, a CSS rule inside a container query could change the content size, which in turn could make the query evaluate to false and change the parent element's size, which in turn could change the content size and flip the query back to true, and so on. This sequence would then repeat itself in an endless loop.

The container size has to be set by context, such as block-level elements that stretch to the full width of their parent, or explicitly defined. If a contextual or explicit size is not available, elements with size containment will collapse.

> [!NOTE]
> Size containers' descendants can be sized using [container query length units](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md).

### Container scroll-state queries

[Container scroll-state queries](Web-CSS-Guides-Conditional_rules-Container_scroll-state_queries--e7e62f5d54.md) allow you to selectively apply CSS rules to a container's children based on a scroll-state condition such as:

- Whether the container's contents are partially scrolled.
- Whether the container is a snap target that is going to be snapped to a scroll snap container.
- Whether the container is positioned via [`position: sticky`](Web-CSS-Reference-Properties-display--50b77cc262.md) and stuck to a boundary of a [scrolling container](https://developer.mozilla.org/en-US/docs/Glossary/scroll%20container).

In the first case, the queried container is the scroll container itself. In the other two cases the queried container is an element that is affected by the scroll position of an ancestor scroll container.

### Anchored container queries

[Anchored container queries](Web-CSS-Guides-Anchor_positioning-Anchored_container_queries--5b0742fa9d.md) allow you to selectively apply CSS rules to the descendants of an anchor-positioned container when it has a position-try fallback active on it, as specified via the [position-try-fallbacks](Web-CSS-Reference-Properties-position-try-fallbacks--82a7eb6445.md) property.

For example, you might have an anchor-positioned tooltip element that is positioned above its anchor by default via a [position-area](Web-CSS-Reference-Properties-position-area--7fb5a4269b.md) value of `top`, but has a `position-try-fallbacks` value of `flip-block` specified. This will cause the tooltip to flip in the block direction to the bottom of its anchor when it starts to overflow the top of the viewport. If we set `container-type: anchored` on it, we can detect when the position-try fallback is applied via a `@container` at-rule and apply CSS as a result.

```css
.tooltip {
  position: absolute;
  position-anchor: --my-anchor;
  position-area: top;
  position-try-fallbacks: flip-block;
  container-type: anchored;
}
```

## Examples

### Establishing inline size containment

Given the following HTML example which is a card component with an image, a title, and some text:

```html
<div class="container">
  <div class="card">
    <h3>Normal card</h3>
    <div class="content">
      Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod
      tempor incididunt ut labore et dolore magna aliqua.
    </div>
  </div>
</div>

<div class="container wide">
  <div class="card">
    <h3>Wider card</h3>
    <div class="content">
      Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod
      tempor incididunt ut labore et dolore magna aliqua.
    </div>
  </div>
</div>
```

To create an inline size container context, add the `container-type` property to an element with a value of `inline-size`:

```css
.container {
  container-type: inline-size;
  width: 300px;
  height: 120px;
}

.wide {
  width: 500px;
}
```

```css hidden
h3 {
  height: 2rem;
  margin: 0.5rem;
}

.card {
  height: 100%;
}

.content {
  background-color: wheat;
  height: 100%;
}

.container {
  margin: 1rem;
  border: 2px dashed red;
  overflow: hidden;
}
```

Writing a container query via the [@container](Web-CSS-Reference-At-rules--container--a7e66e5148.md) at-rule will apply styles to the elements of the container when it is wider than `400px`:

```css
@container (width > 400px) {
  .card {
    display: grid;
    grid-template-columns: 1fr 2fr;
  }
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/container-type)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/container-type)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/container-type)

## See also

- [CSS container queries](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md)
- [Using container size and style queries](Web-CSS-Guides-Containment-Container_size_and_style_queries--6c0ebf8f25.md)
- [Using container scroll-state queries](Web-CSS-Guides-Conditional_rules-Container_scroll-state_queries--e7e62f5d54.md)
- [Using anchored container queries](Web-CSS-Guides-Anchor_positioning-Anchored_container_queries--5b0742fa9d.md)
- [@container](Web-CSS-Reference-At-rules--container--a7e66e5148.md) at-rule
- CSS [container](Web-CSS-Reference-Properties-container--bc8d4ea37b.md) shorthand property
- CSS [container-name](Web-CSS-Reference-Properties-container-name--54c0932826.md) property
- CSS [content-visibility](Web-CSS-Reference-Properties-content-visibility--14e369d9af.md) property
