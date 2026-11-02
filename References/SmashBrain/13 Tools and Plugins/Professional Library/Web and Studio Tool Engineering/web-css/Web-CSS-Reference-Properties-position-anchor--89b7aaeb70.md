---
title: MDN — `position-anchor` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-anchor
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a024d79d3c36736b2f6fe11b57f9087458c7c1d19effb96e8e950bd8b47f1910
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1128
---

# MDN — `position-anchor` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement: change event](../web-api/Web-API-HTMLElement-change_event--3e16bb6ca6.md) · [Using the Popover API](../web-api/Web-API-Popover_API-Using--289f850fee.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) · [Using CSS anchor positioning](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) · [Using CSS containment](Web-CSS-Guides-Containment-Using--8bc61fe8bf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-anchor) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/position-anchor/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/position-anchor/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.position-anchor`

## Reference text

The **`position-anchor`** [CSS](Web-CSS--2f6ea8623d.md) property specifies the default **anchor element** for a positioned element.
This default is used by [position-area](Web-CSS-Reference-Properties-position-area--7fb5a4269b.md) and [position-try](Web-CSS-Reference-Properties-position-try--c4693cbf03.md), and by anchor functions ([anchor()](Web-CSS-Reference-Values-anchor--2ea48a8528.md) and [anchor-size()](Web-CSS-Reference-Values-anchor-size--f8d37e872b.md)) when no `<anchor-name>` argument is provided to those functions.

## Syntax

```css
/* Single values */
position-anchor: normal;
position-anchor: auto;
position-anchor: none;
position-anchor: --anchor-name;
position-anchor: match-parent;

/* Global values */
position-anchor: inherit;
position-anchor: initial;
position-anchor: revert;
position-anchor: revert-layer;
position-anchor: unset;
```

### Values

- `normal`
  - : If [position-area](Web-CSS-Reference-Properties-position-area--7fb5a4269b.md) is `none`, it behaves as `none`. Otherwise it behaves as `auto`.

- `auto`
  - : Associates a positioned element with its implicit anchor element, if it has one — for example as set by the non-standard HTML [`anchor`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/anchor) attribute.

- `none`
  - : The positioned element is not associated with an anchor element.

- [dashed-ident](Web-CSS-Reference-Values-dashed-ident--2392119925.md)
  - : The name of the anchor element to associate the positioned element with, as listed in the anchor element's [anchor-name](Web-CSS-Reference-Properties-anchor-name--195dfaa3b3.md) property. This is known as the **default anchor specifier**.

- `match-parent`
  - : Uses the same default anchor element as the parent element, or the originating element if this is a [pseudo-element](https://developer.mozilla.org/en-US/docs/Glossary/Pseudo-element), provided that would be an acceptable anchor element (that is [part of the tree](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md)). Otherwise, it has no default anchor element.

## Description

This property is only relevant to "positioned" elements — elements and pseudo-elements that have a [position](Web-CSS-Reference-Properties-position--eb23718820.md) of `absolute` or `fixed` set.

To position an element relative to an anchor element, the positioned element requires three features: an association, a position, and a location. The `position-anchor` and [anchor-name](Web-CSS-Reference-Properties-anchor-name--195dfaa3b3.md) properties provide an explicit association.

The anchor element accepts one or more `<dashed-ident>` anchor names set on it via the `anchor-name` property. When one of those names is then set as the value of the positioned element's `position-anchor` property, the two elements are associated.

If there are multiple anchor elements with the anchor name listed in the `position-anchor` property, the positioned element will be associated with the last anchor element in the source order with that anchor name.

To cancel a previously-made association between an anchor-positioned element and an anchor, you can set the anchor-positioned element's `position-anchor` value to `none`.

To tether a positioned element to its anchor, it must be placed relative to an anchor element using an anchor positioning feature, such as the [anchor()](Web-CSS-Reference-Values-anchor--2ea48a8528.md) function (set as a value on [inset properties](https://developer.mozilla.org/en-US/docs/Glossary/inset%20properties)) or the [position-area](Web-CSS-Reference-Properties-position-area--7fb5a4269b.md) property.

When positioning elements relative to [implicit anchors](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) using `anchor()`, set `position-anchor: auto` on the anchor-positioned element to opt in to the implicit association. See [Popover anchor positioning](../web-api/Web-API-Popover_API-Using--289f850fee.md) for more information.

If the associated anchor is hidden, for example with [display: none](https://developer.mozilla.org/en-US/docs/Web/CSS/display) or [visibility: hidden](Web-CSS-Reference-Properties-visibility--1a31c14c53.md), or if it is part of the [skipped contents](Web-CSS-Guides-Containment-Using--8bc61fe8bf.md) of another element due to it having [content-visibility: hidden](Web-CSS-Reference-Properties-content-visibility--14e369d9af.md) set on it, the anchor positioned element will not be displayed.

The `position-anchor` property is supported on all elements that are positioned, including [pseudo-elements](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) like [::before](Web-CSS-Reference-Selectors--before--6ca277e890.md) and [::after](Web-CSS-Reference-Selectors--after--632edf527e.md). Pseudo elements are implicitly anchored to the same element as the pseudo-element's originating element, unless otherwise specified.

For more information on anchor features and usage, see the [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) module and the [Using CSS anchor positioning](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) guide.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-anchor)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-anchor)

## Examples

See the `anchor-name` documentation for [basic usage](Web-CSS-Reference-Properties-anchor-name--195dfaa3b3.md) and additional [`position-anchor` examples](Web-CSS-Reference-Properties-anchor-name--195dfaa3b3.md).

### Multiple positioned elements and anchors

In this example, you can move multiple positioned elements around, associating them with different anchors. This example demonstrates how an anchor can be associated with multiple positioned elements, but an anchor-positioned element can only be associated with a single anchor at a time, the anchor defined by the `anchor-position` property.

#### HTML

We have four anchors and two positioned elements, distinguished with different `id` values. The positioned elements contain [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) boxes that allow you to choose which anchor you want to associate them with.

```html
<div id="anchor-container">
  <div class="anchor" id="anchor1">⚓︎</div>
  <div class="anchor" id="anchor2">⚓︎</div>
  <div class="anchor" id="anchor3">⚓︎</div>
  <div class="anchor" id="anchor4">⚓︎</div>
</div>

<div class="infobox" id="infobox1">
  <form>
    <label for="anchor1-anchor-select">Place infobox on:</label>
    <select id="anchor1-anchor-select">
      <option value="1">Anchor 1</option>
      <option value="2">Anchor 2</option>
      <option value="3">Anchor 3</option>
      <option value="4">Anchor 4</option>
    </select>
  </form>
</div>

<div class="infobox" id="infobox2">
  <form>
    <label for="anchor2-anchor-select">Place infobox on:</label>
    <select id="anchor2-anchor-select">
      <option value="1">Anchor 1</option>
      <option value="2">Anchor 2</option>
      <option value="3">Anchor 3</option>
      <option value="4">Anchor 4</option>
    </select>
  </form>
</div>
```

#### CSS

We declare the first `anchor` `<div>` as an anchor using the `anchor-name` property, which is given two comma-separated anchor names, one for each positioned element. This is the initial state of the demo — both positioned elements will be tethered to the first anchor.

```css hidden
body {
  height: 100vh;
}

#anchor-container {
  display: grid;
  height: 100%;
  grid-template-columns: 1fr 1fr;
  grid-auto-rows: 1fr 1fr;
  justify-items: center;
  align-items: center;
}

.anchor {
  font-size: 1.8rem;
  color: white;
  text-shadow: 1px 1px 1px black;
  background-color: hsl(240 100% 75%);
  width: fit-content;
  border-radius: 10px;
  border: 1px solid black;
  padding: 3px;
}
```

```css
#anchor1 {
  anchor-name: --my-anchor1, --my-anchor2;
}
```

Each of the positioned elements is given a `position-anchor` property with a value matching one of the two anchor names. The positioned elements are then given anchor-relative positioning information using a combination of inset, alignment, and margin properties.

```css hidden
.infobox {
  color: darkblue;
  background-color: azure;
  border: 1px solid #dddddd;
  padding: 10px;
  border-radius: 10px;
  font-size: 1rem;
  width: 120px;
}
```

```css
#infobox1 {
  position-anchor: --my-anchor1;
  position: fixed;
  left: anchor(right);
  align-self: anchor-center;
  margin-left: 10px;
}

#infobox2 {
  position-anchor: --my-anchor2;
  position: fixed;
  bottom: anchor(top);
  justify-self: anchor-center;
  margin-bottom: 15px;
}
```

#### JavaScript

We dynamically change which anchor elements the `anchor-name` values are set on in response to different anchors being selected in the positioned elements' `<select>` menus. The key functionality here is the [`change`](../web-api/Web-API-HTMLElement-change_event--3e16bb6ca6.md) event handler, `updateAnchorNames()`. It sets both anchor names on one anchor, if the anchors chosen in the two `<select>` menus are the same. Otherwise, it sets a single anchor name on two separate anchors as appropriate.

```js
// Get references to the two select menus
const select1 = document.querySelector("#anchor1-anchor-select");
const select2 = document.querySelector("#anchor2-anchor-select");
// Store references to all the anchors in a NodeList (array-like)
const anchors = document.querySelectorAll("#anchor-container > div");

// Set the same change event handler on both select menus
select1.addEventListener("change", updateAnchorNames);
select2.addEventListener("change", updateAnchorNames);

function updateAnchorNames() {
  // Remove all anchor names from all anchors
  for (const anchor of anchors) {
    anchor.style.anchorName = "none";
  }

  // convert the select menu values to numbers, and remove one to
  // make them match the selected anchors' index positions in the NodeList
  const value1 = Number(select1.value) - 1;
  const value2 = Number(select2.value) - 1;

  if (value1 === value2) {
    // If the chosen anchors are both the same, set both anchor
    // names on the same anchor
    anchors[value1].style.anchorName = "--my-anchor1, --my-anchor2";
  } else {
    // If they are not the same, set the anchor names separately
    // on each selected anchor
    anchors[value1].style.anchorName = "--my-anchor1";
    anchors[value2].style.anchorName = "--my-anchor2";
  }
}
```

#### Result

Select different values from the drop-down menus to change the anchors that the elements are positioned relative to.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-anchor)

### Using a slider thumb as an anchor

In this example, an [output](../web-html/Web-HTML-Reference-Elements-output--98bf6df187.md) is positioned relative to an anchor that is the thumb of a range slider.

#### HTML

We include an [`<input type="range">`](../web-html/Web-HTML-Reference-Elements-input-range--60f4d792b3.md) element and an [output](../web-html/Web-HTML-Reference-Elements-output--98bf6df187.md) element to display the value of the range. The value displayed in the `<output>` element is updated via JavaScript as the slider value changes.

```html
<label for="slider">Change the value:</label>
<input type="range" min="0" max="100" value="25" id="slider" />
<output>25</output>
```

#### CSS

We give the thumb, represented by the [::-webkit-slider-thumb](https://developer.mozilla.org/en-US/docs/Web/CSS/::-webkit-slider-thumb) and [::-moz-range-thumb](https://developer.mozilla.org/en-US/docs/Web/CSS/::-moz-range-thumb) pseudo-elements, an anchor name of `--thumb`. We then set that name as the value of the `<output>` element's `position-anchor` property, and give it a [position](Web-CSS-Reference-Properties-position--eb23718820.md) value of `fixed`. These steps associated the `<output>` with the thumb.

Finally, we use [left](Web-CSS-Reference-Properties-left--07d3f9e195.md) and [top](Web-CSS-Reference-Properties-top--7c0d87a01f.md) properties with [anchor()](Web-CSS-Reference-Values-anchor--2ea48a8528.md) values to position the `<output>` relative to the thumb.

```css hidden
body {
  display: grid;
  place-items: center;
  height: 100vh;
  font-size: 1.4rem;
  font-family: sans-serif;
}
input {
  width: 33vw;
}
output {
  background: cyan;
  border: 2px solid darkblue;
  padding: 3px 6px;
  border-radius: 10px;
  font-size: 1.2rem;
}
```

```css
input::-webkit-slider-thumb {
  anchor-name: --thumb;
}

input::-moz-range-thumb {
  anchor-name: --thumb;
}

output {
  position-anchor: --thumb;
  position: absolute;
  left: anchor(right);
  bottom: anchor(top);
}
```

#### JavaScript

We include an event listener that updates the content of the `<output>` element when the value of the `<input>` changes:

```js
const input = document.querySelector("input");
const output = document.querySelector("output");

input.addEventListener("input", (event) => {
  output.innerText = `${input.value}`;
});
```

#### Results

The output is anchored to the thumb. Change the value and the output will remain above and to the right of the thumb, no matter where it is along the slider.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-anchor)

> [!NOTE]
> The anchor positioning CSS for this demo currently doesn't work in Firefox. The slider's thumb can be targeted via the [::-moz-range-thumb](https://developer.mozilla.org/en-US/docs/Web/CSS/::-moz-range-thumb) pseudo-element in Firefox, but it is currently not available as an anchor (see [Firefox bug 1993699](https://bugzil.la/1993699)).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-anchor)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/position-anchor)

## See also

- [anchor-name](Web-CSS-Reference-Properties-anchor-name--195dfaa3b3.md)
- [anchor-scope](Web-CSS-Reference-Properties-anchor-scope--94aec51262.md)
- HTML [`anchor`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/anchor) attribute
- [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) module
- [Using CSS anchor positioning](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) guide
