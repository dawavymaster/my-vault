---
title: MDN — `interest-delay-start` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interest-delay-start
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5d66cc064d73a2fff548d71ca6be9378d593d3557bad56936a2c215d93a44b77
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 677
upstream_status:
- experimental
---

# MDN — `interest-delay-start` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Popover API](../web-api/Web-API-Popover_API--416c138a35.md) · [Using the Popover API](../web-api/Web-API-Popover_API-Using--289f850fee.md) · [Using interest invokers](../web-api/Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS basic user interface](Web-CSS-Guides-Basic_user_interface--039476bb61.md) · [`interest-delay` CSS property](Web-CSS-Reference-Properties-interest-delay--ba11187246.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interest-delay-start) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/interest-delay-start/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/interest-delay-start/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-shorthand-property`
- browser-compat: `css.properties.interest-delay-start`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interest-delay-start)

The **`interest-delay-start`** [CSS](Web-CSS--2f6ea8623d.md) property specifies the delay between the user showing interest in an [interest invoker](../web-api/Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md) element and the [interest](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/interest_event) event firing.

The `interest-delay-start` and [interest-delay-end](Web-CSS-Reference-Properties-interest-delay-end--93a4e7e992.md) properties can both be set using the [interest-delay](Web-CSS-Reference-Properties-interest-delay--ba11187246.md) shorthand.

## Syntax

```css
/* Keyword or custom delay */
interest-delay-start: normal;
interest-delay-start: 2s;
interest-delay-start: 250ms;

/* Global values */
interest-delay-start: inherit;
interest-delay-start: initial;
interest-delay-start: revert;
interest-delay-start: revert-layer;
interest-delay-start: unset;
```

### Values

This property is specified as one `<time>` value or the keyword `normal`:

- `normal`
  - : Sets the delay to the browser's default delay. This is the initial value.
- [&lt;time&gt;](Web-CSS-Reference-Values-time--1949f1bf15.md)
  - : Sets the delay to a specific duration. The value must be positive, otherwise the property becomes invalid.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interest-delay-start)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interest-delay-start)

## Examples

### Creating a basic `interest-delay-start` effect

In this example, we demonstrate how `interest-delay-start` affects interest invoker behavior.

#### HTML

The markup includes a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md), a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md), and an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) of type `checkbox`. We specify the `<button>` as an interest invoker by giving it the `interestfor` attribute, whose value matches the `id` of the `<p>` element. This makes the paragraph the target element. The paragraph is turned into a popover by giving it the [`popover`](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) attribute, which hides it initially.

```html live-sample___interest-invoker-delay
<button interestfor="mypopover">Button</button>
<p id="mypopover" popover>Hover tooltip</p>
<form>
  <input type="checkbox" id="apply-delay" />
  <label for="apply-delay">
    Apply an <code>interest-delay-start</code> of <code>2s</code>
  </label>
</form>
```

#### CSS

In the CSS, we specify a rule with a `.delay` selector that applies an `interest-delay-start` value of `2s` to any interest invoker the `delay` class is set on. We will set this on the `<button>` when the checkbox is checked using JavaScript.

```css live-sample___interest-invoker-delay
.delay {
  interest-delay-start: 2s;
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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interest-delay-start)

Try showing interest in the button (for example, by hovering or focusing it) and then losing interest to observe the popover showing and hiding. By default, the popover shows and hides after a very short delay.

Now check the checkbox and try the same actions again. This time, the popover should appear after a delay of `2s` when interest is shown. The delay after interest is lost should be unaffected.

### Removing `interest-delay-start` after interest has been shown

In this example, we show how to remove the `interest-delay-start` from multiple interest invoker elements after interest has been shown on one of them.

This is a useful technique. Having a popover appear as soon as interest is shown on any invoker would create a distracting and annoying user experience, which is why browsers add a small delay by default (see the [`interest-delay` description](Web-CSS-Reference-Properties-interest-delay--ba11187246.md) for more details). However, once users have shown interest in an invoker, it is convenient to allow them to move between other invokers quickly without delay.

#### HTML

The markup includes three `<button>` elements wrapped in a paragraph with a `container` class, and another paragraph that has been turned into a popover using the `popover` attribute. All three buttons are set up as interest invokers and reference the popover as their target using the `interestfor` attribute.

```html live-sample___interest-delay-remove-on-interest
<p class="container">
  <button interestfor="mypopover">Button 1</button>
  <button interestfor="mypopover">Button 2</button>
  <button interestfor="mypopover">Button 3</button>
</p>
<p id="mypopover" popover>Hover tooltip</p>
```

#### CSS

In the CSS, we apply an `interest-delay-start` value of `1s` to the buttons, then position the popover below whatever button is having interest shown on it by giving it a [position-area](Web-CSS-Reference-Properties-position-area--7fb5a4269b.md) value of `bottom` (see [Popover anchoring positioning](../web-api/Web-API-Popover_API-Using--289f850fee.md) for more information).

```css live-sample___interest-delay-remove-on-interest
button {
  interest-delay-start: 1s;
}

#mypopover {
  position-area: bottom;
}
```

Finally, we combine the [:interest-source](Web-CSS-Reference-Selectors--interest-source--5696e30f41.md) pseudo-class with the [:has()](Web-CSS-Reference-Selectors--has--96d5097472.md) pseudo-class to apply `interest-delay-start: 0s` to all buttons inside the paragraph, but only when the paragraph contains a button on which interest has been shown (that is, matched by `button:interest-source`).

```css live-sample___interest-delay-remove-on-interest
.container:has(button:interest-source) button {
  interest-delay-start: 0s;
}
```

#### Result

This renders as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interest-delay-start)

Try showing interest in any button and notice how, when you then immediately show interest in another button, the popover appears without delay. If you stop showing interest in the buttons and then start again, the initial delay will return.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interest-delay-start)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interest-delay-start)

## See also

- [interest-delay-end](Web-CSS-Reference-Properties-interest-delay-end--93a4e7e992.md), [interest-delay](Web-CSS-Reference-Properties-interest-delay--ba11187246.md)
- [Popover API](../web-api/Web-API-Popover_API--416c138a35.md)
- [Using interest invokers](../web-api/Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md)
- [CSS basic user interface](Web-CSS-Guides-Basic_user_interface--039476bb61.md) module
