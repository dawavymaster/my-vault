---
title: MDN — Customizable select elements
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Customizable_select
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8d7addb175d66cf9765c3f980f5fe5aac7bccaf45c52c84c116fd1f07a26b58a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 3298
---

# MDN — Customizable select elements

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Advanced form styling](Learn_web_development-Extensions-Forms-Advanced_form_styling--9a06c8b0e3.md) · [Customizable select listboxes](Learn_web_development-Extensions-Forms-Customizable_select_listbo--8bc5900bf5.md) · [Node: cloneNode() method](../web-api/Web-API-Node-cloneNode--b6cfc0a660.md) · [Node: textContent property](../web-api/Web-API-Node-textContent--bc984df7ef.md) · [Popover API](../web-api/Web-API-Popover_API--416c138a35.md) · [Using the Popover API](../web-api/Web-API-Popover_API-Using--289f850fee.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Customizable_select) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/forms/customizable_select/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/forms/customizable_select/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-module-chapter`
- browser-compat: `css.properties.appearance.base-select`

## Reference text

[MDN PreviousMenuNext — Learn_web_development/Extensions/Forms/Advanced_form_styling](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Customizable_select)

This article explains how to create fully-customized [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) elements using experimental browser features. This includes having full control over styling the select button, drop-down picker, arrow icon, current selection checkmark, and each individual [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) element.

> [!WARNING]
> The CSS and HTML features demonstrated in this article currently have limited browser support; check the browser compatibility tables on the individual feature reference pages for more details. Some JavaScript frameworks block these features; in others, they cause hydration failures when Server-Side Rendering (SSR) is enabled.

## Background

Traditionally it has been difficult to customize the look and feel of `<select>` elements because they contain internals that are styled at the operating system level, which can't be targeted using CSS. This includes the drop-down picker, arrow icon, and so on.

Previously, the best available option — aside from using a custom JavaScript library — was to set an [appearance](../web-css/Web-CSS-Reference-Properties-appearance--57c927fd1b.md) value of `none` on the `<select>` element to strip away some of the OS-level styling, and then use CSS to customize the bits that can be styled. This technique is explained in [Advanced form styling](Learn_web_development-Extensions-Forms-Advanced_form_styling--9a06c8b0e3.md).

Customizable `<select>` elements provide a solution to these issues. They allow you to build examples like the following, using only HTML and CSS, which are fully customized in [supporting browsers](#browser_compatibility). This includes `<select>` and drop-down picker layout, color scheme, icons, font, transitions, positioning, markers to indicate the selected icon, and more.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Customizable_select)

In addition, they provide a progressive enhancement on top of existing functionality, falling back to "classic" selects in non-supporting browsers.

You'll find out how to build this example in the sections below.

> [!NOTE]
> This article covers the background behind customizable selects and shows how to build "single dropdown" selects that take advantage of these features — that is, dropdown menus that display a single option at a time and allow a single option to be selected.
>
> For information on creating "listbox" selects — menus that display multiple options at once and allow a single option or multiple options to be selected — see [Customizable select listboxes](Learn_web_development-Extensions-Forms-Customizable_select_listbo--8bc5900bf5.md).

## What features comprise a customizable select?

You can build customizable `<select>` elements using the following HTML and CSS features:

- Plain old [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md), [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md), and [optgroup](../web-html/Web-HTML-Reference-Elements-optgroup--e7688841d8.md) elements. These work just the same as in "classic" selects, except that they have additional permitted content types.
- A [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) element included as the first child inside the `<select>` element, which wasn't previously allowed in "classic" selects. When this is included, it replaces the default "button" rendering of the closed `<select>` element. This is commonly known as the **select button** (as it is the button you need to press to open the drop-down picker).
  > [!NOTE]
  > The select button is [inert](../web-html/Web-HTML-Reference-Global_attributes-inert--6c86944128.md) by default so that if interactive children (for example, links or buttons) are included inside it, it will still be treated like a single button for interaction purposes — for example, the child items won't be focusable or clickable.
- The [selectedcontent](../web-html/Web-HTML-Reference-Elements-selectedcontent--a2fcf6420d.md) element can optionally be included inside the `<select>` element's first child `<button>` element to display the currently selected value inside the _closed_ `<select>` element.
  This contains a clone of the currently-selected `<option>` element's content (created using [cloneNode()](../web-api/Web-API-Node-cloneNode--b6cfc0a660.md) under the hood).
- The [::picker(select)](../web-css/Web-CSS-Reference-Selectors--picker--632a8466e4.md) pseudo-element, which targets the entire contents of the picker. This includes all elements inside the `<select>` element, except the first child `<button>`.
- The [appearance](../web-css/Web-CSS-Reference-Properties-appearance--57c927fd1b.md) property value `base-select`, which opts the `<select>` element and the `::picker(select)` pseudo-element into the browser-defined default styles and behavior for customizable select.
- The [:open](../web-css/Web-CSS-Reference-Selectors--open--2f985f79c4.md) pseudo-class, which targets the select button when the picker (`::picker(select)`) is open.
- The [::picker-icon](../web-css/Web-CSS-Reference-Selectors--picker-icon--64747071f7.md) pseudo-element, which targets the icon inside the select button — the arrow that points down when the select is closed.
- The [:checked](../web-css/Web-CSS-Reference-Selectors--checked--8db3775ace.md) pseudo-class, which targets the currently-selected `<option>` element.
- The [::checkmark](../web-css/Web-CSS-Reference-Selectors--checkmark--484255a519.md) pseudo-element, which targets the checkmark placed inside the currently-selected `<option>` element to provide a visual indication of which one is selected.

In addition, the `<select>` element and its drop-down picker have an implicit anchor reference, meaning that the picker is automatically associated with the `<select>` element via [CSS anchor positioning](../web-css/Web-CSS-Guides-Anchor_positioning--91b2a2291b.md). The browser default styles position the picker relative to the button (the anchor) and you can customize this position as explained in [Positioning elements relative to their anchor](../web-css/Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md). The browser default styles also define some position-try fallbacks that reposition the picker if it is in danger of overflowing the viewport. Position try fallback are explained in [Handling overflow: try fallbacks and conditional hiding](../web-css/Web-CSS-Guides-Anchor_positioning-Try_options_hiding--b1c1b27caa.md).

> [!NOTE]
> You can check browser support for customizable `<select>` by viewing the browser compatibility tables on the reference pages for related features such as [selectedcontent](../web-html/Web-HTML-Reference-Elements-selectedcontent--a2fcf6420d.md), [::picker(select)](../web-css/Web-CSS-Reference-Selectors--picker--632a8466e4.md), and [::checkmark](../web-css/Web-CSS-Reference-Selectors--checkmark--484255a519.md).

Let's look at all of the above features in action, by walking through the example shown at the top of the page.

## Customizable select markup

Our example is a typical [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) menu that allows you to choose a pet. The markup is as follows:

```html live-sample___plain-render live-sample___second-render live-sample___third-render live-sample___fourth-render live-sample___full-render
<form>
  <p>
    <label for="pet-select">Select pet:</label>
    <select id="pet-select">
      <button>
        <selectedcontent></selectedcontent>
      </button>

      <option value="">Please select a pet</option>
      <option value="cat">
        <span class="icon" aria-hidden="true">🐱</span>
        <span class="option-label">Cat</span>
      </option>
      <option value="dog">
        <span class="icon" aria-hidden="true">🐶</span>
        <span class="option-label">Dog</span>
      </option>
      <option value="hamster">
        <span class="icon" aria-hidden="true">🐹</span>
        <span class="option-label">Hamster</span>
      </option>
      <option value="chicken">
        <span class="icon" aria-hidden="true">🐔</span>
        <span class="option-label">Chicken</span>
      </option>
      <option value="fish">
        <span class="icon" aria-hidden="true">🐟</span>
        <span class="option-label">Fish</span>
      </option>
      <option value="snake">
        <span class="icon" aria-hidden="true">🐍</span>
        <span class="option-label">Snake</span>
      </option>
    </select>
  </p>
</form>
```

> [!NOTE]
> The [`aria-hidden="true"`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-hidden--fdf2c82a4b.md) attribute is included on the icons so that they will be hidden from assistive technologies, avoiding the option values being announced twice (for example, "cat cat").

The example markup is nearly the same as "classic" `<select>` markup, with the following differences:

- The `<button><selectedcontent></selectedcontent></button>` structure represents the select [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md).
  Adding the [selectedcontent](../web-html/Web-HTML-Reference-Elements-selectedcontent--a2fcf6420d.md) element causes the browser to clone the currently-selected [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md) inside the button, which you can then [provide custom styles for](#adjusting_the_styling_of_the_selected_option_contents_inside_the_select_button). If this structure is not included in your markup, the browser will fall back to rendering the selected option's text inside the default button, and you won't be able to style it as easily.
  > [!NOTE]
  > You _can_ include arbitrary content inside the `<button>` to render whatever you want inside the closed `<select>`, but be careful when doing this. What you include can alter the accessible value exposed to assistive technology for the `<select>` element.
- The rest of the `<select>` contents represents the drop-down picker, which is usually limited to the `<option>` elements representing the different choices in the picker. You can include other content in the picker, but it is not recommended.
- Traditionally, `<option>` elements could only contain text, but in a customizable select you can include other markup structures like images, other non-interactive text-level semantic elements, and more. You can even use the [::before](../web-css/Web-CSS-Reference-Selectors--before--6ca277e890.md) and [::after](../web-css/Web-CSS-Reference-Selectors--after--632edf527e.md) pseudo-elements to include other content, although bear in mind that this wouldn't be included in the submittable value. In our example, each `<option>` contains two [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) elements containing an icon and a text label respectively, allowing each one to be styled and positioned independently.

  > [!NOTE]
  > Because the `<option>` content can contain multi-level DOM sub-trees, not just text nodes, there are rules concerning how the browser should extract the [current `<select>` value](https://developer.mozilla.org/en-US/docs/Web/API/HTMLSelectElement/value) via JavaScript. The selected `<option>` element's [textContent](../web-api/Web-API-Node-textContent--bc984df7ef.md) property value is retrieved, [trim()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/trim) is run on it, and the result is set as the `<select>` value.

This design allows non-supporting browsers to fall back to a classic `<select>` experience. The `<button><selectedcontent></selectedcontent></button>` structure will be ignored completely, and the non-text `<option>` contents will be stripped out to just leave the text node contents, but the result will still function.

## Opting in to the custom select rendering

To opt-in to the custom select functionality and minimal browser base styles (and remove the OS-provided styling), your `<select>` element and its drop-down picker (represented by the `::picker(select)` pseudo-element) both need to have an [appearance](../web-css/Web-CSS-Reference-Properties-appearance--57c927fd1b.md) value of `base-select` set on them:

```css live-sample___plain-render live-sample___second-render live-sample___third-render live-sample___fourth-render live-sample___full-render
select,
::picker(select) {
  appearance: base-select;
}
```

```css hidden live-sample___plain-render live-sample___second-render live-sample___third-render live-sample___fourth-render live-sample___full-render
* {
  box-sizing: border-box;
}

html {
  font-family: "Helvetica", "Arial", sans-serif;
}

body {
  width: 100%;
  padding: 0 10px;
  max-width: 480px;
  margin: 0 auto;
}

h2 {
  font-size: 1.2rem;
}

p {
  display: flex;
  gap: 10px;
}

label {
  width: fit-content;
  align-self: center;
}

select {
  flex: 1;
}
```

You can choose to opt-in just the `<select>` element to the new functionality, leaving the picker with the default OS styling, but in most cases, you'll want to opt-in both. You can't opt-in the picker without opting in the `<select>` element.

Once this is done, the result is a very plain rendering of a `<select>` element:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Customizable_select)

You are now free to style this in any way you want. To begin with, the `<select>` element has custom [border](../web-css/Web-CSS-Reference-Properties-border--0cf5caaf6b.md), [background](../web-css/Web-CSS-Reference-Properties-background--4ffa7cb394.md) (which changes on [:hover](../web-css/Web-CSS-Reference-Selectors--hover--6ff31c8f66.md) or [:focus](../web-css/Web-CSS-Reference-Selectors--focus--326e3930ee.md)), and [padding](../web-css/Web-CSS-Reference-Properties-padding--304cfc6ba6.md) values set, plus a [transition](../web-css/Web-CSS-Reference-Properties-transition--5d723926a0.md) so that the background change animates smoothly:

```css live-sample___second-render live-sample___third-render live-sample___fourth-render live-sample___full-render
select {
  border: 2px solid #dddddd;
  background: #eeeeee;
  padding: 10px;
  transition: 0.4s;
}

select:hover,
select:focus {
  background: #dddddd;
}
```

## Styling the picker icon

To style the icon inside the select button — the arrow that points down when the select is closed — you can target it with the [::picker-icon](../web-css/Web-CSS-Reference-Selectors--picker-icon--64747071f7.md) pseudo-element. The following code gives the icon a custom [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) and a `transition` so that changes to its [rotate](https://developer.mozilla.org/en-US/docs/Web/CSS/rotate) property are smoothly animated:

```css live-sample___second-render live-sample___third-render live-sample___fourth-render live-sample___full-render
select::picker-icon {
  color: #999999;
  transition: 0.4s rotate;
}
```

Next up, `::picker-icon` is combined with the [:open](../web-css/Web-CSS-Reference-Selectors--open--2f985f79c4.md) pseudo-class — which targets the select button only when the drop-down picker is open — to give the icon a `rotate` value of `180deg` when the `<select>` is opened.

```css live-sample___second-render live-sample___third-render live-sample___fourth-render live-sample___full-render
select:open::picker-icon {
  rotate: 180deg;
}
```

Let's have a look at the work so far — note how the picker arrow rotates smoothly through 180 degrees when the `<select>` opens and closes:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Customizable_select)

## Styling the drop-down picker

The drop-down picker can be targeted using the [::picker(select)](../web-css/Web-CSS-Reference-Selectors--picker--632a8466e4.md) pseudo-element. As mentioned earlier, the picker contains everything inside the `<select>` element that isn't the button and the `<selectedcontent>`. In our example, this means all the `<option>` elements and their contents.

The picker is a [popover](../web-api/Web-API-Popover_API--416c138a35.md). Therefore, when the picker is opened, its contents (contained within the `::picker(select)` pseudo-element) are promoted to the [top layer](https://developer.mozilla.org/en-US/docs/Glossary/top%20layer). This ensures that the picker displays on top of other elements and interacts gracefully with other popovers on the page (for example, closing unrelated popovers that are already open).

> [!NOTE]
> The select's drop-down picker is also subject to [top-layer ancestor matching boundary](../web-css/Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) behavior. This ensures that [:hover](../web-css/Web-CSS-Reference-Selectors--hover--6ff31c8f66.md), [:active](../web-css/Web-CSS-Reference-Selectors--active--c517ff6cc6.md), or [:focus-within](https://developer.mozilla.org/en-US/docs/Web/CSS/:focus-within) styles applied to the `<select>` will only match the picker's descendants while the picker is interacted with, not the `<select>` itself.

In our example, we start by removing the picker's default black [border](../web-css/Web-CSS-Reference-Properties-border--0cf5caaf6b.md):

```css live-sample___third-render live-sample___fourth-render live-sample___full-render
::picker(select) {
  border: none;
}
```

> [!NOTE]
> The argument passed to the `::picker()` pseudo-element represents the type of element whose picker you want to target — in this case, `<select>` elements. If you want to select the picker of one specific `<select>` element rather than all of them, you can combine the `::picker()` pseudo-element with another selector. For example, our example `<select>` has an ID of `pet-select`, so its picker can be exclusively targeted with `#pet-select::picker(select) { ... }`.

Now the `<option>` elements are styled. They are laid out with [flexbox](../web-css/Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md), aligning them all to the start of the flex container and including a `20px` [gap](../web-css/Web-CSS-Reference-Properties-gap--19bf0cc7a8.md) between each one. Each `<option>` is also given the same [border](../web-css/Web-CSS-Reference-Properties-border--0cf5caaf6b.md), [background](../web-css/Web-CSS-Reference-Properties-background--4ffa7cb394.md), [padding](../web-css/Web-CSS-Reference-Properties-padding--304cfc6ba6.md), and [transition](../web-css/Web-CSS-Reference-Properties-transition--5d723926a0.md) as the `<select>`, to provide a consistent look and feel:

```css live-sample___third-render live-sample___fourth-render live-sample___full-render
option {
  display: flex;
  justify-content: flex-start;
  gap: 20px;

  border: 2px solid #dddddd;
  background: #eeeeee;
  padding: 10px;
  transition: 0.4s;
}
```

> [!NOTE]
> Customizable `<select>` element `<option>`s have `display: flex` set on them by default, but it is included in our stylesheet anyway to clarify what is going on.

Next, a combination of the [:first-of-type](https://developer.mozilla.org/en-US/docs/Web/CSS/:first-of-type), [:last-of-type](https://developer.mozilla.org/en-US/docs/Web/CSS/:last-of-type), and [:not()](../web-css/Web-CSS-Reference-Selectors--not--ec30b6377e.md) pseudo-classes is used to set an appropriate [border-radius](../web-css/Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) on the top and bottom `<option>` elements, and remove the [border-bottom](../web-css/Web-CSS-Reference-Properties-border-bottom--8b6f848171.md) from all `<option>` elements — except the last one so the borders don't look messy and doubled-up. We also set the same `border-radius` on the outer `::picker(select)` container so that we don't end up with an ugly square white box around the options if we decide to set a different background-color on the page.

```css live-sample___third-render live-sample___fourth-render live-sample___full-render
option:first-of-type {
  border-radius: 8px 8px 0 0;
}

option:last-of-type {
  border-radius: 0 0 8px 8px;
}

::picker(select) {
  border-radius: 8px;
}

option:not(option:last-of-type) {
  border-bottom: none;
}
```

Next, a different `background` color is set on the odd-numbered `<option>` elements using [:nth-of-type(odd)](../web-css/Web-CSS-Reference-Selectors--nth-of-type--d14fb903ca.md) to implement zebra-striping, and a different `background` color is set on the `<option>` elements on focus and hover, to provide a useful visual highlight during selection:

```css live-sample___third-render live-sample___fourth-render live-sample___full-render
option:nth-of-type(odd) {
  background: white;
}

option:hover,
option:focus {
  background: plum;
}
```

Finally for this section, a larger [font-size](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) is set on the `<option>` icons (contained within `<span>` elements with a class of `icon`) to make them bigger, and the [text-box](../web-css/Web-CSS-Reference-Properties-text-box--d5b41919c1.md) property is used to remove some of the annoying spacing at the block-start and block-end edges of the icon emojis, making them align better with the text labels:

```css live-sample___third-render live-sample___fourth-render live-sample___full-render
option .icon {
  font-size: 1.6rem;
  text-box: trim-both cap alphabetic;
}
```

Our example now renders like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Customizable_select)

## Adjusting the styling of the selected option contents inside the select button

If you select any pet option from the last few live examples, you'll notice a problem — the pet icons cause the select button to increase in height, which also changes the position of the picker icon, and there is no spacing between the option icon and label.

This can be fixed by hiding the icon when it is contained inside `<selectedcontent>`, which represents the contents of the selected `<option>` as they appear inside the select button. In our example, it is hidden using [display: none](https://developer.mozilla.org/en-US/docs/Web/CSS/display):

```css live-sample___fourth-render live-sample___full-render
selectedcontent .icon {
  display: none;
}
```

This does not affect the styling of the `<option>` contents as they appear inside the drop-down picker.

## Styling the currently selected option

To style the currently selected `<option>` as it appears inside the drop-down picker, you can target it using the [:checked](../web-css/Web-CSS-Reference-Selectors--checked--8db3775ace.md) pseudo-class. This is used to set the selected `<option>` element's [font-weight](https://developer.mozilla.org/en-US/docs/Web/CSS/font-weight) to `bold`:

```css live-sample___fourth-render live-sample___full-render
option:checked {
  font-weight: bold;
}
```

## Styling the current selection checkmark

You've probably noticed that when you open the picker to make a selection, the currently selected `<option>` has a checkmark at its inline-start end. This checkmark can be targeted using the [::checkmark](../web-css/Web-CSS-Reference-Selectors--checkmark--484255a519.md) pseudo-element. For example, you might want to hide this checkmark (for example, via `display: none`).

You could also choose to do something a bit more interesting with it — earlier on the `<option>` elements were laid out horizontally using flexbox, with the flex items being aligned to the start of the row. In the below rule, the checkmark is moved from the start of the row to the end by setting an [order](../web-css/Web-CSS-Reference-Properties-order--b618d756a5.md) value on it greater than `0`, and aligning it to the end of the row using an `auto` [margin-left](../web-css/Web-CSS-Reference-Properties-margin-left--7f340a3fd2.md) value (see [Alignment and auto margins](../web-css/Web-CSS-Guides-Box_alignment-In_flexbox--4c2696d4de.md)).

Finally, the value of the [content](../web-css/Web-CSS-Reference-Properties-content--d4510d39ad.md) property is set to a different emoji, to set a different icon to display.

```css live-sample___fourth-render live-sample___full-render
option::checkmark {
  order: 1;
  margin-left: auto;
  content: "☑️";
}
```

> [!NOTE]
> The `::checkmark` and `::picker-icon` pseudo-elements are not included in the accessibility tree, so any generated [content](../web-css/Web-CSS-Reference-Properties-content--d4510d39ad.md) set on them will not be announced by assistive technologies. You should still make sure that any new icon you set visually makes sense for its intended purpose.

Let's check in again on how the example is rendering. The updated state after the last three sections is as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Customizable_select)

## Animating the picker using popover states

The customizable `<select>` element's select `button` and drop-down picker are automatically given an invoker/popover relationship, as described in [Using the Popover API](../web-api/Web-API-Popover_API-Using--289f850fee.md). There are many advantages that this brings to `<select>` elements; our example takes advantage of the ability to animate between popover hidden and showing states using transitions. The [:open](../web-css/Web-CSS-Reference-Selectors--open--2f985f79c4.md) pseudo-class represents select elements in an open state.

The technique is covered quickly in this section — read [Animating popovers](../web-api/Web-API-Popover_API-Using--289f850fee.md) for a more detailed description.

First of all, the picker is selected using `::picker(select)`, and given an [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity) value of `0` and a `transition` value of `all 0.4s allow-discrete`. This causes all properties that change value when the popover state changes from hidden to showing to animate.

```css live-sample___full-render
::picker(select) {
  opacity: 0;
  transition: all 0.4s allow-discrete;
}
```

The list of transitioned properties features `opacity`, however it also includes two discrete properties whose values are set by the browser default styles:

- [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display)
  - : The `display` values changes from `none` to `block` when the popover changes state from hidden to shown. This needs to be animated to ensure that other transitions are visible.
- [overlay](../web-css/Web-CSS-Reference-Properties-overlay--fddcab66ec.md)
  - : The `overlay` value changes from `none` to `auto` when the popover changes state from hidden to shown, to promote it to the top layer, then back again when it is hidden to remove it. This needs to be animated to ensure the removal of the popover from the top layer is deferred until the transition completes, ensuring the transition is visible.

> [!NOTE]
> The [`allow-discrete`](../web-css/Web-CSS-Reference-Properties-transition-behavior--9d63e930b9.md) value is needed to enable discrete property animations.

Next, the picker is selected in the showing state using `:open::picker(select)` and given an `opacity` value to `1` — this is the end state of the transition:

```css live-sample___full-render
:open::picker(select) {
  opacity: 1;
}
```

Finally, because the picker is being transitioned while it is moving from `display: none` to a `display` value that makes it visible, the transition's starting state has to be specified inside a [@starting-style](../web-css/Web-CSS-Reference-At-rules--starting-style--09664ab03a.md) block:

```css live-sample___full-render
@starting-style {
  :open::picker(select) {
    opacity: 0;
  }
}
```

These rules work together to make the picker smoothly fade in and fade out when the `<select>` is opened and closed.

## Positioning the picker using anchor positioning

A customizable `<select>` element's select button and drop-down picker have an implicit anchor reference, and the picker is automatically associated with the select button via [CSS anchor positioning](../web-css/Web-CSS-Guides-Anchor_positioning--91b2a2291b.md). This means that an explicit association does not need to be made using the [anchor-name](../web-css/Web-CSS-Reference-Properties-anchor-name--195dfaa3b3.md) and [position-anchor](../web-css/Web-CSS-Reference-Properties-position-anchor--89b7aaeb70.md) properties.

In addition, the [browser's default styles provide a default position](../web-css/Web-CSS-Reference-Selectors--picker--632a8466e4.md), which you can customize as explained in [Positioning elements relative to their anchor](../web-css/Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md).

In our demo, the position of the picker is set relative to its anchor by using the [anchor()](../web-css/Web-CSS-Reference-Values-anchor--2ea48a8528.md) function inside its [top](../web-css/Web-CSS-Reference-Properties-top--7c0d87a01f.md) and [left](../web-css/Web-CSS-Reference-Properties-left--07d3f9e195.md) property values:

```css live-sample___full-render
::picker(select) {
  top: calc(anchor(bottom) + 1px);
  left: anchor(10%);
}
```

This results in the top edge of the picker always being positioned 1 pixel down from the bottom edge of the select button, and the left edge of the picker always being positioned `10%` of the select button's width across from its left edge.

> [!NOTE]
> If you want to remove the implicit anchor reference to stop the picker from being anchored to the `<select>` element, you can do so by setting the `position-anchor` property of the picker to an anchor name that doesn't exist in the current document, such as `--not-an-anchor-name`. See also [removing an anchor association](../web-css/Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md).

## Main example final result

After the last two sections, the final updated state of our `<select>` is rendered like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Customizable_select)

## Styling optgroup elements

The default styling of [optgroup](../web-html/Web-HTML-Reference-Elements-optgroup--e7688841d8.md) elements in customizable selects is the same as in classic `<select>` elements — bolded and indented less than the contained options. In customizable selects, however, option groups behave just like any other block-level container, and can be styled as such. In addition, the [legend](../web-html/Web-HTML-Reference-Elements-legend--d0798a6b1c.md) element is allowed as a child of `<optgroup>`, to provide a label that is easy to target and style. This replaces any text set in the `<optgroup>` element's `label` attribute, and it has the same semantics.

Let's look at a basic example. Our HTML looks like this:

```html live-sample___optgroup-example
<label for="animal-select">Select animal:</label><br />
<select id="animal-select">
  <optgroup>
    <legend>Domestic</legend>
    <option value="cat">Cat</option>
    <option value="dog">Dog</option>
    <option value="guinea">Guinea pig</option>
  </optgroup>
  <optgroup>
    <legend>Farm</legend>
    <option value="chicken">Chicken</option>
    <option value="cow">Cow</option>
    <option value="pig">Pig</option>
  </optgroup>
</select>
```

We start our CSS by styling the `<optgroup>` elements themselves. These are mostly rudimentary styles to make the optgroup elements look like containers for their descendant `<option>` elements. We've given them some [margin-top](../web-css/Web-CSS-Reference-Properties-margin-top--3d98887bd5.md) to put some space between each optgroup, and between the top optgroup and the select button.

```css hidden live-sample___optgroup-example
* {
  box-sizing: border-box;
}

html {
  font-family: "Arial", sans-serif;
}

select,
::picker(select) {
  appearance: base-select;
  width: 200px;
}

select {
  border: 2px solid #dddddd;
  background: #eeeeee;
  padding: 10px;
}

::picker(select) {
  border: none;
}
```

```css live-sample___optgroup-example
optgroup {
  border: 2px solid #dddddd;
  border-radius: 8px;
  background: #eeeeee;
  padding: 10px 0 0 0;
  margin-top: 5px;
}
```

Next, we style the `<legend>` elements, aligning the text to the center and including some margin to separate them from the options.

```css live-sample___optgroup-example
optgroup legend {
  text-align: center;
  margin-bottom: 10px;
}
```

Finally, we style the `<option>` elements, providing a [background](../web-css/Web-CSS-Reference-Properties-background--4ffa7cb394.md) color and some [padding](../web-css/Web-CSS-Reference-Properties-padding--304cfc6ba6.md) and styling the bottom [border-radius](../web-css/Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) of the last `<option>` in each case to make it fit in with the rounded corners of the parent `<optgroup>`. We also implement zebra-striping by giving the odd-numbered `<option>` elements a different background color, and provide a distinct option hover and focus state.

```css live-sample___optgroup-example
option {
  background: #eeeeee;
  padding: 10px;
}

option:last-of-type {
  border-radius: 0 0 8px 8px;
}

option:nth-of-type(odd) {
  background: white;
}

option:hover,
option:focus {
  background: plum;
}
```

We've hidden the rest of the styles for brevity.

The example renders like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Customizable_select)

```css hidden live-sample___plain-render live-sample___second-render live-sample___third-render live-sample___fourth-render live-sample___full-render live-sample___optgroup-example
@supports not (appearance: base-select) {
  body::before {
    content: "Your browser does not support `appearance: base-select`.";
    color: black;
    background-color: wheat;
    position: fixed;
    left: 0;
    right: 0;
    top: 40%;
    text-align: center;
    padding: 1rem 0;
    z-index: 1;
  }
}
```

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Customizable_select)

## Next up

In the next article of this module, we will show you how to style [Customizable select listboxes](Learn_web_development-Extensions-Forms-Customizable_select_listbo--8bc5900bf5.md).

## See also

- [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md), [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md), [optgroup](../web-html/Web-HTML-Reference-Elements-optgroup--e7688841d8.md), [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md), [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md), [selectedcontent](../web-html/Web-HTML-Reference-Elements-selectedcontent--a2fcf6420d.md)
- [appearance](../web-css/Web-CSS-Reference-Properties-appearance--57c927fd1b.md)
- [::picker(select)](../web-css/Web-CSS-Reference-Selectors--picker--632a8466e4.md), [::picker-icon](../web-css/Web-CSS-Reference-Selectors--picker-icon--64747071f7.md), [::checkmark](../web-css/Web-CSS-Reference-Selectors--checkmark--484255a519.md)
- [:open](../web-css/Web-CSS-Reference-Selectors--open--2f985f79c4.md), [:checked](../web-css/Web-CSS-Reference-Selectors--checked--8db3775ace.md)

[MDN PreviousMenuNext — Learn_web_development/Extensions/Forms/Advanced_form_styling](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Customizable_select)
