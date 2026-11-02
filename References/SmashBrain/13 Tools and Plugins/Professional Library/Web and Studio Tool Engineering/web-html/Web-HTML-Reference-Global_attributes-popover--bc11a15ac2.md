---
title: MDN — `popover` HTML global attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/popover
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f19118c6e3743aad0fd7a2f3ef64f8a09aef926fcdc1b0c6304bca32f137f13c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 880
---

# MDN — `popover` HTML global attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: blur event](../web-api/Web-API-Element-blur_event--6ff9d8d26b.md) · [Element: mouseout event](../web-api/Web-API-Element-mouseout_event--32527dfa98.md) · [HTMLElement: showPopover() method](../web-api/Web-API-HTMLElement-showPopover--9377b18059.md) · [HTMLElement: togglePopover() method](../web-api/Web-API-HTMLElement-togglePopover--636d3c3c92.md) · [Using the Popover API](../web-api/Web-API-Popover_API-Using--289f850fee.md) · [CSS anchor positioning](../web-css/Web-CSS-Guides-Anchor_positioning--91b2a2291b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/popover) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/popover/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/popover/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `html.global_attributes.popover`

## Reference text

The **`popover`** [global attribute](Web-HTML-Reference-Global_attributes--780384c16d.md) is used to designate an element as a popover element.

## Value

The `popover` attribute can take one of the following values:

- `"auto"`
  - : [`auto`](../web-api/Web-API-Popover_API-Using--289f850fee.md) popovers can be "light dismissed" — this means that you can hide the popover by clicking outside it or pressing the <kbd>Esc</kbd> key. Showing an `auto` popover will generally close other `auto` popovers that are already displayed, unless they are nested.

    > [!NOTE]
    > Setting an empty value for `popover` — `popover` or `popover=""` — is equivalent to setting `popover="auto"`.

- `"hint"`
  - : [`hint`](../web-api/Web-API-Popover_API-Using--289f850fee.md) popovers do not close `auto` popovers when they are displayed, but will close other hint popovers that are not its ancestors in the [hint stack](../web-api/Web-API-Popover_API-Using--289f850fee.md).
    They can be light dismissed and will respond to close requests.

- `"manual"`
  - : [`manual`](../web-api/Web-API-Popover_API-Using--289f850fee.md) popovers cannot be "light dismissed" and are not automatically closed. Popovers must explicitly be displayed and closed using declarative show/hide/toggle buttons or JavaScript. Multiple independent `manual` popovers can be shown simultaneously.

## Description

Popover elements are hidden via `display: none` until opened via an invoking/control element (i.e., a `<button>` or `<input type="button">` with a [`popovertarget`](Web-HTML-Reference-Elements-button--7f37a65258.md) attribute) or a [HTMLElement.showPopover()](../web-api/Web-API-HTMLElement-showPopover--9377b18059.md) call.

When open, popover elements will appear above all other elements in the [top layer](https://developer.mozilla.org/en-US/docs/Glossary/top%20layer), and won't be influenced by parent elements' [position](../web-css/Web-CSS-Reference-Properties-position--eb23718820.md) or [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow) styling.

Popovers that have the [`auto`](../web-api/Web-API-Popover_API-Using--289f850fee.md) state can be shown and hidden using associated controls (designated by the [`popovertarget`](Web-HTML-Reference-Elements-button--7f37a65258.md) attribute) and "light dismissed" by clicking outside the popover area, opening another popover, or pressing browser-specific mechanisms such as the <kbd>Esc</kbd> key.

Generally only one `auto` popover can be displayed on-screen at a time — showing a second popover when one is already shown will hide the first one. The exception to this rule is when you have nested auto popovers. See [Nested popovers](../web-api/Web-API-Popover_API-Using--289f850fee.md) for more details.

They can also be controlled using JavaScript, for example the [HTMLElement.togglePopover()](../web-api/Web-API-HTMLElement-togglePopover--636d3c3c92.md) method can be used to toggle a popover between shown and hidden.

By contrast, [`manual`](../web-api/Web-API-Popover_API-Using--289f850fee.md) popovers must be manually shown and hidden — they don't automatically close other popovers when they are displayed and they can't be light dismissed. This allows for use cases where you want to show multiple popovers at the same time.

[`hint`](../web-api/Web-API-Popover_API-Using--289f850fee.md) popovers do not close `auto` popovers when they are displayed, but will close other hint popovers that are not its ancestors in the hint stack. They can be light dismissed and will respond to close requests.

Usually `hint` popovers are shown and hidden in response to non-click JavaScript events such as [`mouseover`](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseover_event)/[`mouseout`](../web-api/Web-API-Element-mouseout_event--32527dfa98.md) and [`focus`](https://developer.mozilla.org/en-US/docs/Web/API/Element/focus_event)/[`blur`](../web-api/Web-API-Element-blur_event--6ff9d8d26b.md). Clicking a button to open a `hint` popover would cause an open `auto` popover to light-dismiss.

For detailed information on usage, see the [Popover API](https://developer.mozilla.org/en-US/docs/Web/API/Popover%20API) landing page.

## Examples

### Making an element a popover

The following code renders a button that, when activated, will open a popover element. This behavior can be achieved using HTML alone.

```html
<button popovertarget="my-popover">Open Popover</button>

<div popover id="my-popover">Greetings, one and all!</div>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/popover)

### Nesting popovers

In this example, a button opens a popover that contains additional nested popovers. The nested popovers can be opened without closing the original menu popover.

#### HTML

In the first part of the HTML, we create a [button](Web-HTML-Reference-Elements-button--7f37a65258.md) that will open the main popover, which is a menu containing a few options.

```html
<header>
  <button popovertarget="menu">Open Menu</button>
</header>
<main>
  <!--  Page content goes here  -->
</main>
```

In the second part of the HTML, we create the menu popover that is opened by the button we created in the previous code block. This menu popover contains an unordered list of menu items, each with an info button that opens a nested popover. The menu popover uses `popover="auto"`, which means it will not be closed when the nested popovers are opened.

```html
<!-- menu popover -->
<div id="menu" popover="auto">
  <ul>
    <li>
      <a href="#">New thing</a><button popovertarget="new-info">ⓘ</button>
    </li>
    <li>
      <a href="#">Open thing</a><button popovertarget="open-info">ⓘ</button>
    </li>
    <li>
      <a href="#">Save thing</a><button popovertarget="save-info">ⓘ</button>
    </li>
    <li>
      <a href="#">Close thing</a><button popovertarget="close-info">ⓘ</button>
    </li>
  </ul>
</div>
```

In the final part of the HTML, we create the info popovers for each menu item. Each popover includes `popover="hint"`, which means it will not close the original menu popover but will close the other open info popovers.

```html
<!-- info popovers -->
<div id="new-info" class="info-popover" popover="hint">
  This is some information about <strong>creating a new</strong> thing.
</div>
<div id="open-info" class="info-popover" popover="hint">
  This is some information about <strong>opening an existing</strong> thing.
</div>
<div id="save-info" class="info-popover" popover="hint">
  This is some information about <strong>saving the current</strong> thing.
</div>
<div id="close-info" class="info-popover" popover="hint">
  This is some information about <strong>closing the current</strong> thing.
</div>
```

#### CSS

```css hidden
header {
  display: flex;
  justify-content: center;
}
header button {
  margin: 0.4rem auto;
}
```

We've used [anchor positioning](../web-css/Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) to position the menu popover below the `<button>` and [grid](../web-css/Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) to lay out the menu items and info buttons.

```css
#menu {
  margin: 0;
  margin-top: 0.4rem;
  inset: auto;
  position-area: bottom;
}
#menu ul {
  display: grid;
  grid-template-columns: max-content 1fr;
  gap: 0.4rem;
  padding: 0.4rem;
}
#menu li {
  grid-column: span 2;
  display: grid;
  grid: inherit;
  grid-template-columns: subgrid;
  gap: 1.4rem;
}
li [popovertarget] {
  cursor: pointer;
  font-size: 1.2rem;
}
li button {
  border: none;
  padding: 0;
  background-color: inherit;
}
```

Here, we've used anchor positioning to make the info popovers appear to the right of their respective info buttons.

```css
div.info-popover {
  margin: 2rem;
  inset: auto;
  max-width: 300px;
  position-area: right;
}
```

#### Result

Click the _Open Menu_ button, then click the info icons (ⓘ) next to the menu options to open the info popovers.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/popover)

> [!NOTE]
> See our [Popover API examples landing page](https://mdn.github.io/dom-examples/popover-api/) to access the full collection of MDN popover examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/popover)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/popover)

## See also

- [Popover API](https://developer.mozilla.org/en-US/docs/Web/API/Popover%20API)
- [`popovertarget`](Web-HTML-Reference-Elements-button--7f37a65258.md) HTML attribute
- [`popovertargetaction`](Web-HTML-Reference-Elements-button--7f37a65258.md) HTML attribute
- [::backdrop](../web-css/Web-CSS-Reference-Selectors--backdrop--aedba70b25.md) CSS pseudo-element
- [:popover-open](https://developer.mozilla.org/en-US/docs/Web/CSS/:popover-open) CSS pseudo-class
