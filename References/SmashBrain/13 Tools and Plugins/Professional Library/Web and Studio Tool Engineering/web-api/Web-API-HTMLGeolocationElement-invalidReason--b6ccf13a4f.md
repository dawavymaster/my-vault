---
title: 'MDN — HTMLGeolocationElement: invalidReason property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/invalidReason
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: daa137677206750ca8fb8b4cbaadd52b322c01c42fa227e2a580d4bf8c6c8f7a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 778
upstream_status:
- experimental
---

# MDN — HTMLGeolocationElement: invalidReason property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLGeolocationElement](Web-API-HTMLGeolocationElement--a16687beef.md) · [HTMLGeolocationElement: validationstatuschange event](Web-API-HTMLGeolocationElement-validationstatuschange_event--babdda2b85.md) · [Color contrast](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable-Color_con--47d06bfbd1.md) · [`position` CSS property](../web-css/Web-CSS-Reference-Properties-position--eb23718820.md) · [`z-index` CSS property](../web-css/Web-CSS-Reference-Properties-z-index--251e9b18fb.md) · [`<div>` HTML content division element](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/invalidReason) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlgeolocationelement/invalidreason/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlgeolocationelement/invalidreason/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLGeolocationElement.invalidReason`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/invalidReason)

The **`invalidReason`** read-only property of the [HTMLGeolocationElement](Web-API-HTMLGeolocationElement--a16687beef.md) interface returns an enumerated value representing the reason why the associated [geolocation](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md) element is invalid (blocked), if that is the case.

When a [blocker](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md) is active on a `<geolocation>` element, it is invalid: This means that it is prevented from functioning, either temporarily or permanently, depending on the reason.

You can query the [HTMLGeolocationElement.isValid](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/isValid) property to check whether the `<geolocation>` element is valid or not.

## Value

The empty string (`""`) if the element does not have an active blocker, or one of the following values (in priority order):

- `illegal_subframe`
  - : The `<geolocation>` element is nested inside a [fencedframe](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/fencedframe) element.

    Permanent blocker.

- `unsuccessful_registration`
  - : More than three `<geolocation>` elements have been inserted into the same document.

    Temporary blocker.

- `recently_attached`
  - : The `<geolocation>` element has only recently been attached to the DOM.

    Expiring blocker.

- `intersection_changed`
  - : The `<geolocation>` element is being moved.

    Expiring blocker.

- `intersection_out_of_viewport_or_clipped`
  - : The `<geolocation>` element is rendered outside or partially inside the viewport.

    Temporary blocker.

- `intersection_occluded_or_distorted`
  - : The `<geolocation>` element is rendered completely inside the viewport, but it is obscured in some way, for example rendered behind other content.

    Temporary blocker.

- `style_invalid`
  - : The `<geolocation>` element has some restricted styles applied to it (see [Styling restrictions](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md)).

    Temporary blocker.

These invalid reasons are listed in priority order, from highest to lowest.
If multiple blockers are active, the `invalidReason` value returned will be the value representing the highest-priority active blocker.

Also note that the descriptions above include a "blocker type" for each invalid reason, which is one of the following:

- Permanent
  - : The `<geolocation>` element is permanently invalid until the developer updates the code to stop the blocker occurring.
- Temporary
  - : The `<geolocation>` element is invalid until the blocking condition no longer occurs. After that, the temporary blocker will turn into an expiring blocker.
- Expiring
  - : The `<geolocation>` element is invalid for a short period of time, after which it becomes valid again.

## Examples

### Basic usage

```html
<geolocation></geolocation>
```

```js
const geo = document.querySelector("geolocation");
console.log(geo.invalidReason);
// "", provided the `<geolocation>` element is not blocked in some way
```

### Exploring invalid reasons

In this example, we provide a form control to apply different styles to a `<geolocation>` element that make it invalid. When each set of styles is applied, we report the `invalidReason` provided by the browser.

#### HTML

We start by including a `<geolocation>` element and a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element that we will later allow to be rendered on top of the `<geolocation>` element.

```html
<geolocation>
  Your browser doesn't support the <code>&lt;geolocation&gt;</code> element.
</geolocation>
<div id="cover">Cover element</div>
```

Next, we provide a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element that we will print the `invalidReason` generated by each set of styles.

```html
<p id="reason"></p>
```

Finally, we provide a [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element to enable the user to choose different styling effects that invalidate the `<geolocation>` element.

```html
<form>
  <label for="invalidate"
    >Choose a way to invalidate the
    <code>&lt;geolocation&gt;</code> element:</label
  >
  <select id="invalidate">
    <option value="">None</option>
    <option value="move-behind">Move behind element</option>
    <option value="move-out">Move outside viewport</option>
    <option value="bad-contrast">Bad contrast</option>
  </select>
</form>
```

#### CSS

In our styles, we start off by giving the `<geolocation>` element a [position](../web-css/Web-CSS-Reference-Properties-position--eb23718820.md) value of `relative` so that it can be positioned, and a [z-index](../web-css/Web-CSS-Reference-Properties-z-index--251e9b18fb.md) value of `1`.

```css hidden
* {
  box-sizing: border-box;
}

html {
  font-family: sans-serif;
}

body {
  margin-left: 50px;
}

geolocation {
  font-size: small;
}

#cover {
  width: 200px;
  height: 50px;
  color: white;
  background-color: darkblue;
  padding: 10px;
}
```

```css
geolocation {
  position: relative;
  z-index: 1;
}
```

Next, we style our `#cover` `<div>` with `position: absolute` and use [inset properties](https://developer.mozilla.org/en-US/docs/Glossary/inset%20properties) to place it to the right of the `<geolocation>` element. We also give it a `z-index` value of `2` so that, if our `<div>` is placed in the same area as the `<geolocation>` element, the `<div>` will be placed on top.

```css
#cover {
  position: absolute;
  top: 72px;
  left: 250px;
  z-index: 2;
}
```

Now we define three class styles that will be applied to the `<geolocation>` element when the different `<select>` choices are selected by the user. `.move-behind` moves it behind the `#cover` `<div>`, `.move-out` moves it off-screen, and `.bad-contrast` gives it a bad [color contrast](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable-Color_con--47d06bfbd1.md). All three of these styles cause the `<geolocation>` element to become invalid.

```css
.move-behind {
  left: 150px;
}

.move-out {
  right: 250px;
}

.bad-contrast {
  background-color: red;
  color: orange;
}
```

#### JavaScript

In our script, we begin by grabbing references to the `<geolocation>`, `<div>`, `<p>`, and `<select>` elements.

```js
const geo = document.querySelector("geolocation");
const coverElem = document.querySelector("#cover");
const reasonElem = document.querySelector("#reason");
const selectElem = document.querySelector("select");
```

Next, we add an `input` event listener to the `<select>` element. When a new select value is chosen, we set a `class` attribute on the `<geolocation>` element equal to the chosen select value, which applies one of the invalidating class styles. After a 4-second timeout, we set the `class` back to `""`, to return the `<geolocation>` element back to its valid state.

```js
selectElem.addEventListener("input", () => {
  geo.className = selectElem.value;
  setTimeout(() => {
    geo.className = "";
  }, 4000);
});
```

Finally, we include code to report the validation status changes that occur when different select values are chosen. We start by setting the `<p>` text content to include the `invalidReason` active when the page first loads. We then add a [validationstatuschange](Web-API-HTMLGeolocationElement-validationstatuschange_event--babdda2b85.md) event listener to the `<geolocation>` element. Whenever the validation status changes, we check whether the `<geolocation>` element is valid using [HTMLGeolocationElement.isValid](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/isValid), and if so, print a message confirming this to the `<p>` element text content. If the `<geolocation>` element is invalid, we print the `invalidReason` to the `<p>` element text content.

```js
reasonElem.textContent = `Invalid reason: ${geo.invalidReason}`;

geo.addEventListener("validationstatuschange", () => {
  if (geo.isValid) {
    reasonElem.textContent = `<geolocation> is valid`;
  } else {
    reasonElem.textContent = `Invalid reason: ${geo.invalidReason}`;
  }
});
```

#### Result

See this code [running live](https://mdn.github.io/dom-examples/geolocation-element/exploring-invalid-reasons/) (also see the full [source code](https://github.com/mdn/dom-examples/tree/main/geolocation-element/exploring-invalid-reasons)). Try choosing the different invalidation options to see which invalidation reasons are reported in each case.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/invalidReason)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/invalidReason)

## See also

- [geolocation](../web-html/Web-HTML-Reference-Elements-geolocation--a92f0f24ff.md) element
