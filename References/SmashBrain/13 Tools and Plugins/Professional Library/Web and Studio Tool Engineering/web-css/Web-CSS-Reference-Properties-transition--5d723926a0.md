---
title: MDN — `transition` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transition
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d74f1c41e632b9e999030aac4b4ca2ce173e054487799ce81d387bb653f5beea
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 470
---

# MDN — `transition` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [TransitionEvent](../web-api/Web-API-TransitionEvent--df0923b7a8.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Animatable CSS properties](Web-CSS-Guides-Animations-Animatable_properties--f5d2a1b98f.md) · [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) · [CSS transitions](Web-CSS-Guides-Transitions--20447be368.md) · [Using CSS transitions](Web-CSS-Guides-Transitions-Using--eab0150103.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transition) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/transition/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/transition/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-shorthand-property`
- browser-compat: `css.properties.transition`

## Reference text

The **`transition`** [CSS](Web-CSS--2f6ea8623d.md) [shorthand](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) property for [transition-property](https://developer.mozilla.org/en-US/docs/Web/CSS/transition-property), [transition-duration](Web-CSS-Reference-Properties-transition-duration--b84ad2dc91.md), [transition-timing-function](Web-CSS-Reference-Properties-transition-timing-function--6440f927ab.md), [transition-delay](Web-CSS-Reference-Properties-transition-delay--d828bb0437.md), and [transition-behavior](Web-CSS-Reference-Properties-transition-behavior--9d63e930b9.md).

Transitions enable you to define the transition between two states of an element. Different states may be defined using [pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) like [:hover](Web-CSS-Reference-Selectors--hover--6ff31c8f66.md) or [:active](Web-CSS-Reference-Selectors--active--c517ff6cc6.md) or dynamically set using JavaScript.

[MDN InteractiveExample — CSS Demo: transition](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transition)

```css interactive-example-choice
transition: margin-right 2s;
```

```css interactive-example-choice
transition: margin-right 2s 0.5s;
```

```css interactive-example-choice
transition: margin-right 2s ease-in-out;
```

```css interactive-example-choice
transition: margin-right 2s ease-in-out 0.5s;
```

```css interactive-example-choice
transition:
  margin-right 2s,
  color 1s;
```

```css interactive-example-choice
transition: all 1s ease-out;
```

```html interactive-example
<section id="default-example">
  <div id="example-element">Hover to see<br />the transition.</div>
</section>
```

```css interactive-example
#example-element {
  background-color: #e4f0f5;
  color: black;
  padding: 1rem;
  border-radius: 0.5rem;
  font: 1em monospace;
  width: 100%;
  transition: margin-right 2s;
}

#default-example:hover > #example-element {
  background-color: #990099;
  color: white;
  margin-right: 40%;
}
```

## Constituent properties

This property is a shorthand for the following CSS properties:

- [transition-behavior](Web-CSS-Reference-Properties-transition-behavior--9d63e930b9.md)
- [transition-delay](Web-CSS-Reference-Properties-transition-delay--d828bb0437.md)
- [transition-duration](Web-CSS-Reference-Properties-transition-duration--b84ad2dc91.md)
- [transition-property](https://developer.mozilla.org/en-US/docs/Web/CSS/transition-property)
- [transition-timing-function](Web-CSS-Reference-Properties-transition-timing-function--6440f927ab.md)

## Syntax

```css
/* Apply to 1 property */
/* property name | duration */
transition: margin-right 4s;

/* property name | duration | delay */
transition: margin-right 4s 1s;

/* property name | duration | easing function */
transition: margin-right 4s ease-in-out;

/* property name | duration | easing function | delay */
transition: margin-right 4s ease-in-out 1s;

/* property name | duration | behavior */
transition: display 4s allow-discrete;

/* Apply to 2 properties */
transition:
  margin-right 4s,
  color 1s;

/* Apply to all changed properties */
transition: all 0.5s ease-out allow-discrete;
transition: 200ms linear 50ms;

/* Global values */
transition: inherit;
transition: initial;
transition: revert;
transition: revert-layer;
transition: unset;
```

The `transition` property value is specified as one of the following:

- The special value `none`, which specifies that no transitions will occur on this element. This is the default value.
- One or more single-property transitions, separated by commas.

Each single-property transition describes the transition that should be applied to a single property or all properties. It includes:

- zero or one value representing the property or properties to which the transition should apply. This can be set as:
  - A [&lt;custom-ident&gt;](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md) representing a single property.
  - The special value `all`, which specifies that the transition will be applied to all properties that change as the element changes state.
  - No value, in which case a value of `all` will be inferred and the specified transition will still apply to all changing properties.
- zero or one [easing-function](Web-CSS-Reference-Values-easing-function--5be8c3d93f.md) value representing the easing function to use
- zero, one, or two [&lt;time&gt;](Web-CSS-Reference-Values-time--1949f1bf15.md) values. The first value that can be parsed as a time is assigned to the [transition-duration](Web-CSS-Reference-Properties-transition-duration--b84ad2dc91.md), and the second value that can be parsed as a time is assigned to [transition-delay](Web-CSS-Reference-Properties-transition-delay--d828bb0437.md).
- zero or one value declaring whether to start transitions for properties whose animation behavior is [discrete](Web-CSS-Guides-Animations-Animatable_properties--f5d2a1b98f.md). The value, if present, is either the keyword `allow-discrete` or the keyword `normal`.

If you specify `all` as the transition property for one single-property transition, but then specify subsequent single-property transitions with [&lt;custom-ident&gt;](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md) values, those subsequent transitions will override the first one. For example:

```css
transition:
  all 200ms,
  opacity 400ms;
```

In this case, all the properties that change as the element changes state will transition with a duration of 200ms except for [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity), which will take 400ms to transition.

See [how things are handled](Web-CSS-Guides-Transitions-Using--eab0150103.md) when lists of property values aren't the same length. In short, extra transition descriptions beyond the number of properties actually being animated are ignored.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transition)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transition)

## Examples

### Basic example

In this example, when the user hovers over the element, there is a half-second (`500ms`) delay before a two-second `background-color` transition occurs.

#### HTML

```html
<a class="target">Hover over me</a>
```

#### CSS

We include two [time](Web-CSS-Reference-Values-time--1949f1bf15.md) values. In the `transition` shorthand, the first `<time>` value is the `transition-duration`. The second time value is the `transition-delay`. Both default to `0s` if omitted.

```css
.target {
  font-size: 2rem;
  background-color: palegoldenrod;
  transition: background-color 2s 500ms;
}

.target:hover {
  background-color: darkorange;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transition)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transition)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transition)

## See also

- [CSS transitions](Web-CSS-Guides-Transitions--20447be368.md) module
- [Using CSS transitions](Web-CSS-Guides-Transitions-Using--eab0150103.md)
- [TransitionEvent](../web-api/Web-API-TransitionEvent--df0923b7a8.md)
