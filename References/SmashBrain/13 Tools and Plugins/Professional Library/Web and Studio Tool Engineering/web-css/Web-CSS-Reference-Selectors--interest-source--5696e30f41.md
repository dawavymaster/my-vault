---
title: MDN — `:interest-source` CSS pseudo-class
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:interest-source
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fc30bb598f0f2c3589f7fca4c1687382503f897ce76ffe45056e3226c9fb17f7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 241
upstream_status:
- experimental
---

# MDN — `:interest-source` CSS pseudo-class

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Popover API](../web-api/Web-API-Popover_API--416c138a35.md) · [Using interest invokers](../web-api/Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md) · [`background-color` CSS property](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) · [`:interest-target` CSS pseudo-class](Web-CSS-Reference-Selectors--interest-target--fb3a52daab.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:interest-source) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_interest-source/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_interest-source/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-class`
- browser-compat: `css.selectors.interest-source`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:interest-source)

The **`:interest-source`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-class](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) represents an [interest invoker](../web-api/Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md) element when interest is shown on it.

## Syntax

```css
:interest-source {
  /* ... */
}
```

## Examples

### Selecting an interest invoker element

In this example, we demonstrate how `:interest-source` can be used to apply styles to an interest invoker element when interest is shown on it.

#### HTML

The markup includes a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) and a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md). We specify the `<button>` as an interest invoker by giving it the `interestfor` attribute whose value matches the `id` of the `<p>` element, making the paragraph the target element. The paragraph is turned into a popover by giving it the [`popover`](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) attribute, which hides it initially.

```html live-sample___interest-source
<button interestfor="mypopover">Button</button>
<p id="mypopover" popover>A hover tooltip</p>
```

#### CSS

In the CSS, we specify a rule with an `:interest-source` selector to apply a specific combination of [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) and [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) to the `<button>` when interest is shown on it. We also apply some other styles to the `<button>`, which are hidden for brevity.

```css hidden live-sample___interest-source
button {
  margin: 10px;
  padding: 5px 10px;
  border: 1px solid #dddddd;
  border-radius: 5px;
  font-size: 1.5em;
  background-color: #eeeeee;

  cursor: pointer;
}
```

```css live-sample___interest-source
button:interest-source {
  background-color: hotpink;
  color: purple;
}
```

#### Result

This renders as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:interest-source)

Try showing interest in the button (for example, by hovering or focusing it), and note how the `hotpink` and `purple` color combination is applied only when interest is shown.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:interest-source)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:interest-source)

## See also

- [:interest-target](Web-CSS-Reference-Selectors--interest-target--fb3a52daab.md)
- [Popover API](../web-api/Web-API-Popover_API--416c138a35.md)
- [Using interest invokers](../web-api/Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md)
- [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md) module
