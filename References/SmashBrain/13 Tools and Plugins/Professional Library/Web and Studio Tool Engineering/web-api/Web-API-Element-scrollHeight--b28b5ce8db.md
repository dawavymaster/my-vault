---
title: 'MDN — Element: scrollHeight property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/scrollHeight
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e6010507d131e79cf7695d079bb8af33d802f0824397cfc4933bb2f3f2e0f4ff
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 360
---

# MDN — Element: scrollHeight property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Determining the dimensions of elements](Web-API-CSS_Object_Model-Determining_the_dimensions_of_elements--69a95d5336.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: getBoundingClientRect() method](Web-API-Element-getBoundingClientRect--9a9c63429b.md) · [Element: scrollLeft property](Web-API-Element-scrollLeft--90816433f1.md) · [Element: scrollTo() method](Web-API-Element-scrollTo--1ed48dd90c.md) · [Element: scrollTop property](Web-API-Element-scrollTop--36fc8b47d3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/scrollHeight) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/scrollheight/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/scrollheight/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Element.scrollHeight`

## Reference text

The **`scrollHeight`** read-only property of the [Element](Web-API-Element--269bf6482f.md) interface is a measurement of the height of an element's content, including content not visible on the screen due to overflow.

[Source image: The user's viewport is an element with four regions labeled padding-top, border-top, border-bottom, padding-bottom. The scroll height goes from the container's padding top to the end of the padding bottom, well beyond the top and bottom of the viewport.](https://developer.mozilla.org/en-US/docs/Web/API/Element/scrollHeight/scrollheight.png)

The `scrollHeight` value is equal to the minimum height the element would require in order to fit all the content in the viewport without using a vertical scrollbar. The height is measured in the same way as [clientHeight](https://developer.mozilla.org/en-US/docs/Web/API/Element/clientHeight): it includes the element's padding, but not its border, margin or horizontal scrollbar (if present). It can also include the height of pseudo-elements such as [::before](../web-css/Web-CSS-Reference-Selectors--before--6ca277e890.md) or [::after](../web-css/Web-CSS-Reference-Selectors--after--632edf527e.md). If the element's content can fit without a need for vertical scrollbar, its `scrollHeight` is equal to [clientHeight](https://developer.mozilla.org/en-US/docs/Web/API/Element/clientHeight).

## Value

An integer.

## Problems and solutions

### Determine if an element has been totally scrolled

`scrollTop` is a non-rounded number, while `scrollHeight` and `clientHeight` are rounded — so the only way to determine if the scroll area is scrolled to the bottom is by seeing if the scroll amount is close enough to some threshold (in this example `1`):

```js
Math.abs(element.scrollHeight - element.clientHeight - element.scrollTop) <= 1;
```

The following will _not_ work all the time because `scrollTop` can contain decimals:

```js
element.scrollHeight - Math.abs(element.scrollTop) === element.clientHeight;
```

### Determine if the content of an element is overflowing

This function returns a boolean value indicating if the content of an element is overflowing its bounds:

```js
function isOverflowing(element) {
  return element.scrollHeight > element.clientHeight;
}
```

Then, you may want to check if it's scrollable in this case:

```js
function isScrollable(element) {
  return (
    isOverflowing(element) &&
    ["scroll", "auto"].includes(window.getComputedStyle(element).overflowY)
  );
}
```

## Examples

### Checking that the user has read a text

Associated with the [scroll](Web-API-Element-scroll_event--e0fdf572f6.md) event, this equivalence can be useful to determine whether a user has read a text or not (see also the [element.scrollTop](Web-API-Element-scrollTop--36fc8b47d3.md) and [element.clientHeight](https://developer.mozilla.org/en-US/docs/Web/API/element/clientHeight) properties).

The checkbox in the demo below is disabled, and so cannot be checked to show agreement until the content of the paragraph has been scrolled through. Once checked, the "Next" button can be clicked to continue.

#### HTML

```html
<p id="info">Read all text to agree</p>
<div id="very-important-read">
  <p>
    Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod
    tempor incididunt ut labore et dolore magna aliqua. Feugiat sed lectus
    vestibulum mattis. Id consectetur purus ut faucibus pulvinar elementum
    integer enim neque. Metus vulputate eu scelerisque felis imperdiet. Massa
    massa ultricies mi quis hendrerit dolor magna eget est. Rhoncus aenean vel
    elit scelerisque mauris pellentesque. Volutpat est velit egestas dui id
    ornare arcu. Id cursus metus aliquam eleifend mi in. Condimentum lacinia
    quis vel eros donec ac. Feugiat pretium nibh ipsum consequat nisl vel
    pretium lectus.
  </p>
  <p>
    Sit amet volutpat consequat mauris nunc congue nisi vitae. Viverra accumsan
    in nisl nisi scelerisque. Enim ut tellus elementum sagittis vitae. Dolor sed
    viverra ipsum nunc aliquet bibendum enim facilisis. Nisi scelerisque eu
    ultrices vitae. Sem fringilla ut morbi tincidunt augue interdum velit.
    Senectus et netus et malesuada fames ac turpis egestas. Nunc non blandit
    massa enim nec. At augue eget arcu dictum varius duis at. Dictumst quisque
    sagittis purus sit amet. Ut eu sem integer vitae justo. Mollis aliquam ut
    porttitor leo a diam sollicitudin. Mollis nunc sed id semper risus in. Eu
    volutpat odio facilisis mauris sit. Augue interdum velit euismod in
    pellentesque massa placerat duis. Aliquam faucibus purus in massa tempor nec
    feugiat. Nisl rhoncus mattis rhoncus urna neque viverra justo. Leo duis ut
    diam quam nulla. Ultrices dui sapien eget mi proin sed libero enim.
  </p>
  <p>
    Cras adipiscing enim eu turpis egestas. Est ultricies integer quis auctor
    elit. Tempor id eu nisl nunc mi ipsum. Non nisi est sit amet facilisis. Nisl
    suscipit adipiscing bibendum est ultricies integer quis. Habitant morbi
    tristique senectus et netus et malesuada. Etiam erat velit scelerisque in
    dictum non consectetur a erat. Diam sollicitudin tempor id eu nisl. Aenean
    vel elit scelerisque mauris pellentesque pulvinar pellentesque habitant. A
    pellentesque sit amet porttitor. Viverra aliquet eget sit amet tellus cras.
    Eu ultrices vitae auctor eu.
  </p>
  <p>
    Fames ac turpis egestas sed tempus. Id donec ultrices tincidunt arcu non
    sodales. Congue mauris rhoncus aenean vel elit scelerisque mauris
    pellentesque. Velit scelerisque in dictum non consectetur a erat nam. Auctor
    elit sed vulputate mi sit amet mauris commodo. Mauris ultrices eros in
    cursus turpis massa tincidunt. Dui sapien eget mi proin sed libero enim sed
    faucibus. Ipsum dolor sit amet consectetur adipiscing elit pellentesque
    habitant. Amet massa vitae tortor condimentum. Feugiat nisl pretium fusce id
    velit. Malesuada proin libero nunc consequat interdum varius sit. Quam nulla
    porttitor massa id neque aliquam vestibulum morbi blandit. Gravida arcu ac
    tortor dignissim convallis aenean et tortor at. Dapibus ultrices in iaculis
    nunc sed. Fermentum et sollicitudin ac orci phasellus egestas tellus. Proin
    libero nunc consequat interdum varius sit amet mattis. Sed viverra ipsum
    nunc aliquet bibendum.
  </p>
</div>
<p>
  <input type="checkbox" id="agree" name="accept" disabled />
  <label for="agree">I agree</label>
  <input type="button" id="next-step" value="Next" disabled />
</p>
```

#### CSS

```css
#info {
  margin: 5px;
  display: inline-block;
  font-style: italic;
}

#very-important-read {
  height: 130px;
  padding: 5px;
  border: 2px solid #00b4c5;
  border-radius: 5px;
  overflow: scroll;
}
```

#### JavaScript

```js
const info = document.getElementById("info");
const toAgree = document.getElementById("agree");
const toNextStep = document.getElementById("next-step");
const veryImportantRead = document.getElementById("very-important-read");

// Check if user has scrolled the element to the bottom
function isRead(element) {
  return (
    Math.abs(element.scrollHeight - element.clientHeight - element.scrollTop) <=
    1
  );
}

function checkScrollToBottom(element) {
  if (isRead(element)) {
    info.innerText = "You have read all text. Agree to continue.";
    toAgree.disabled = false;
  }
}

toAgree.addEventListener("change", (e) => {
  toNextStep.disabled = !e.target.checked;
});

veryImportantRead.addEventListener("scroll", () => {
  checkScrollToBottom(veryImportantRead);
});

toNextStep.addEventListener("click", () => {
  if (toAgree.checked) {
    toNextStep.value = "Done!";
  }
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/scrollHeight)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/scrollHeight)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/scrollHeight)

## See also

- [Determining the dimensions of elements](Web-API-CSS_Object_Model-Determining_the_dimensions_of_elements--69a95d5336.md)
- [HTMLElement.offsetHeight](Web-API-HTMLElement-offsetHeight--703207bce1.md)
- [Element.clientHeight](https://developer.mozilla.org/en-US/docs/Web/API/Element/clientHeight)
- [Element.scrollWidth](Web-API-Element-scrollWidth--f423a006c0.md)
- [Element.scrollLeft](Web-API-Element-scrollLeft--90816433f1.md)
- [Element.scrollTop](Web-API-Element-scrollTop--36fc8b47d3.md)
- [Element.getBoundingClientRect()](Web-API-Element-getBoundingClientRect--9a9c63429b.md)
- [Element.scrollTo()](Web-API-Element-scrollTo--1ed48dd90c.md)
