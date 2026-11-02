---
title: MDN — `:interest-target` CSS pseudo-class
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:interest-target
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b845173e1b2909ec23979d08bb3da016e5040f9a2c655593b731297684b5eec8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 232
upstream_status:
- experimental
---

# MDN — `:interest-target` CSS pseudo-class

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Popover API](../web-api/Web-API-Popover_API--416c138a35.md) · [Using interest invokers](../web-api/Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md) · [`:interest-source` CSS pseudo-class](Web-CSS-Reference-Selectors--interest-source--5696e30f41.md) · [Pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:interest-target) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_interest-target/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_interest-target/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-class`
- browser-compat: `css.selectors.interest-target`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:interest-target)

The **`:interest-target`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-class](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) represents the target element associated with an [interest invoker](../web-api/Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md) when interest is shown on that invoker.

## Syntax

```css
:interest-target {
  /* ... */
}
```

## Examples

### Selecting the target element associated with an interest invoker

In this example, we demonstrate how `:interest-target` can be used to apply styles to an interest invoker element's target element when interest is shown on the invoker.

#### HTML

The markup includes a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) and a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md). We specify the `<button>` as an interest invoker by giving it the `interestfor` attribute whose value matches the `id` of the `<p>` element, making the paragraph the target element.

```html live-sample___interest-target
<button interestfor="mytarget">Button</button>
<p id="mytarget">A paragraph</p>
```

#### CSS

In the CSS, we specify a rule with an `:interest-target` selector, which will apply a specific set of styles to the `<p>` element when interest is shown in the `<button>`. We also apply some other styles to the `<button>`, which we've hidden for brevity.

```css hidden live-sample___interest-target
body {
  margin: 10px;
}

button {
  padding: 5px 10px;
  border: 1px solid #dddddd;
  border-radius: 5px;
  background-color: #eeeeee;

  cursor: pointer;
}
```

```css live-sample___interest-target
p:interest-target {
  font-size: 1.5em;
  font-family: sans-serif;
  padding: 10px;
  background-color: hotpink;
  color: purple;
}
```

#### Result

This renders as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:interest-target)

Try showing interest in the button (for example, by hovering or focusing it), and note how this results in the styles shown earlier being applied to the paragraph.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:interest-target)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:interest-target)

## See also

- [:interest-source](Web-CSS-Reference-Selectors--interest-source--5696e30f41.md)
- [Popover API](../web-api/Web-API-Popover_API--416c138a35.md)
- [Using interest invokers](../web-api/Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md)
- [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md) module
