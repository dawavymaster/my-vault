---
title: MDN — `::scroll-button()` CSS pseudo-element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::scroll-button
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 30a0a8bc0ecee6f711e33f2e3ddb9957b2f4afa8294321c9d065e5a3a9755fd9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1116
upstream_status:
- experimental
---

# MDN — `::scroll-button()` CSS pseudo-element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Cognitive accessibility](../web-accessibility/Web-Accessibility-Guides-Cognitive_accessibility--61fef2156b.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) · [Using CSS anchor positioning](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) · [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) · [Creating CSS carousels](Web-CSS-Guides-Overflow-Carousels--fac4f9fbe3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::scroll-button) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_scroll-button/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_scroll-button/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-element`
- browser-compat: `css.selectors.scroll-button`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::scroll-button)

The **`::scroll-button()`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-element](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) represents a button for controlling the scrolling of a [scroll container](https://developer.mozilla.org/en-US/docs/Glossary/scroll%20container). They are generated on scroll containers when their [content](Web-CSS-Reference-Properties-content--d4510d39ad.md) value is not `none`. The direction of the scrolling is determined by the parameter value.

## Syntax

```css-nolint
::scroll-button(<scroll-button-direction>) {
  /* ... */
}
```

### Parameters

- `<scroll-button-direction>`
  - : A value representing which direction of scroll button you want to select. The following values are available:
    - `*`
      - : Selects all the originating element's scroll buttons, allowing styles to be applied to each of them in a single rule.
    - `down`
      - : Selects the button that will scroll the content downward.
    - `left`
      - : Selects the button that will scroll the content left.
    - `right`
      - : Selects the button that will scroll the content right.
    - `up`
      - : Selects the button that will scroll the content upward.
    - `block-end`
      - : Selects the button that will scroll the content in the block-end direction.
    - `block-start`
      - : Selects the button that will scroll the content in the block-start direction.
    - `inline-end`
      - : Selects the button that will scroll the content in the inline-end direction.
    - `inline-start`
      - : Selects the button that will scroll the content in the inline-start direction.

    The specification also defines two other values — `next` and `prev` — but these are not currently supported in any browser.

## Description

The `::scroll-button()` pseudo-elements are generated inside a [scroll container](https://developer.mozilla.org/en-US/docs/Glossary/scroll%20container) only when their [content](Web-CSS-Reference-Properties-content--d4510d39ad.md) properties are set to a value other than `none`. They are generated as siblings of the scroll container's child DOM elements, immediately preceding them and any [::scroll-marker-group](Web-CSS-Reference-Selectors--scroll-marker-group--b85ef42c0e.md) generated on the container.

You can generate up to four scroll buttons per scroll container, which will scroll the content towards the start and end of the block and inline axes. The selector's argument specifies which scrolling direction is selected. You can also specify a value of `*` to target all of the `::scroll-button()` pseudo-elements, providing styles to all the buttons in a single rule.

The generated buttons behave just like regular [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) elements, including sharing their default browser styles. They are focusable, accessible, and can be activated like regular buttons. When a scroll button is pressed, the scroll container's content is scrolled in the specified direction by one "page," or approximately the dimension of the scroll container, similar to pressing <kbd>PgUp</kbd> and <kbd>PgDn</kbd> keys.

The recommendation is to set up [CSS scroll snapping](Web-CSS-Guides-Scroll_snap--4f97903a2d.md) on the scroll container and set each separate item of content you want to scroll to as a [snap target](https://developer.mozilla.org/en-US/docs/Glossary/Scroll_snap#snap_target). This being the case, activating a scroll button will scroll the content to the snap target that is one "page" away. While the scroll buttons will work without scroll snapping, you might not get the desired effect.

When it is not possible to scroll any further in a particular scroll button's scrolling direction, the button is automatically disabled, otherwise it is enabled. You can style the scroll buttons in their enabled and disabled states using the [:enabled](https://developer.mozilla.org/en-US/docs/Web/CSS/:enabled) and [:disabled](https://developer.mozilla.org/en-US/docs/Web/CSS/:disabled) pseudo-classes.

## Examples

See [Creating CSS carousels](Web-CSS-Guides-Overflow-Carousels--fac4f9fbe3.md) for more carousel examples.

### Creating scroll buttons

In this example, we demonstrate how to create scroll buttons on a CSS carousel.

#### HTML

We have a basic HTML [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) list with several [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) list items.

```html live-sample___creating-scroll-buttons live-sample___positioning-scroll-buttons
<ul>
  <li>Item 1</li>
  <li>Item 2</li>
  <li>Item 3</li>
  <li>Item 4</li>
  <li>Item 5</li>
  <li>Item 6</li>
  <li>Item 7</li>
  <li>Item 8</li>
</ul>
```

#### CSS

##### Styling the carousel

We convert our `<ul>` into a carousel by setting the [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) to `flex`, creating a single, non-wrapping row of `<li>` elements. The [overflow-x](Web-CSS-Reference-Properties-overflow-x--91e14fea6d.md) property is set to `auto`, meaning if the items overflow their container on the x-axis, the content will scroll horizontally. We then convert the `<ul>` into a [scroll-snap container](https://developer.mozilla.org/en-US/docs/Glossary/Scroll_snap#scroll_snap_container), ensuring that items always snap into place when the container is scrolled with a [scroll-snap-type](Web-CSS-Reference-Properties-scroll-snap-type--fde7266e02.md) value of `mandatory`.

```css live-sample___creating-scroll-buttons live-sample___positioning-scroll-buttons
ul {
  display: flex;
  gap: 4vw;
  padding-left: 0;
  overflow-x: auto;
  overscroll-behavior-x: contain;
  scroll-snap-type: x mandatory;
}
```

Next, we style the `<li>` elements, using the [flex](Web-CSS-Reference-Properties-flex--8a44a2eb92.md) property to make them 100% of the width of the container. The [scroll-snap-align](Web-CSS-Reference-Properties-scroll-snap-align--391483bab6.md) value of `start` causes the left-hand side of the left-most visible item to snap to the left edge of the container when the content is scrolled.

```css live-sample___creating-scroll-buttons live-sample___positioning-scroll-buttons
li {
  list-style-type: none;
  background-color: #eeeeee;
  flex: 0 0 100%;
  height: 100px;
  padding-top: 20px;
  scroll-snap-align: start;
  text-align: center;
}
```

##### Creating the scroll buttons

First, all scroll buttons are targeted with some rudimentary styles, as well as styling based on different states. It is important to set [:focus](Web-CSS-Reference-Selectors--focus--326e3930ee.md) styles for keyboard users. Also, as scroll buttons are automatically set to [`disabled`](../web-html/Web-HTML-Reference-Attributes-disabled--91db9ec82b.md) when no more scrolling can occur in that direction, we use the [:disabled](https://developer.mozilla.org/en-US/docs/Web/CSS/:disabled) pseudo-class to target this state.

```css live-sample___creating-scroll-buttons live-sample___positioning-scroll-buttons
ul::scroll-button(*) {
  border: 0;
  font-size: 2rem;
  background: none;
  color: black;
  opacity: 0.7;
  cursor: pointer;
}

ul::scroll-button(*):hover,
ul::scroll-button(*):focus {
  opacity: 1;
}

ul::scroll-button(*):active {
  translate: 1px 1px;
}

ul::scroll-button(*):disabled {
  opacity: 0.2;
  cursor: unset;
}
```

> [!NOTE]
> We also set a [cursor](Web-CSS-Reference-Properties-cursor--b04630c553.md) value of `pointer` on the scroll buttons to make it more obvious that they can be interacted with (an improvement for both general [UX](https://developer.mozilla.org/en-US/docs/Glossary/UX) and [cognitive accessibility](../web-accessibility/Web-Accessibility-Guides-Cognitive_accessibility--61fef2156b.md)), unsetting it when the scroll buttons are `:disabled`.

Next, an appropriate icon is set on the left and right scroll buttons via the `content` property, which is also what causes the scroll buttons to be generated:

```css live-sample___creating-scroll-buttons live-sample___positioning-scroll-buttons
ul::scroll-button(left) {
  content: "◄";
}

ul::scroll-button(right) {
  content: "►";
}
```

We don't need to set [alternative text](Web-CSS-Reference-Properties-content--d4510d39ad.md) for the icons on the `content` as the browser takes care of providing appropriate [accessible names](https://developer.mozilla.org/en-US/docs/Glossary/accessible%20name) automatically.

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::scroll-button)

Note how the scroll buttons are created at the bottom left on the carousel. Try pressing them to see how they cause the content to be scrolled.

### Positioning the scroll buttons

The previous example works, but the buttons are not ideally placed. In this section, we will add some CSS to position them using [anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md).

#### CSS

First of all, a reference [anchor-name](Web-CSS-Reference-Properties-anchor-name--195dfaa3b3.md) is set on the `<ul>` to define it as a named anchor. Next, each scroll button has its [position](Web-CSS-Reference-Properties-position--eb23718820.md) set to `absolute` and its [position-anchor](Web-CSS-Reference-Properties-position-anchor--89b7aaeb70.md) property set to the list's `anchor-name`, to [associate the two together](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md).

```css live-sample___positioning-scroll-buttons
ul {
  anchor-name: --my-carousel;
}

ul::scroll-button(*) {
  position: absolute;
  position-anchor: --my-carousel;
}
```

To actually position each scroll button, we first set an [align-self](Web-CSS-Reference-Properties-align-self--da11feb303.md) value of `anchor-center` on both of them, to center them vertically on the carousel:

```css live-sample___positioning-scroll-buttons
ul::scroll-button(*) {
  align-self: anchor-center;
}
```

We then set values on their [inset properties](https://developer.mozilla.org/en-US/docs/Glossary/inset%20properties) to handle the horizontal positioning. We use [anchor()](Web-CSS-Reference-Values-anchor--2ea48a8528.md) functions to position the specified sides of the buttons relative to the sides of the carousel. In each case, the [calc()](Web-CSS-Reference-Values-calc--245cca13e0.md) function is used to add some space between the button edge and the carousel edge. For example, the right-hand edge of the left scroll button is positioned 45 pixels to the right of the carousel's left-hand edge.

```css live-sample___positioning-scroll-buttons
ul::scroll-button(left) {
  right: calc(anchor(left) - 45px);
}

ul::scroll-button(right) {
  left: calc(anchor(right) - 45px);
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::scroll-button)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::scroll-button)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::scroll-button)

## See also

- [scroll-marker-group](Web-CSS-Reference-Properties-scroll-marker-group--bfcbc95f43.md)
- [::scroll-marker-group](Web-CSS-Reference-Selectors--scroll-marker-group--b85ef42c0e.md)
- [::scroll-marker](Web-CSS-Reference-Selectors--scroll-marker--f9312c90ed.md)
- [::column](Web-CSS-Reference-Selectors--column--a24e0e2325.md)
- [:target-current](https://developer.mozilla.org/en-US/docs/Web/CSS/:target-current)
- [Creating CSS carousels](Web-CSS-Guides-Overflow-Carousels--fac4f9fbe3.md)
- [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) module
- [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) module
- [CSS Carousel Gallery](https://chrome.dev/carousel/) via chrome.dev (2025)
