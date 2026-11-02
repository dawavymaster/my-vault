---
title: MDN — CSS scroll snap
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scroll_snap
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 43471480cad5e95d29902a90a1da473307213a07f7ca1032650835ee67a6e1fb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 425
---

# MDN — CSS scroll snap

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: scroll() method](../web-api/Web-API-Element-scroll--f9f1a15513.md) · [Element: scrollBy() method](../web-api/Web-API-Element-scrollBy--a966e2487c.md) · [Element: scrollIntoView() method](../web-api/Web-API-Element-scrollIntoView--cbe524ef0a.md) · [Element: scrollTo() method](../web-api/Web-API-Element-scrollTo--1ed48dd90c.md) · [Element: scroll event](../web-api/Web-API-Element-scroll_event--e0fdf572f6.md) · [Element: scrollend event](../web-api/Web-API-Element-scrollend_event--69da7c7414.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scroll_snap) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/scroll_snap/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/scroll_snap/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `['https://drafts.csswg.org/css-scroll-snap/', 'https://drafts.csswg.org/css-scroll-snap-2/']`

## Reference text

The **CSS scroll snap** module provides properties that let you control the panning and scrolling behavior by defining snap positions. Content can be snapped into position as the user scrolls overflowing content within a [scroll container](https://developer.mozilla.org/en-US/docs/Glossary/scroll%20container), providing paging and scroll positioning.

This module includes the scroll container scroll-padding properties to adjust the optimal viewing region of paging during scroll-into-view operations. It also includes scroll-margin and scroll-alignment, set on the scroll container's children, to adjust the children's visual area when that child is scrolled into view, as well as a property to force scrolling to stop on individual children.

## Scroll snap in action

To view scroll snapping in the box below, scroll up-and-down and left-and-right through the grid of 45 numbered boxes in the scrollable viewport.
Click "Play" in the example below to view or edit the source in the MDN Playground:

```js hidden live-sample___scroll_snap
const positions = ["start", "center", "end"];
const inlineDirection = document.getElementById("inline");
const blockDirection = document.getElementById("block");
const stop = document.getElementById("stop");
const snap = document.getElementById("snap");
const all = document.querySelector("article");
const rules = document.getElementById("css-output").sheet.cssRules;

setSST();
setSSA();

inlineDirection.addEventListener("change", () => {
  setSSA();
});
blockDirection.addEventListener("change", () => {
  setSSA();
});
stop.addEventListener("change", () => {
  setSST();
});
snap.addEventListener("change", () => {
  all.classList.toggle("snapDisabled");
});

function setSSA() {
  rules[0].style.scrollSnapAlign = `${positions[blockDirection.value]} ${
    positions[inlineDirection.value]
  }`;
}

function setSST() {
  if (stop.checked) {
    rules[0].style.scrollSnapStop = "always";
  } else {
    rules[0].style.scrollSnapStop = "normal";
  }
}
```

```html hidden live-sample___scroll_snap
<article>
  <ul>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
    <li></li>
  </ul>
  <div>
    <fieldset>
      <legend>Change the options</legend>
      <p>
        <label
          ><input
            type="range"
            min="0"
            max="2"
            value="1"
            list="places"
            id="block" />
          block position</label
        >
      </p>
      <p>
        <label>
          <input
            type="range"
            min="0"
            max="2"
            value="1"
            list="places"
            id="inline" />
          inline position
        </label>
      </p>
      <p>
        <label>
          <input type="checkbox" id="stop" />
          Prevent scrolling past boxes
        </label>
      </p>
    </fieldset>

    <p>
      <label><input type="checkbox" id="snap" /> disable snapping</label>
    </p>

    <datalist id="places">
      <option value="0">start</option>
      <option value="1">center</option>
      <option value="2">end</option>
    </datalist>
  </div>
</article>
```

```css hidden live-sample___scroll_snap
li {
  /*
  starts with:
      scroll-snap-align: center center;
      scroll-snap-stop: normal (defaults);

  CSS gets changed with JavaScript when you change the controls.
  the following can be set:
      scroll-snap-stop: always | normal;
      scroll-snap-align: start | center | end {2}
        */
}
ul {
  overflow: auto;
  scroll-snap-type: both mandatory;
  overscroll-behavior-x: contain;
}
article.snapDisabled fieldset {
  opacity: 20%;
  pointer-events: none;
}
article.snapDisabled ul {
  scroll-snap-type: initial;
  overscroll-behavior-x: initial;
}

@layer page-setup {
  article {
    display: flex;
    gap: 2vw;
  }
  div {
    flex: 1;
  }
  ul {
    display: grid;
    gap: 6.25vw;
    padding: 12.5vw;
    box-sizing: border-box;
    border: 1px solid;
    grid-template-columns: repeat(5, 1fr);
    background: conic-gradient(
      at bottom left,
      red 0deg,
      yellow 15deg,
      green 30deg,
      blue 45deg,
      purple 60deg,
      magenta 75deg
    );
    background-attachment: local;
    margin: auto;
    width: 20vw;
    height: 20vw;
  }
  li {
    scroll-snap-align: center;
    height: 12.5vw;
    width: 12.5vw;
    outline: 3px inset;
    list-style-type: none;
    background: white;
    font-family: monospace;
    font-size: 3rem;
    line-height: 12vw;
    text-align: center;
    counter-increment: items 1;
  }
  li::after {
    content: counter(items);
  }
  input {
    vertical-align: bottom;
  }
  p {
    font-family: monospace;
  }
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scroll_snap)

With scroll snap, one of the numbered boxes that you scroll to will snap into place. The initial CSS makes the numbered box snap into the center of the viewport. Use the sliders to change the block and inline snap positions.

Using snap properties, you can allow or block the scrolling past an element, a numbered box in this case. Select the "Prevent scrolling past boxes" checkbox to force all scrolling actions to be limited to scrolling to an adjacent box.

To compare scroll snapping to regular scrolling, check the "disable snapping" checkbox and try scrolling again.

## Reference

### Properties on containers

- [scroll-snap-type](Web-CSS-Reference-Properties-scroll-snap-type--fde7266e02.md)
- [scroll-padding](Web-CSS-Reference-Properties-scroll-padding--a01b1a3548.md)
  - [scroll-padding-top](Web-CSS-Reference-Properties-scroll-padding-top--997867229a.md)
  - [scroll-padding-right](Web-CSS-Reference-Properties-scroll-padding-right--716046db93.md)
  - [scroll-padding-bottom](Web-CSS-Reference-Properties-scroll-padding-bottom--4ff8695291.md)
  - [scroll-padding-left](Web-CSS-Reference-Properties-scroll-padding-left--6f64763002.md)
  - [scroll-padding-inline](Web-CSS-Reference-Properties-scroll-padding-inline--a24ed8044a.md)
  - [scroll-padding-inline-start](Web-CSS-Reference-Properties-scroll-padding-inline-start--471831398e.md)
  - [scroll-padding-inline-end](Web-CSS-Reference-Properties-scroll-padding-inline-end--16f9a9766d.md)
  - [scroll-padding-block](Web-CSS-Reference-Properties-scroll-padding-block--a215780aa5.md)
  - [scroll-padding-block-start](Web-CSS-Reference-Properties-scroll-padding-block-start--2cba535a59.md)
  - [scroll-padding-block-end](Web-CSS-Reference-Properties-scroll-padding-block-end--b9f54f955d.md)

### Properties on children

- [scroll-initial-target](Web-CSS-Reference-Properties-scroll-initial-target--664dd945a3.md)
- [scroll-margin](Web-CSS-Reference-Properties-scroll-margin--946a7da856.md)
  - [scroll-margin-top](https://developer.mozilla.org/en-US/docs/Web/CSS/scroll-margin-top)
  - [scroll-margin-right](https://developer.mozilla.org/en-US/docs/Web/CSS/scroll-margin-right)
  - [scroll-margin-bottom](https://developer.mozilla.org/en-US/docs/Web/CSS/scroll-margin-bottom)
  - [scroll-margin-left](https://developer.mozilla.org/en-US/docs/Web/CSS/scroll-margin-left)
  - [scroll-margin-inline](Web-CSS-Reference-Properties-scroll-margin-inline--e4c98888f6.md)
  - [scroll-margin-inline-start](Web-CSS-Reference-Properties-scroll-margin-inline-start--989dd8ef8e.md)
  - [scroll-margin-inline-end](Web-CSS-Reference-Properties-scroll-margin-inline-end--0d42081bf4.md)
  - [scroll-margin-block](https://developer.mozilla.org/en-US/docs/Web/CSS/scroll-margin-block)
  - [scroll-margin-block-start](https://developer.mozilla.org/en-US/docs/Web/CSS/scroll-margin-block-start)
  - [scroll-margin-block-end](https://developer.mozilla.org/en-US/docs/Web/CSS/scroll-margin-block-end)
- [scroll-snap-align](Web-CSS-Reference-Properties-scroll-snap-align--391483bab6.md)
- [scroll-snap-stop](Web-CSS-Reference-Properties-scroll-snap-stop--80e71292bf.md)

### Events

- [scrollsnapchange](../web-api/Web-API-Element-scrollsnapchange_event--fe58395eb1.md) *[experimental]*
- [scrollsnapchanging](../web-api/Web-API-Element-scrollsnapchanging_event--817be072fd.md) *[experimental]*

### Interfaces

- [SnapEvent](../web-api/Web-API-SnapEvent--7a93be6b50.md) *[experimental]*
  - [SnapEvent.snapTargetBlock](../web-api/Web-API-SnapEvent-snapTargetBlock--1dc68748bf.md) *[experimental]*
  - [SnapEvent.snapTargetInline](../web-api/Web-API-SnapEvent-snapTargetInline--45e2b0c580.md) *[experimental]*

## Guides

- [Basic concepts of CSS scroll snap](Web-CSS-Guides-Scroll_snap-Basic_concepts--7976d94f3b.md)
  - : An overview and examples of CSS scroll snap features.
- [Using scroll snap events](Web-CSS-Guides-Scroll_snap-Using_scroll_snap_events--b5dc4c6e07.md)
  - : A guide to using the [scrollsnapchanging](../web-api/Web-API-Element-scrollsnapchanging_event--817be072fd.md) and [scrollsnapchange](../web-api/Web-API-Element-scrollsnapchange_event--fe58395eb1.md) scroll snap events that are fired when the browser determines a new snap target is pending or selected.

## Related concepts

- [:target](Web-CSS-Reference-Selectors--target--9ceee0e87b.md) pseudo-class
- [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow) CSS property
- Element [scroll()](../web-api/Web-API-Element-scroll--f9f1a15513.md) method
- Element [scrollBy()](../web-api/Web-API-Element-scrollBy--a966e2487c.md) method
- Element [scrollIntoView()](../web-api/Web-API-Element-scrollIntoView--cbe524ef0a.md) method
- Element [scrollTo()](../web-api/Web-API-Element-scrollTo--1ed48dd90c.md) method
- Element [scroll](../web-api/Web-API-Element-scroll_event--e0fdf572f6.md) event
- Element [scrollend](../web-api/Web-API-Element-scrollend_event--69da7c7414.md) event
- [`scrollbar`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-scrollbar_role--cf11673ee3.md) ARIA role
- [Scroll container](https://developer.mozilla.org/en-US/docs/Glossary/Scroll%20container) glossary term

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scroll_snap)

## See also

- [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) module
- [CSS scrollbars styling](Web-CSS-Guides-Scrollbars_styling--60180768a3.md) module
- [CSS scroll anchoring](Web-CSS-Guides-Scroll_anchoring--dd77b62b61.md) module
- [Keyboard-only scrolling areas](https://adrianroselli.com/2022/06/keyboard-only-scrolling-areas.html) on adrianroselli.com (2022)
- [Scroll snap examples](https://codepen.io/collection/KpqBGW) on CodePen (2022)
- [Practical CSS scroll snapping/](https://css-tricks.com/practical-css-scroll-snapping/) on CSS-Tricks (2020)
- [CSS scroll snap](https://12daysofweb.dev/2022/css-scroll-snap/) on 12 Days of Web (2019)
- [Well-controlled scrolling with CSS scroll snap](https://web.dev/articles/css-scroll-snap) on web.dev (2018)
