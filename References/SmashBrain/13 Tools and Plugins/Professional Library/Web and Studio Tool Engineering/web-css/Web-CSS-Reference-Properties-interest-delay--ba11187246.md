---
title: MDN — `interest-delay` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interest-delay
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0771f0a8edec24ad4394df100963258b2f8113197c20fa4af2a8089b8788e2a6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 674
upstream_status:
- experimental
---

# MDN — `interest-delay` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Popover API](../web-api/Web-API-Popover_API--416c138a35.md) · [Using interest invokers](../web-api/Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS basic user interface](Web-CSS-Guides-Basic_user_interface--039476bb61.md) · [`interest-delay-end` CSS property](Web-CSS-Reference-Properties-interest-delay-end--93a4e7e992.md) · [`interest-delay-start` CSS property](Web-CSS-Reference-Properties-interest-delay-start--d0555177ac.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interest-delay) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/interest-delay/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/interest-delay/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-shorthand-property`
- browser-compat: `css.properties.interest-delay`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interest-delay)

The **`interest-delay`** [CSS](Web-CSS--2f6ea8623d.md) property specifies the delay between the user showing interest in an [interest invoker](../web-api/Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md) element and the [interest](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/interest_event) event firing, and the delay between the user losing interest and the [loseinterest](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/loseinterest_event) event firing.

## Constituent properties

This property is a shorthand for the following properties:

- [interest-delay-start](Web-CSS-Reference-Properties-interest-delay-start--d0555177ac.md)
- [interest-delay-end](Web-CSS-Reference-Properties-interest-delay-end--93a4e7e992.md)

## Syntax

```css
/* Single value */
interest-delay: normal;
interest-delay: 2s;
interest-delay: 250ms;

/* Two values */
interest-delay: 1s normal;
interest-delay: 0s 500ms;

/* Global values */
interest-delay: inherit;
interest-delay: initial;
interest-delay: revert;
interest-delay: revert-layer;
interest-delay: unset;
```

### Values

The `interest-delay` property accepts one or two values. The first value sets the delay before interest is shown (`interest-delay-start`); the second value, if provided, sets the delay before interest is lost (`interest-delay-end`). Each value can be either the keyword `normal` or a [&lt;time&gt;](Web-CSS-Reference-Values-time--1949f1bf15.md) value:

- `normal`
  - : Sets the delay to the browser's default delay. This is the initial value.
- [&lt;time&gt;](Web-CSS-Reference-Values-time--1949f1bf15.md)
  - : Sets the delay to a specific duration. The value must be positive, otherwise the property becomes invalid.

## Description

A control element such as an [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) or [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) can be set as an [interest invoker](../web-api/Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md) by giving it the [`interestfor`](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) attribute. Its value should be the `id` of a target element. When this relationship is established, the target element is affected when the user "shows interest" in the invoker (for example, by hovering or focusing it). A common use case is to display a popover on hover or focus. When the user "loses interest", the effect stops.

When the user shows or loses interest, the associated effect doesn't start or stop immediately — the browser adds a short delay (which may vary by browser). This prevents [preview popovers](../web-api/Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md), for example, from appearing immediately when the user hovers a link, which could be annoying and distracting on a link-heavy page.

The `interest-delay` property allows you to customize these delays. You can use `interest-delay` to specify the delay before the interest effect starts (specified by the [interest-delay-start](Web-CSS-Reference-Properties-interest-delay-start--d0555177ac.md) property) and the delay before the interest effect ends (specified by the [interest-delay-end](Web-CSS-Reference-Properties-interest-delay-end--93a4e7e992.md) property) in a single declaration.

The `interest-delay` property can take one or two values. These values can be the keyword `normal`, which sets the default browser delay, or a [&lt;time&gt;](Web-CSS-Reference-Values-time--1949f1bf15.md) value, which sets a custom delay.
If a single value is specified, it applies to both [interest-delay-start](Web-CSS-Reference-Properties-interest-delay-start--d0555177ac.md) and [interest-delay-end](Web-CSS-Reference-Properties-interest-delay-end--93a4e7e992.md). If two values are specified, the first value sets [interest-delay-start](Web-CSS-Reference-Properties-interest-delay-start--d0555177ac.md), and the second value sets [interest-delay-end](Web-CSS-Reference-Properties-interest-delay-end--93a4e7e992.md).

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interest-delay)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interest-delay)

## Examples

### Creating a basic `interest-delay` effect

In this example, we demonstrate how `interest-delay` affects interest invoker behavior.

#### HTML

The markup includes a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md), a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md), and an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) of type `checkbox`. We specify the `<button>` as an interest invoker by giving it the `interestfor` attribute whose value matches the `id` of the `<p>` element. This makes the paragraph the target element. The paragraph is turned into a popover by giving it the [`popover`](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) attribute, which hides it initially.

```html live-sample___interest-invoker-delay
<button interestfor="mypopover">Button</button>
<p id="mypopover" popover>Hover tooltip</p>
<form>
  <input type="checkbox" id="apply-delay" />
  <label for="apply-delay">
    Apply an <code>interest-delay</code> of <code>1s 2s</code>
  </label>
</form>
```

#### CSS

In the CSS, we define a `.delay` rule that applies an `interest-delay` value of `1s 2s` to any interest invoker the `delay` class is set on. We will set this class on the `<button>` when the checkbox is checked using JavaScript.

```css live-sample___interest-invoker-delay
.delay {
  interest-delay: 1s 2s;
}
```

#### JavaScript

In our script, we get references to the `<button>` and the checkbox, then create an event listener that toggles the `delay` class on the `<button>` whenever the checkbox value changes (when it is checked or unchecked).

```js live-sample___interest-invoker-delay
const btn = document.querySelector("button");
const checkbox = document.querySelector("input");
checkbox.addEventListener("change", () => {
  btn.classList.toggle("delay");
});
```

#### Result

This renders as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interest-delay)

Try showing interest in the button (for example, by hovering or focusing it) and then losing interest to observe the popover showing and hiding. By default, the popover shows and hides after a very short delay.

Now check the checkbox and try the same actions again. This time, the popover should appear after a delay of `1s` when interest is shown, and hide after a delay of `2s` when interest is lost.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interest-delay)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interest-delay)

## See also

- [interest-delay-start](Web-CSS-Reference-Properties-interest-delay-start--d0555177ac.md), [interest-delay-end](Web-CSS-Reference-Properties-interest-delay-end--93a4e7e992.md)
- [Popover API](../web-api/Web-API-Popover_API--416c138a35.md)
- [Using interest invokers](../web-api/Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md)
- [CSS basic user interface](Web-CSS-Guides-Basic_user_interface--039476bb61.md) module
