---
title: MDN — `interest-delay-end` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interest-delay-end
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4d3fe8d2162f8c6f2453aa7814322dee1d253798f76a98006578578742589f58
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 381
upstream_status:
- experimental
---

# MDN — `interest-delay-end` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Popover API](../web-api/Web-API-Popover_API--416c138a35.md) · [Using interest invokers](../web-api/Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS basic user interface](Web-CSS-Guides-Basic_user_interface--039476bb61.md) · [`interest-delay` CSS property](Web-CSS-Reference-Properties-interest-delay--ba11187246.md) · [`interest-delay-start` CSS property](Web-CSS-Reference-Properties-interest-delay-start--d0555177ac.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interest-delay-end) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/interest-delay-end/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/interest-delay-end/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-shorthand-property`
- browser-compat: `css.properties.interest-delay-end`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interest-delay-end)

The **`interest-delay-end`** [CSS](Web-CSS--2f6ea8623d.md) property specifies the delay between the user losing interest in an [interest invoker](../web-api/Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md) element and the [loseinterest](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/loseinterest_event) event firing.

The `interest-delay-end` and [interest-delay-start](Web-CSS-Reference-Properties-interest-delay-start--d0555177ac.md) properties can both be set using the [interest-delay](Web-CSS-Reference-Properties-interest-delay--ba11187246.md) shorthand.

## Syntax

```css
/* Keyword or custom delay */
interest-delay-end: normal;
interest-delay-end: 2s;
interest-delay-end: 250ms;

/* Global values */
interest-delay-end: inherit;
interest-delay-end: initial;
interest-delay-end: revert;
interest-delay-end: revert-layer;
interest-delay-end: unset;
```

### Values

This property is specified as one `<time>` value or the keyword `normal`:

- `normal`
  - : Sets the delay to the browser's default delay. This is the initial value.
- [&lt;time&gt;](Web-CSS-Reference-Values-time--1949f1bf15.md)
  - : Sets the delay to a specific duration. The value must be positive, otherwise the property becomes invalid.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interest-delay-end)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interest-delay-end)

## Examples

### Creating a basic `interest-delay-end` effect

In this example, we demonstrate how `interest-delay-end` affects interest invoker behavior.

#### HTML

The markup includes a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md), a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md), and an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) of type `checkbox`. We specify the `<button>` as an interest invoker by giving it the `interestfor` attribute, whose value matches the `id` of the `<p>` element. This makes the paragraph the target element. The paragraph is turned into a popover by giving it the [`popover`](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) attribute, which hides it initially.

```html live-sample___interest-invoker-delay
<button interestfor="mypopover">Button</button>
<p id="mypopover" popover>Hover tooltip</p>
<form>
  <input type="checkbox" id="apply-delay" />
  <label for="apply-delay">
    Apply an <code>interest-delay-end</code> of <code>2s</code>
  </label>
</form>
```

#### CSS

In the CSS, we specify a rule with a `.delay` selector that applies an `interest-delay-end` value of `2s` to any interest invoker the `delay` class is set on. We will set this on the `<button>` when the checkbox is checked using JavaScript.

```css live-sample___interest-invoker-delay
.delay {
  interest-delay-end: 2s;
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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interest-delay-end)

Try showing interest in the button (for example, by hovering or focusing it) and then losing interest to observe the popover showing and hiding. By default, the popover shows and hides after a very short delay.

Now check the checkbox and try the same actions again. This time, the delay between showing interest and the popover appearing is unaffected, but the delay between losing interest and the popover disappearing should be increased to `2s`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interest-delay-end)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interest-delay-end)

## See also

- [interest-delay-start](Web-CSS-Reference-Properties-interest-delay-start--d0555177ac.md), [interest-delay](Web-CSS-Reference-Properties-interest-delay--ba11187246.md)
- [Popover API](../web-api/Web-API-Popover_API--416c138a35.md)
- [Using interest invokers](../web-api/Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md)
- [CSS basic user interface](Web-CSS-Guides-Basic_user_interface--039476bb61.md) module
