---
title: MDN — How to fade a button on hover
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Transition_button
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b3d5e18fbaaefae0ae3296eb2c1bee7dd13894ee6896c143e2f6b2e163ce5859
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 208
---

# MDN — How to fade a button on hover

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Using CSS transitions](../web-css/Web-CSS-Guides-Transitions-Using--eab0150103.md) · [`transition` CSS property](../web-css/Web-CSS-Reference-Properties-transition--5d723926a0.md) · [`transition-delay` CSS property](../web-css/Web-CSS-Reference-Properties-transition-delay--d828bb0437.md) · [`transition-duration` CSS property](../web-css/Web-CSS-Reference-Properties-transition-duration--b84ad2dc91.md) · [`transition-timing-function` CSS property](../web-css/Web-CSS-Reference-Properties-transition-timing-function--6440f927ab.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Transition_button) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/howto/solve_css_problems/transition_button/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/howto/solve_css_problems/transition_button/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-faq`

## Reference text

In this guide you can find out how to do a gentle fade between two colors when hovering over a button.

In our button example, we can change the background of our button by defining a different background color for the `:hover` dynamic pseudo-class. However, hovering over the button will cause the background-color to snap to the new color. To create a more gentle change between the two, we can use CSS Transitions.

## Using transitions

After adding the desired color for the hover state, add the [transition](../web-css/Web-CSS-Reference-Properties-transition--5d723926a0.md) property to the rules for the button. For a simple transition, the value of `transition` is the name of the property or properties you wish this transition to apply to, and the time that the transition should take.

For the `:active` and `:focus` pseudo-classes the [transition](../web-css/Web-CSS-Reference-Properties-transition--5d723926a0.md) property is set to none, so that the button snaps to the active state when clicked.

In the example the transition takes 1 second, you can try changing this to see the difference a change in speed makes.

```html live-sample___transition-button
<div class="wrapper">
  <button class="fade">Hover over me</button>
</div>
```

```css hidden live-sample___transition-button
.wrapper {
  height: 150px;
  display: flex;
  align-items: center;
  justify-content: center;
}

button {
  padding: 5px 10px;
  border: 0;
  border-radius: 5px;
  font-weight: bold;
  font-size: 140%;
  cursor: pointer;
}

.fade:focus,
.fade:active {
  background-color: black;
}
```

```css live-sample___transition-button
.fade {
  background-color: #db1f48;
  color: white;
  transition: background-color 1s;
}

.fade:hover {
  background-color: #004369;
}

.fade:focus,
.fade:active {
  background-color: black;
  transition: none;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Transition_button)

> [!NOTE]
> The [transition](../web-css/Web-CSS-Reference-Properties-transition--5d723926a0.md) property is a shorthand for [transition-delay](../web-css/Web-CSS-Reference-Properties-transition-delay--d828bb0437.md), [transition-duration](../web-css/Web-CSS-Reference-Properties-transition-duration--b84ad2dc91.md), [transition-property](https://developer.mozilla.org/en-US/docs/Web/CSS/transition-property), and [transition-timing-function](../web-css/Web-CSS-Reference-Properties-transition-timing-function--6440f927ab.md). See the pages for these properties on MDN to find ways to tweak your transitions.

## See also

- [Using CSS transitions](../web-css/Web-CSS-Guides-Transitions-Using--eab0150103.md)
