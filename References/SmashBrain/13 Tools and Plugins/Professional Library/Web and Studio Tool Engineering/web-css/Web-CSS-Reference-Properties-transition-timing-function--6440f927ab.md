---
title: MDN — `transition-timing-function` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transition-timing-function
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3bdacfb04b53e711ad637a20e7819959b3ecdccf5ca9ea5a04f10375e341af2f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 760
---

# MDN — `transition-timing-function` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [TransitionEvent](../web-api/Web-API-TransitionEvent--df0923b7a8.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS easing functions](Web-CSS-Guides-Easing_functions--18989f339d.md) · [Using CSS transitions](Web-CSS-Guides-Transitions-Using--eab0150103.md) · [`prefers-reduced-motion` CSS media feature](Web-CSS-Reference-At-rules--media-prefers-reduced-motion--ced208205c.md) · [`transition` CSS property](Web-CSS-Reference-Properties-transition--5d723926a0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transition-timing-function) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/transition-timing-function/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/transition-timing-function/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.transition-timing-function`

## Reference text

The **`transition-timing-function`** [CSS](Web-CSS--2f6ea8623d.md) property sets how intermediate values are calculated for CSS properties being affected by a [transition effect](Web-CSS-Guides-Transitions-Using--eab0150103.md).

[MDN InteractiveExample — CSS Demo: transition-timing-function](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transition-timing-function)

```css interactive-example-choice
transition-timing-function: linear;
```

```css interactive-example-choice
transition-timing-function: ease-in;
```

```css interactive-example-choice
transition-timing-function: steps(6, end);
```

```css interactive-example-choice
transition-timing-function: cubic-bezier(0.29, 1.01, 1, -0.68);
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

This, in essence, lets you establish an acceleration curve so that the speed of the transition can vary over its duration.

This acceleration curve is defined using one [easing-function](Web-CSS-Reference-Values-easing-function--5be8c3d93f.md) for each property to be transitioned.

You may specify multiple easing functions; each one will be applied to the corresponding property as specified by the [transition-property](https://developer.mozilla.org/en-US/docs/Web/CSS/transition-property) property, which acts as a `transition-property` list. If there are fewer easing functions specified than in the `transition-property` list, the user agent must calculate which value is used by repeating the list of values until there is one for each transition property. If there are more easing functions, the list is truncated to the right size. In both cases, the CSS declaration stays valid.

## Syntax

```css
/* Keyword values */
transition-timing-function: ease;
transition-timing-function: ease-in;
transition-timing-function: ease-out;
transition-timing-function: ease-in-out;
transition-timing-function: linear;
transition-timing-function: step-start;
transition-timing-function: step-end;

/* Function values */
transition-timing-function: steps(4, jump-end);
transition-timing-function: cubic-bezier(0.1, 0.7, 1, 0.1);

/* Steps Function keywords */
transition-timing-function: steps(4, jump-start);
transition-timing-function: steps(10, jump-end);
transition-timing-function: steps(20, jump-none);
transition-timing-function: steps(5, jump-both);
transition-timing-function: steps(6, start);
transition-timing-function: steps(8, end);

/* Multiple easing functions */
transition-timing-function: ease, step-start, cubic-bezier(0.1, 0.7, 1, 0.1);

/* Global values */
transition-timing-function: inherit;
transition-timing-function: initial;
transition-timing-function: revert;
transition-timing-function: revert-layer;
transition-timing-function: unset;
```

### Values

- `<easing-function>`
  - : Each [easing-function](Web-CSS-Reference-Values-easing-function--5be8c3d93f.md) represents the easing function to link to the corresponding property to transition, as defined in [transition-property](https://developer.mozilla.org/en-US/docs/Web/CSS/transition-property).

    The non-step keyword values (ease, linear, ease-in-out, etc.) each represent cubic Bézier curve with fixed four point values, with the cubic-bezier() function value allowing for a non-predefined value. The step easing functions divide the input time into a specified number of intervals that are equal in length. It is defined by a number of steps and a step position.
    - `ease`
      - : Equal to `cubic-bezier(0.25, 0.1, 0.25, 1.0)`, the default value, increases in velocity towards the middle of the transition, slowing back down at the end.
    - `linear`
      - : Equal to `cubic-bezier(0.0, 0.0, 1.0, 1.0)`, transitions at an even speed.
    - `ease-in`
      - : Equal to `cubic-bezier(0.42, 0, 1.0, 1.0)`, starts off slowly, with the transition speed increasing until complete.
    - `ease-out`
      - : Equal to `cubic-bezier(0, 0, 0.58, 1.0)`, starts transitioning quickly, slowing down as the transition continues.
    - `ease-in-out`
      - : Equal to `cubic-bezier(0.42, 0, 0.58, 1.0)`, starts transitioning slowly, speeds up, and then slows down again.
    - `cubic-bezier(p1, p2, p3, p4)`
      - : An author-defined cubic-Bezier curve, where the p1 and p3 values must be in the range of 0 to 1.
    - `steps(n, <jump-term>)`
      - : Displays the transition along _n stops along the transition, displaying each stop for_ equal lengths of time. For example, if _n_ is 5, there are 5 steps. Whether the transition holds temporarily at 0%, 20%, 40%, 60% and 80%, on the 20%, 40%, 60%, 80% and 100%, or makes 5 stops between the 0% and 100% along the transition, or makes 5 stops including the 0% and 100% marks (on the 0%, 25%, 50%, 75%, and 100%) depends on which of the following jump terms is used:
        - `jump-start`
          - : Denotes a left-continuous function, so that the first jump happens when the transition begins;
        - `jump-end`
          - : Denotes a right-continuous function, so that the last jump happens when the animation ends;
        - `jump-none`
          - : There is no jump on either end. Instead, holding at both the 0% mark and the 100% mark, each for 1/n of the duration
        - `jump-both`
          - : Includes pauses at both the 0% and 100% marks, effectively adding a step during the transition time.
        - `start`
          - : Same as `jump-start`.
        - `end`
          - : Same as `jump-end`.

    - `step-start`
      - : Equal to `steps(1, jump-start)`
    - `step-end`
      - : Equal to `steps(1, jump-end)`

## Accessibility

Some animations can be helpful such as to guide users to understand what actions are expected, to show relationships within the user interface, and to inform users as to what actions have occurred. Animations can help reduce cognitive load, prevent change blindness, and establish better recall in spatial relationships. However, some animations can be problematic for people with cognitive concerns such as Attention Deficit Hyperactivity Disorder (ADHD) and certain kinds of motion can be a trigger for Vestibular disorders, epilepsy, and migraine and Scotopic sensitivity.

Consider providing a mechanism for pausing or disabling animation, as well as using the [Reduced Motion Media Query](Web-CSS-Reference-At-rules--media-prefers-reduced-motion--ced208205c.md) (or equivalent [User Agent client hint](../web-http/Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) [Sec-CH-Prefers-Reduced-Motion](../web-http/Web-HTTP-Reference-Headers-Sec-CH-Prefers-Reduced-Motion--ac8960283b.md)) to create a complementary experience for users who have expressed a preference for less animation.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transition-timing-function)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transition-timing-function)

## Examples

### Cubic-Bezier examples

```html hidden
<div class="parent">
  <div class="ease">ease</div>
  <div class="ease-in">ease-in</div>
  <div class="ease-out">ease-out</div>
  <div class="ease-in-out">ease-in-out</div>
  <div class="linear">linear</div>
  <div class="cb">cubic-bezier(0.2,-2,0.8,2)</div>
</div>
```

```css hidden
.parent {
}
.parent > div[class] {
  width: 12em;
  min-width: 12em;
  margin-bottom: 4px;
  background-color: black;
  border: 1px solid red;
  color: white;
  transition-property: all;
  transition-duration: 7s;
}
.parent > div.box1 {
  width: 90vw;
  min-width: 24em;
  background-color: magenta;
  color: yellow;
  border: 1px solid orange;
  transition-property: all;
  transition-duration: 2s;
}
```

```js hidden
function updateTransition() {
  const els = document.querySelectorAll(".parent > div[class]");
  for (const el of els) {
    el.classList.toggle("box1");
  }
}

const intervalID = setInterval(updateTransition, 10000);
```

```css
.ease {
  transition-timing-function: ease;
}
.ease-in {
  transition-timing-function: ease-in;
}
.ease-out {
  transition-timing-function: ease-out;
}
.ease-in-out {
  transition-timing-function: ease-in-out;
}
.linear {
  transition-timing-function: linear;
}
.cb {
  transition-timing-function: cubic-bezier(0.2, -2, 0.8, 2);
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transition-timing-function)

### Step examples

```html hidden
<div class="parent">
  <div class="jump-start">jump-start</div>
  <div class="jump-end">jump-end</div>
  <div class="jump-both">jump-both</div>
  <div class="jump-none">jump-none</div>
  <div class="step-start">step-start</div>
  <div class="step-end">step-end</div>
</div>
```

```css hidden
.parent {
}
.parent > div[class] {
  width: 12em;
  min-width: 12em;
  margin-bottom: 4px;
  background-color: black;
  border: 1px solid red;
  color: white;
  transition-property: all;
  transition-duration: 7s;
}
.parent > div.box1 {
  width: 90vw;
  min-width: 24em;
  background-color: magenta;
  color: yellow;
  border: 1px solid orange;
  transition-property: all;
  transition-duration: 2s;
}
```

```js hidden
function updateTransition() {
  const els = document.querySelectorAll(".parent > div[class]");
  for (const el of els) {
    el.classList.toggle("box1");
  }
}

const intervalID = setInterval(updateTransition, 10000);
```

```css
.jump-start {
  transition-timing-function: steps(5, jump-start);
}
.jump-end {
  transition-timing-function: steps(5, jump-end);
}
.jump-none {
  transition-timing-function: steps(5, jump-none);
}
.jump-both {
  transition-timing-function: steps(5, jump-both);
}
.step-start {
  transition-timing-function: step-start;
}
.step-end {
  transition-timing-function: step-end;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transition-timing-function)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transition-timing-function)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transition-timing-function)

## See also

- [Using CSS transitions](Web-CSS-Guides-Transitions-Using--eab0150103.md)
- [easing-function](Web-CSS-Reference-Values-easing-function--5be8c3d93f.md)
- [CSS easing functions](Web-CSS-Guides-Easing_functions--18989f339d.md) module
- [transition](Web-CSS-Reference-Properties-transition--5d723926a0.md)
- [transition-property](https://developer.mozilla.org/en-US/docs/Web/CSS/transition-property)
- [transition-duration](Web-CSS-Reference-Properties-transition-duration--b84ad2dc91.md)
- [transition-delay](Web-CSS-Reference-Properties-transition-delay--d828bb0437.md)
- [TransitionEvent](../web-api/Web-API-TransitionEvent--df0923b7a8.md)
