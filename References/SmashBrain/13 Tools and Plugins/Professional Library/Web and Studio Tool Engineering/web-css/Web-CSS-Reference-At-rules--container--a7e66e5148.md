---
title: MDN — `@container` CSS at-rule
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@container
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bd32d84256f76f815e8ac3cb589515e7a451ef774701a30de188606628f44e96
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2799
---

# MDN — `@container` CSS at-rule

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Positioning](../learn_web_development/Learn_web_development-Core-CSS_layout-Positioning--51167f76bb.md) · [CSSContainerRule](../web-api/Web-API-CSSContainerRule--bde2b8342a.md) · [Element: scrollsnapchanging event](../web-api/Web-API-Element-scrollsnapchanging_event--817be072fd.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using anchored container queries](Web-CSS-Guides-Anchor_positioning-Anchored_container_queries--5b0742fa9d.md) · [CSS property value processing](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@container) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@container/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@container/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-at-rule`
- browser-compat: `css.at-rules.container`
- spec-urls: `['https://drafts.csswg.org/css-conditional-5/#container-type', 'https://drafts.csswg.org/css-anchor-position-2/#container-rule-anchored']`

## Reference text

The **`@container`** [CSS](Web-CSS--2f6ea8623d.md) [at-rule](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) is a conditional group rule that applies styles to a [containment context](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md).
Style declarations are filtered by a condition and applied to the elements within the container if the condition is true.
The condition is evaluated when the queried container size, [`<style-feature>`](#container_style_queries), or scroll-state changes.

The condition must specify a [container-name](Web-CSS-Reference-Properties-container-name--54c0932826.md), a `<container-query>`, or both.

The [container-name](Web-CSS-Reference-Properties-container-name--54c0932826.md) property specifies a list of query container names, which are used to filter which containers are targeted by the `@container` rules. If only a `container-name` value is included (a [name-only container query](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md)), the contained rules are applied to any containers with one or more of those `container-name` values set on them.

The container features in the `<container-query>` are evaluated against the selected containers.
If no `<container-name>` is specified, the `<container-query>` features are evaluated against the nearest ancestor query container that has the matching [`container-type`](Web-CSS-Reference-Properties-container-type--5900aa71a5.md).

## Syntax

```css
/* With a <size-query> */
@container (width > 400px) {
  h2 {
    font-size: 1.5em;
  }
}

/* With an optional <container-name> */
@container tall (height > 30rem) {
  p {
    line-height: 1.6;
  }
}

/* With a <container-name> only (query is optional) */
@container sidebar {
  h2 {
    background: blue;
  }
}

/* With a <scroll-state> */
@container scroll-state(scrollable: top) {
  .back-to-top-link {
    visibility: visible;
  }
}

/* With an anchored query */
@container anchored(fallback: bottom) {
  .infobox::before {
    content: "▲";
    bottom: 100%;
    top: auto;
  }
}

/* With a <container-name> and a <scroll-state> */
@container sticky-heading scroll-state(stuck: top) {
  h2 {
    background: purple;
    color: white;
  }
}

/* Multiple queries in a single condition */
@container (width > 400px) and style(--responsive: true) {
  h2 {
    font-size: 1.5em;
  }
}

/* Condition list */
@container card (width > 400px), style(--responsive: true), scroll-state(stuck: top) {
  h2 {
    font-size: 1.5em;
  }
}

/* Boolean style() queries */
@container style(--theme: one) or style(--theme: two) {
  /* matched container styles */
}
@container style((--theme: one) or (--theme: two)) {
  /* matched container styles */
}
@container style(--theme: one) and style(--theme: two) {
  /* matched container styles */
}
@container style((--theme: one) and (--theme: two)) {
  /* matched container styles */
}
@container not style(--theme: one) {
  /* matched container styles */
}

/* range style() queries */
@container style(--number > 4) {
  /* matched container styles */
}
```

### Parameters

- `<container-condition>`
  - : One or both of `<container-name>` and `<container-query>`.
    Styles defined in the `<stylesheet>` are applied if the condition is `true`.
    - `<container-name>` *[optional]*
      - : The name of the container to query; it is specified as an [ident](Web-CSS-Reference-Values-ident--c6a2a30b4d.md). If the query evaluates to `true`, the declared styles are applied to the container's descendant elements.
    - `<container-query>` *[optional]*
      - : A set of features that are evaluated against the query container when the size, [`<style-feature>`](#container_style_queries), scroll-state, or applied position-try fallback of the container changes.

### Logical keywords in container queries

Logical keywords can be used to define the container condition:

- `and` combines two or more conditions.
- `or` combines two or more conditions.
- `not` negates the condition. Only one `not` condition is allowed per container query and it cannot be used with the `and` or `or` keywords.

```css
@container (width > 400px) and (height > 400px) {
  /* <stylesheet> */
}

@container (width > 400px) or (height > 400px) {
  /* <stylesheet> */
}

@container not (width < 400px) {
  /* <stylesheet> */
}
```

### Named containment contexts

A containment context can be named using the [container-name](Web-CSS-Reference-Properties-container-name--54c0932826.md) property.

```css
.post {
  container-name: sidebar;
  container-type: inline-size;
}
```

The shorthand syntax for this is to use [container](Web-CSS-Reference-Properties-container--bc8d4ea37b.md) in the form `container: <name> / <type>`, for example:

```css
.post {
  container: sidebar / inline-size;
}
```

In container queries, the [container-name](Web-CSS-Reference-Properties-container-name--54c0932826.md) property is used to filter the set of containers to those with a matching query container name:

```css
@container sidebar (width > 400px) {
  /* <stylesheet> */
}
```

Details about usage and naming restrictions are described in the [container-name](Web-CSS-Reference-Properties-container-name--54c0932826.md) page.

### Descriptors

The `<container-condition>` queries include [size](#size_container_descriptors), [scroll-state](#scroll-state_container_descriptors), and [anchored](#anchored_container_descriptors) container descriptors.

#### Size container descriptors

The `<container-condition>` can include one or more boolean size queries, each within a set of parentheses. A size query includes a size descriptor, a value, and — depending on the descriptor — a comparison operator. The queries always measure the [content box](Web-CSS-Reference-Values-box-edge--682fba4562.md) as the comparison. The syntax for including multiple conditions is the same as for [@media](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) size feature queries.

```css
@container (min-width: 400px) {
  /* … */
}
@container (orientation: landscape) and (width > 400px) {
  /* … */
}
@container (15em <= block-size <= 30em) {
  /* … */
}
```

- `aspect-ratio`
  - : The [aspect-ratio](https://developer.mozilla.org/en-US/docs/Web/CSS/aspect-ratio) of the container calculated as the width to the height of the container expressed as a [ratio](Web-CSS-Reference-Values-ratio--554db1b43f.md) value.

- `block-size`
  - : The [block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/block-size) of the container expressed as a [length](Web-CSS-Reference-Values-length--3aea6e399e.md) value.

- `height`
  - : The height of the container expressed as a [length](Web-CSS-Reference-Values-length--3aea6e399e.md) value.

- `inline-size`
  - : The [inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/inline-size) of the container expressed as a [length](Web-CSS-Reference-Values-length--3aea6e399e.md) value.

- `orientation`
  - : The [orientation](Web-CSS-Reference-At-rules--media-orientation--ef8f98c5d3.md) of the container, either `landscape` or `portrait`.

- `width`
  - : The width of the container expressed as a [length](Web-CSS-Reference-Values-length--3aea6e399e.md) value.

#### Scroll-state container descriptors

Scroll-state container descriptors are specified inside the `<container-condition>` as an argument for the `scroll-state()` function, for example:

```css
@container scroll-state(scrollable: top) {
  /* … */
}
@container scroll-state(scrolled: block-end) {
  /* … */
}
@container scroll-state(stuck: inline-end) {
  /* … */
}
@container scroll-state(snapped: both) {
  /* … */
}
```

Supported keywords for scroll-state container descriptors include [physical](https://developer.mozilla.org/en-US/docs/Glossary/physical%20properties) and [flow relative](https://developer.mozilla.org/en-US/docs/Glossary/flow%20relative%20values) values.

- `scrollable`
  - : Queries whether the container can be scrolled in the given direction via user-initiated scrolling, such as by dragging the scrollbar or using a trackpad gesture. In other words, is there overflowing content in the given direction that can be scrolled to? Valid `scrollable` values include the following keywords:
    - `none`
      - : The container is not a [scroll container](https://developer.mozilla.org/en-US/docs/Glossary/scroll%20container) or otherwise cannot be scrolled in any direction.
    - `top`
      - : The container can be scrolled towards its top edge.
    - `right`
      - : The container can be scrolled towards its right-hand edge.
    - `bottom`
      - : The container can be scrolled towards its bottom edge.
    - `left`
      - : The container can be scrolled towards its left-hand edge.
    - `x`
      - : The container can be scrolled horizontally towards either or both of its left-hand or right-hand edges.
    - `y`
      - : The container can be scrolled vertically towards either or both of its top or bottom edges.
    - `block-start`
      - : The container can be scrolled towards its block-start edge.
    - `block-end`
      - : The container can be scrolled towards its block-end edge.
    - `inline-start`
      - : The container can be scrolled towards its inline-start edge.
    - `inline-end`
      - : The container can be scrolled towards its inline-end edge.
    - `block`
      - : The container can be scrolled in its block direction towards either or both of its block-start or block-end edges.
    - `inline`
      - : The container can be scrolled in its inline direction towards either or both of its inline-start and inline-end edges.

    If the test passes, the rules inside the `@container` block are applied to descendants of the scroll container.

    To evaluate whether a container is scrollable, without being concerned about the direction, use the `none` value with the `not` operator:

    ```css
    @container not scroll-state(scrollable: none) {
      /* … */
    }
    ```

- `scrolled`
  - : Queries whether the container was most recently scrolled in a specified direction. Valid `scrolled` values include the following keywords:
    - `none`
      - : The container is not a [scroll container](https://developer.mozilla.org/en-US/docs/Glossary/scroll%20container) or otherwise has not previously been scrolled in any direction.
    - `top`
      - : The container was most recently scrolled towards its top edge.
    - `right`
      - : The container was most recently scrolled towards its right-hand edge.
    - `bottom`
      - : The container was most recently scrolled towards its bottom edge.
    - `left`
      - : The container was most recently scrolled towards its left-hand edge.
    - `x`
      - : The container was most recently scrolled towards either its left-hand or right-hand edges.
    - `y`
      - : The container was most recently scrolled towards either its top or bottom edges.
    - `block-start`
      - : The container was most recently scrolled towards its block-start edge.
    - `block-end`
      - : The container was most recently scrolled towards its block-end edge.
    - `inline-start`
      - : The container was most recently scrolled towards its inline-start edge.
    - `inline-end`
      - : The container was most recently scrolled towards its inline-end edge.
    - `block`
      - : The container was most recently scrolled towards either its block-start or block-end edges.
    - `inline`
      - : The container was most recently scrolled towards either its inline-start or inline-end edges.

    If the test returns true, the rules nested in the `@container` block are applied to the descendants of the scroll container.

    To evaluate whether a container has recently been scrolled, without being concerned about the direction, use the `none` value with the `not` operator:

    ```css
    @container not scroll-state(scrolled: none) {
      /* … */
    }
    ```

- `snapped`
  - : Queries whether the container is going to be snapped to a [scroll snap](Web-CSS-Guides-Scroll_snap--4f97903a2d.md) container ancestor along the given axis. Valid `snapped` values include the following keywords:
    - `none`
      - : The container is not a scroll [snap target](https://developer.mozilla.org/en-US/docs/Glossary/Scroll_snap#snap_target) for its ancestor scroll container. When implementing a `snapped: none` query, containers that _are_ snap targets for the scroll container will _not_ have the `@container` styles applied, whereas non-snap targets _will_ have the styles applied.
    - `x`
      - : The container is a horizontal scroll snap target for its ancestor scroll container, that is, it is snapping horizontally to its ancestor.
    - `y`
      - : The container is a vertical scroll snap target for its ancestor scroll container, that is, it is snapping vertically to its ancestor.
    - `block`
      - : The container is a block-axis scroll snap target for its ancestor scroll container, that is, it is snapping to its ancestor in the block direction.
    - `inline`
      - : The container is an inline-axis scroll snap target for its ancestor scroll container, that is, it is snapping to its ancestor in the inline direction.
    - `both`
      - : The container is both a horizontal and vertical scroll snap target for its ancestor scroll container and is snapping to its ancestor in both directions. The container won't match if it is only snapping to its ancestor along the horizontal _or_ vertical axis. It needs to be both.

    To evaluate a container with a non-`none` `snapped` scroll-state query, it must be a container with a scroll container ancestor having a [scroll-snap-type](Web-CSS-Reference-Properties-scroll-snap-type--fde7266e02.md) value other than `none`. A `snapped: none` query will match even when there is no scroll container ancestor.

    Evaluations occur when [`scrollsnapchanging`](../web-api/Web-API-Element-scrollsnapchanging_event--817be072fd.md) events fire on the scroll snap container. If the test passes, the rules inside the `@container` block are applied to descendants of the container.

    To evaluate whether a container is a snap target, without being concerned about the direction, use the `none` value with the `not` operator:

    ```css
    @container not scroll-state(snapped: none) {
      /* … */
    }
    ```

- `stuck`
  - : Queries whether a container with a [position](Web-CSS-Reference-Properties-position--eb23718820.md) value of [`sticky`](../learn_web_development/Learn_web_development-Core-CSS_layout-Positioning--51167f76bb.md) is stuck to an edge of its scrolling container ancestor. Valid `stuck` values include the following keywords:
    - `none`
      - : The container is not stuck to any edges of its container. Note that `none` queries will match even if the container does not have `position: sticky` set on it.
    - `top`
      - : The container is stuck to the top edge of its container.
    - `right`
      - : The container is stuck to the right-hand edge of its container.
    - `bottom`
      - : The container is stuck to the bottom edge of its container.
    - `left`
      - : The container is stuck to the left-hand edge of its container.
    - `block-start`
      - : The container is stuck to the block-start edge of its container.
    - `block-end`
      - : The container is stuck to the block-end edge of its container.
    - `inline-start`
      - : The container is stuck to the inline-start edge of its container.
    - `inline-end`
      - : The container is stuck to the inline-end edge of its container.

    To evaluate a container with a non-`none` `stuck` scroll-state query, it must have `position: sticky` set on it, and be inside a scroll container. If the test passes, the rules inside the `@container` block are applied to descendants of the `position: sticky` container.

    It is possible for two values from adjacent axes to match at the same time:

    ```css
    @container scroll-state((stuck: top) and (stuck: left)) {
      /* … */
    }
    ```

    However, two values from opposite edges will never match at the same time:

    ```css
    @container scroll-state((stuck: left) and (stuck: right)) {
      /* … */
    }
    ```

    To evaluate whether a container is stuck, without being concerned about the direction, use the `none` value with the `not` operator:

    ```css
    @container not scroll-state(stuck: none) {
      /* … */
    }
    ```

#### Anchored container descriptors

Anchored container descriptors are specified inside the `<container-condition>` as an argument for the `anchored()` function, for example:

```css
@container anchored(fallback: top) {
  /* … */
}
@container anchored(fallback: flip-block flip-inline) {
  /* … */
}
@container anchored(fallback: --custom-fallback) {
  /* … */
}
```

- `fallback`
  - : Queries whether a specific position-try fallback is currently active on an anchor-positioned container, as specified via the [position-try-fallbacks](Web-CSS-Reference-Properties-position-try-fallbacks--82a7eb6445.md) property. Valid `fallback` values include any component value that is valid for inclusion in a `position-try-fallbacks` property value.

    If the `fallback` value named in the test is currently active on the anchor-positioned container, the test passes, and the rules inside the `@container` block are applied to descendants of the anchor-positioned container.

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@container)

## Examples

### Setting styles based on a container's size

Consider the following example of a card component with a title and some text:

```html
<div class="post">
  <div class="card">
    <h2>Card title</h2>
    <p>Card content</p>
  </div>
</div>
```

A container context can be created using the `container-type` property, in this case using the `inline-size` value on the `.post` class.
You can then use the `@container` at-rule to apply styles to the element with the `.card` class in a container that's narrower than `650px`.

```js hidden
const post = document.querySelector(".post");
const span = document.createElement("span");
span.textContent = `.post width: ${post.clientWidth}px`;
post.parentNode.insertBefore(span, post.nextSibling);
// update on resize
window.addEventListener("resize", () => {
  span.textContent = `.post width: ${post.clientWidth}px`;
});
```

```css hidden
span {
  display: block;
  text-align: center;
}
.card {
  margin: 10px;
  border: 2px dotted;
  font-size: 1.5em;
}
.post {
  border: 2px solid;
}
```

```css
/* A container context based on inline size */
.post {
  container-type: inline-size;
}

/* Apply styles if the container is narrower than 650px */
@container (width < 650px) {
  .card {
    width: 50%;
    background-color: lightgray;
    font-size: 1em;
  }
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@container)

### Creating named container contexts

Given the following HTML example which is a card component with a title and some text:

```html
<div class="post">
  <div class="card">
    <h2>Card title</h2>
    <p>Card content</p>
  </div>
</div>
```

First, create a container context using the `container-type` and `container-name` properties.
The shorthand syntax for this declaration is described in the [container](Web-CSS-Reference-Properties-container--bc8d4ea37b.md) page.

```css
.post {
  container-type: inline-size;
  container-name: summary;
}
```

Next, target that container by adding the name to the container query:

```css
@container summary (width >= 400px) {
  .card {
    font-size: 1.5em;
  }
}
```

### Nested container queries

It's not possible to target multiple containers in a single container query.
It is possible to nest container queries which has the same effect.

The following query evaluates to true and applies the declared style if the container named `summary` is wider than `400px` and has an ancestor container wider than `800px`:

```css
@container summary (width > 400px) {
  @container (width > 800px) {
    /* <stylesheet> */
  }
}
```

### Container style queries

Container queries can also evaluate the computed style of the container element. A _container style query_ is a `@container` query that uses one or more `style()` functional notations. The boolean syntax and logic combining style features into a style query is the same as for [CSS feature queries](Web-CSS-Guides-Conditional_rules-Using_feature_queries--71600474ed.md).

```css
@container style(<style-feature>),
    not style(<style-feature>),
    style(<style-feature>) and style(<style-feature>),
    style(<style-feature>) or style(<style-feature>) {
  /* <stylesheet> */
}
```

The parameter of each `style()` is a single `<style-feature>`. A **`<style-feature>`** can be a valid CSS [declaration](Web-CSS-Guides-Syntax-Introduction--bff64a3652.md) (the **plain** form), a CSS property or [`<custom-property-name>`](Web-CSS-Reference-Values-var--5d74ca948d.md) on its own (the **boolean** form), or a [range comparison](#range_syntax) (the **range** form).

```css
@container style(--themeBackground),
    not style(background-color: red),
    style(color: green) and style(background-color: transparent),
    style(--themeColor: blue) or style(--themeColor: purple) {
  /* <stylesheet> */
}
```

A style feature without a value evaluates to true if the computed value is different from the initial value for the given property.

If the `<style-feature>` passed as the `style()` function's argument is a declaration, the style query evaluates to true if the declaration's value is the same as the computed value of that property for the container being queried. Otherwise, it resolves to false.

The following container query checks if the [computed value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) of the container element's `--accent-color` is `blue`:

```css
@container style(--accent-color: blue) {
  /* <stylesheet> */
}
```

> [!NOTE]
> If a custom property has a value of `blue`, the equivalent hexadecimal code `#0000ff` will not match unless the property has been defined as a color with [@property](Web-CSS-Reference-At-rules--property--403931287f.md) so the browser can properly compare computed values.

Style features that query a shorthand property are true if the computed values match for each of its longhand properties, and false otherwise. For example, `@container style(border: 2px solid red)` will resolve to true if all 12 longhand properties (`border-bottom-style`, etc.) that make up that shorthand are true.

Note that [`!important`](Web-CSS-Reference-Values-important--6b6df3ee0b.md) is allowed in style queries but is ignored.

```css
/* !important is valid but has no effect */
@container style(--themeColor: purple !important) {
  /* <stylesheet> */
}
```

The global `revert` and `revert-layer` are invalid as values in a `<style-feature>` and cause the container style query to be false.

#### Range syntax

In addition to the plain `<style-feature-name>: <value>` form described above, a `<style-feature>` can be written as a **range** comparison using `=`, `<`, `<=`, `>`, or `>=`. Range syntax enables **numeric** comparisons that the plain form can't, such as `style(--columns >= 3)` or `style(--gap = 1rem)`. It compares the resolved values of both sides numerically.

To evaluate a range, the browser:

1. Resolves each side (custom property names are looked up as if used with [`var()`](Web-CSS-Reference-Values-var--5d74ca948d.md)).
2. Parses each side as a [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md), [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md), [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md), [&lt;angle&gt;](Web-CSS-Reference-Values-angle--351b81e429.md), [&lt;time&gt;](Web-CSS-Reference-Values-time--1949f1bf15.md), [&lt;frequency&gt;](Web-CSS-Reference-Values-frequency--5e9dc6fd4e.md), or [&lt;resolution&gt;](Web-CSS-Reference-Values-resolution--7a1bd99706.md). If either side can't be parsed as one of those types, or the two sides don't have the same type, the query is false.
3. Computes each side (evaluating any `calc()` expressions) and performs the numeric comparison.

This means range syntax can't be used to compare keyword-like values: `style(--theme = dark)` is always false because `dark` isn't a numeric type. Use the plain syntax for those, for example `style(--theme: dark)`.

Either side of a range can be a custom property name, a `var()` reference, a literal value, or a `calc()` expression, in either order:

```css
@container style(3 = --n) {
  /* … */
}
@container style(var(--n) = 3) {
  /* … */
}
@container style(calc(6/2) = var(--n)) {
  /* … */
}
```

A range can also take a three-value form, with both comparators pointing the same way, to test whether a value falls within an interval:

```css
@container style(0 < --n < 10) {
  /* true when --n is greater than 0 and less than 10 */
}
@container style(100px > --width > 50px) {
  /* true when --width is less than 100px and greater than 50px */
}
```

In other words, `style(0 < --n < 10)` is equivalent to `style(0 < --n) and style(--n < 10)`. The middle value is tested against both bounds, rather than being chained left-to-right.

> [!NOTE]
> Plain and range syntax behave differently even when they look similar. Given `--n: calc(6/2)`, the query `style(--n: 3)` is **false** because the plain form compares the property's computed value (`calc(6/2)`) directly against `3`. The equivalent range query `style(--n = 3)` is **true** because the range form computes both sides numerically before comparing. See [Plain versus range syntax in style queries](Web-CSS-Guides-Containment-Container_size_and_style_queries--6c0ebf8f25.md) in the container style queries guide for more details.

### Scroll-state queries

See [Using container scroll-state queries](Web-CSS-Guides-Conditional_rules-Container_scroll-state_queries--e7e62f5d54.md) for scroll-state query examples.

### Anchored queries

See [Using anchored container queries](Web-CSS-Guides-Anchor_positioning-Anchored_container_queries--5b0742fa9d.md) for anchored query examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@container)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@container)

## See also

- [Using container queries](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md)
- [Using container size and style queries](Web-CSS-Guides-Containment-Container_size_and_style_queries--6c0ebf8f25.md)
- [Using container scroll-state queries](Web-CSS-Guides-Conditional_rules-Container_scroll-state_queries--e7e62f5d54.md)
- [Using anchored container queries](Web-CSS-Guides-Anchor_positioning-Anchored_container_queries--5b0742fa9d.md)
- [container-name](Web-CSS-Reference-Properties-container-name--54c0932826.md)
- [container-type](Web-CSS-Reference-Properties-container-type--5900aa71a5.md)
- [contain](Web-CSS-Reference-Properties-contain--d523e131ee.md)
- [content-visibility](Web-CSS-Reference-Properties-content-visibility--14e369d9af.md)
- [`CSSContainerRule`](../web-api/Web-API-CSSContainerRule--bde2b8342a.md) API
- [CSS containment module](Web-CSS-Guides-Containment--7e7f415270.md)
- [CSS at-rule functions](Web-CSS-Reference-At-rules-At-rule_functions--d007570d32.md)
