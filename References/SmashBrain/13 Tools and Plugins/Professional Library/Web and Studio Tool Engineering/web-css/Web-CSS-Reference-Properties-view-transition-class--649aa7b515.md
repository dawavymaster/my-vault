---
title: MDN — `view-transition-class` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/view-transition-class
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 29a306fc32bbb31871b934524b616de981caabe6dabd32959487e778f5f77825
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 419
---

# MDN — `view-transition-class` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [View Transition API](../web-api/Web-API-View_Transition_API--5fc7f2d06c.md) · [Using the View Transition API](../web-api/Web-API-View_Transition_API-Using--c38cdedf20.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`view-transition-name` CSS property](Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md) · [`::view-transition-group()` CSS pseudo-element](Web-CSS-Reference-Selectors--view-transition-group--da8ca977f0.md) · [`::view-transition-image-pair()` CSS pseudo-element](Web-CSS-Reference-Selectors--view-transition-image-pair--103fa4689a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/view-transition-class) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/view-transition-class/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/view-transition-class/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.view-transition-class`

## Reference text

The **`view-transition-class`** [CSS](Web-CSS--2f6ea8623d.md) property provides the selected elements with one or more identifying classes ([custom-ident](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md)s), providing an additional method of styling the view transitions for those elements.

## Syntax

```css
/* <custom-ident> value examples */
view-transition-class: card;
view-transition-class: card fast-slide;

/* Keyword value */
view-transition-class: none;

/* Global values */
view-transition-class: inherit;
view-transition-class: initial;
view-transition-class: revert;
view-transition-class: revert-layer;
view-transition-class: unset;
```

### Values

- [custom-ident](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md)
  - : An identifying name used to select view transition pseudo-elements for styling. Unlike `view-transition-name`, a class does not need to be unique and does not cause the element to participate in a separate view transition group.
- `none`
  - : No class would apply to the named view transition pseudo-elements generated for this element.

## Description

The `view-transition-class` value provides a styling hook, similar to a CSS class name, which can be used to apply the same styles to multiple view transition pseudo-elements. It does not mark an element for capturing. Each individual element still needs its own unique [view-transition-name](Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md); the `view-transition-class` is only used as an additional way to style elements that already have a `view-transition-name`.
Support for determining the `view-transition-name` automatically is being discussed in the [CSS View Transitions Module Level 2](https://drafts.csswg.org/css-view-transitions-2/#auto-vt-name) spec.

The `view-transition-class` applies styles using the view transition pseudo-elements, including [::view-transition-group()](Web-CSS-Reference-Selectors--view-transition-group--da8ca977f0.md), [::view-transition-image-pair()](Web-CSS-Reference-Selectors--view-transition-image-pair--103fa4689a.md), [::view-transition-old()](Web-CSS-Reference-Selectors--view-transition-old--f10fe7007a.md), and [::view-transition-new()](Web-CSS-Reference-Selectors--view-transition-new--86fa2308a8.md). This is different from the `view-transition-name`, which matches view transitions between the element in the old state with its corresponding element in the new state.

Until the `view-transition-class` property is fully supported in all browsers supporting view transitions, include a custom `::view-transition-group()` for each element.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/view-transition-class)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/view-transition-class)

## Examples

### Styling a shared class across multiple elements

In this example, three cards each have a unique [view-transition-name](Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md) (required for pairing old and new states), but they all share the same `view-transition-class`. This lets you write a single rule that styles all their transitions at once, rather than repeating styles for each name individually. Unlike `view-transition-name`, a `view-transition-class` does not need to be unique.

```html
<div class="card" id="card1">Card 1</div>
<div class="card" id="card2">Card 2</div>
<div class="card" id="card3">Card 3</div>
```

```css
/* Each element must have a unique view-transition-name */
#card1 {
  view-transition-name: card-1;
}

#card2 {
  view-transition-name: card-2;
}

#card3 {
  view-transition-name: card-3;
}

/* But they can all share the same view-transition-class */
.card {
  view-transition-class: card;
}

/* This single rule applies to all three cards' transitions */
::view-transition-group(.card) {
  animation-duration: 0.5s;
  animation-timing-function: ease-in-out;
}
```

### Using multiple classes on a single element

A `view-transition-class` value can be a space-separated list of identifiers, letting you compose several "atomic" styles on the same element and target each one independently of your view transition pseudo-elements. In this example, both cards share the same two classes — `slide` controls the animation, and `fast-transition` controls its duration — while each card still has its own unique [view-transition-name](Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md).

```html
<div class="card" id="card1">Card 1</div>
<div class="card" id="card2">Card 2</div>
```

```css
.card {
  view-transition-class: slide fast-transition;
}

#card1 {
  view-transition-name: card-1;
}

#card2 {
  view-transition-name: card-2;
}

/* The `slide` class drives which animation runs... */
::view-transition-new(.slide) {
  animation-name: slide-in;
}

::view-transition-old(.slide) {
  animation-name: slide-out;
}

/* ...while the `fast-transition` class drives how long it runs. */
::view-transition-group(.fast-transition) {
  animation-duration: 0.5s;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/view-transition-class)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/view-transition-class)

## See also

- [view-transition-name](Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md)
- [Using the View Transition API](../web-api/Web-API-View_Transition_API-Using--c38cdedf20.md) guide
- [View Transition API](../web-api/Web-API-View_Transition_API--5fc7f2d06c.md)
- [Smooth transitions with the View Transition API](https://developer.chrome.com/docs/web-platform/view-transitions/)
