---
title: MDN — `:open` CSS pseudo-class
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:open
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 114b4b7c1b4cc382664a586e6cabd26dfa690cc87de90ffba8bbf87968beabce
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 570
---

# MDN — `:open` CSS pseudo-class

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVG](../glossary/Glossary-SVG--c3ad06a176.md) · [Customizable select elements](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`appearance` CSS property](Web-CSS-Reference-Properties-appearance--57c927fd1b.md) · [`padding` CSS property](Web-CSS-Reference-Properties-padding--304cfc6ba6.md) · [`visibility` CSS property](Web-CSS-Reference-Properties-visibility--1a31c14c53.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:open) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_open/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_open/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-class`
- browser-compat: `css.selectors.open`

## Reference text

The **`:open`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-class](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) represents an element that has open and closed states, only when it is currently in the open state.

## Syntax

```css
:open {
  /* ... */
}
```

## Description

The `:open` pseudo-class selects any element currently in the open state, which includes the following elements:

- [details](../web-html/Web-HTML-Reference-Elements-details--dfab6d31e7.md) and [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) elements that are in an open state, that is, they have the `open` attribute set. This selection can also be done using an attribute selector: `details[open]`.
- [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) elements that display a picker interface for the user to choose a value from (for example [`<input type="color">`](../web-html/Web-HTML-Reference-Elements-input-color--1d5881e49e.md)), when the picker is displayed.
- [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) elements that display a drop-down picker for the user to choose a value from, when the picker is displayed. Note that when implementing [customizable select elements](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md), the picker itself can be selected using the [::picker(select)](Web-CSS-Reference-Selectors--picker--632a8466e4.md) pseudo-element.

Note that the open and closed states are semantic states, and don't necessary correlate with the visibility of the element in question. For example, a `<details>` element that is expanded to show its content is open, and will be selected by the `details:open` selector, even if it is hidden with a [visibility](Web-CSS-Reference-Properties-visibility--1a31c14c53.md) value of `hidden`.

[Popover](https://developer.mozilla.org/en-US/docs/Web/API/Popover%20API) elements (that is, elements with the [`popover`](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) attribute set on them) have distinct semantic states representing popovers that are showing or hidden, which can coexist alongside open and closed states. To target a popover element in a showing state, use the [:popover-open](https://developer.mozilla.org/en-US/docs/Web/CSS/:popover-open) pseudo-class instead.

## Examples

### Basic `:open` usage

This example demonstrates some of the HTML elements that have an open state.

#### CSS

```css
details:open > summary {
  background-color: pink;
}

:is(select, input):open {
  background-color: pink;
}
```

```css hidden
@supports not selector(:open) {
  body::before {
    content: "Your browser doesn't support the :open selector.";
    background-color: wheat;
    display: block;
    text-align: center;
    padding: 1rem 0;
  }
}
```

#### HTML

```html
<details>
  <summary>Details</summary>
  Lorem ipsum dolor sit amet, consectetur adipiscing elit. In pulvinar dapibus
  lacus, sit amet finibus lectus mollis eu. Nullam quis orci dictum, porta lacus
  et, cursus nunc. Aenean pulvinar imperdiet neque fermentum facilisis. Nulla
  facilisi. Curabitur vitae sapien ut nunc pulvinar semper vitae vitae nisi.
</details>
<hr />

<label for="pet-select">Choose a pet:</label>
<select id="pet-select">
  <option value="dog">Dog</option>
  <option value="cat">Cat</option>
  <option value="hamster">Hamster</option>
</select>
<hr />

<label for="start">Start date:</label>
<input type="date" id="start" />
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:open)

### Custom `<select>` styling with `:open`

In this example, we give a basic [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element some custom styling. The `:open` pseudo-class is used to apply a styling enhancement to its open state — when the dropdown menu is displayed.

#### HTML

There is nothing special about our fruit selector.

```html
<label>
  Choose your favorite fruit:
  <select name="fruit">
    <option>apple</option>
    <option>banana</option>
    <option>boysenberry</option>
    <option>cranberry</option>
    <option>fig</option>
    <option>grapefruit</option>
    <option>lemon</option>
    <option>orange</option>
    <option>papaya</option>
    <option>pomegranate</option>
    <option>tomato</option>
  </select>
</label>
```

> [!NOTE]
> We are not using a multi-line `<select>` (that is, one with the [`multiple`](../web-html/Web-HTML-Reference-Attributes-multiple--a55acaabc7.md) attribute set) — those tend to render as a scrolling list box rather than a dropdown menu, so don't have an open state.

#### CSS

In the CSS, we set an [appearance](Web-CSS-Reference-Properties-appearance--57c927fd1b.md) value of `none` on our `<select>` element to remove the default OS styling from the select box, and provide some basic styles of or own. Most notably, we set an [SVG](../glossary/Glossary-SVG--c3ad06a176.md) background image of a down arrow on the right-hand side — users tend to recognize `<select>` elements by the down arrow, so it is a good idea to include it.

We then set some [padding](Web-CSS-Reference-Properties-padding--304cfc6ba6.md) on the surrounding [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md) element, and a transparent border to keep the layout consistent when we later add a colored border to it.

```css
select {
  appearance: none;
  width: 100%;
  display: block;
  font-family: inherit;
  font-size: 100%;
  padding: 5px;
  border: 1px solid black;
  background: url("data:image/svg+xml,%3Csvg width='20' height='20' viewBox='0 0 20 20' xmlns='http://www.w3.org/2000/svg'%3E%3Cpolygon points='5,5 15,5 10,15'/%3E%3C/svg%3E")
    no-repeat right 3px center / 1em 1em;
}

label {
  font-family: sans-serif;
  max-width: 20em;
  display: block;
  padding: 20px;
  border: 2px solid transparent;
}
```

When the `<select>` is opened, we use the `:open` pseudo-class to set a different background color and change the background image to an up arrow. We also set a different background color and border on the enclosing `<label>` element using a combination of the `:open` and [:has()](Web-CSS-Reference-Selectors--has--96d5097472.md) pseudo-classes to create a parent selector. We are literally saying "select the `<label>`, but only when its descendant `<select>` is open."

```css
select:open {
  background-color: #f8f2dc;
  background-image: url("data:image/svg+xml,%3Csvg width='20' height='20' viewBox='0 0 20 20' xmlns='http://www.w3.org/2000/svg'%3E%3Cpolygon points='5,15 10,5 15,15'/%3E%3C/svg%3E");
}

label:has(select:open) {
  background-color: #81adc8;
  border-color: #cd4631;
}
```

#### Result

The result is as follows. Try opening the `<select>` dropdown to see the effect on the styling:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:open)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:open)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:open)

## See also

- [details](../web-html/Web-HTML-Reference-Elements-details--dfab6d31e7.md), [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md), [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md), and [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) elements
- [:popover-open](https://developer.mozilla.org/en-US/docs/Web/CSS/:popover-open) pseudo-class
- [:modal](Web-CSS-Reference-Selectors--modal--6e58cb8d67.md)
