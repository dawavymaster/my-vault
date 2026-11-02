---
title: MDN — `interactivity` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interactivity
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 279e723d59b960686991f31e1caacfd1da903976130ac2ebd502da917b04338f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1236
upstream_status:
- experimental
---

# MDN — `interactivity` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement: inert property](../web-api/Web-API-HTMLElement-inert--3a4ac21d18.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS scroll-driven animations](Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md) · [CSS scroll snap](Web-CSS-Guides-Scroll_snap--4f97903a2d.md) · [`@keyframes` CSS at-rule](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) · [`animation-fill-mode` CSS property](Web-CSS-Reference-Properties-animation-fill-mode--63f7ee882e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interactivity) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/interactivity/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/interactivity/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.interactivity`

## Reference text

[MDN seecompattable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interactivity)

The **`interactivity`** [CSS](Web-CSS--2f6ea8623d.md) property specifies whether an element and its descendant nodes are set to be [inert](../web-html/Web-HTML-Reference-Global_attributes-inert--6c86944128.md).

## Syntax

```css
/* Keyword values */
interactivity: auto;
interactivity: inert;

/* Global values */
interactivity: inherit;
interactivity: initial;
interactivity: revert;
interactivity: revert-layer;
interactivity: unset;
```

### Values

This property is specified as one of the following keyword values:

- `auto`
  - : Selected elements are in their default state in terms of inertness. This usually means that they are interactive, but this is [not always the case](#default_inertness). This is the default value.

- `inert`
  - : Selected elements and their descendants are inert.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interactivity)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interactivity)

## Description

The `interactivity` property can be used to set whether an element and its descendants are inert. See the HTML [`inert`](../web-html/Web-HTML-Reference-Global_attributes-inert--6c86944128.md) attribute reference page for a detailed description of the inert state.

A typical use case for `interactivity: inert` is in paginated content, like carousels, when you only want the currently-visible page's content and controls to be interacted with. In such cases, unexpectedly focusing on an off-screen link or button could spoil the experience.

If an element's inert state is specified both by HTML (the `inert` attribute, or an automatic browser setting) and CSS (the `interactive` property) at the same time, the CSS will have no effect — it cannot override the HTML's inertness.

For example, the following HTML element will be inert:

```html
<button inert>You can't press me</button>
```

Setting `interactive: auto` on it will have no effect.

### Default inertness

Most elements are interactive by default, but this is not always the case:

- An element's ancestor may be set to an inert state, via the `interactive` property or the `inert` attribute.
- While a modal [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) is displayed, the rest of the page is set to an inert state automatically.

## Examples

### Basic `interactivity` usage

In this example we have two [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) elements. The second one has `interactivity: inert` set on it via a class, and therefore is not focusable or editable in supporting browsers.

```html live-sample___basic-interactivity
<p>
  <label>
    This input is interactive:
    <input type="text" name="one" value="editable" />
  </label>
</p>
<p>
  <label>
    This input is not interactive:
    <input type="text" name="two" value="Not editable" class="inert" />
  </label>
</p>
```

```css live-sample___basic-interactivity
.inert {
  interactivity: inert;
  background-color: lightpink;
}
```

#### Result

The output looks like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interactivity)

### Exploring the effects of inertness

In this example we explore the effects of the `interactivity` property.

#### HTML

The markup features two [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) elements, each of which contain a link. The second paragraph also has a class of `inert` set on it, and a child [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) element with [`contenteditable`](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) set on it to make it editable.

```html-nolint live-sample___inertness-effects
<p>
  This paragraph is not
  <a
    href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/inert"
    >inert</a
  >. You should be able to select the text content, search for it using
  in-browser search features, and focus and click the link. There is a
  <code>click</code> event handler set on the paragraph that changes the border
  color for a second when it is clicked anywhere.
  <span contenteditable>This sentence has <code>contenteditable</code> set on
  it, so it is editable</span>.
</p>

<p class="inert">
  This paragraph is
  <a
    href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/inert"
    >inert</a
  >. You won't be able to select the text content, search for it using
  in-browser search features, focus and click the link, or issue
  <code>click</code> events on it (the border color won't change when it is
  clicked).
  <span contenteditable
    >This sentence has <code>contenteditable</code> set on it, but it is not
    editable because it is inert</span
  >.
</p>
```

#### CSS

We set the `interactivity` property on the second paragraph to a value of `inert`, making it inert. This means that you should be able to edit the `contenteditable` text in the first paragraph, but not in the second, and you shouldn't be able to search for text, select text, or interact with the link within the second paragraph.

```css live-sample___inertness-effects
.inert {
  interactivity: inert;
}

[contenteditable] {
  outline: 1px dashed lightblue;
}

.borderChanged {
  border-color: orange;
}
```

```css hidden live-sample___inertness-effects
body {
  font: 1.2em / 1.5 system-ui;
}

p {
  border: 5px solid black;
  padding: 10px;
  width: 90%;
  margin: 20px auto;
}
```

#### JavaScript

We set an event handler on each paragraph that toggles a class name when clicked, adding the classname then removing the class after two seconds.

```js live-sample___inertness-effects
const paras = document.querySelectorAll("p");

function tempBorderChange(e) {
  const targetPara = e.currentTarget;
  targetPara.classList.add("borderChanged");
  setTimeout(() => {
    targetPara.classList.remove("borderChanged");
  }, 2000);
}

for (para of paras) {
  para.addEventListener("click", tempBorderChange);
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interactivity)

Note how the second paragraph is inert; it therefore does not behave like the first paragraph. For example, the link cannot be clicked or focused, the text cannot be selected or searched, the `contenteditable` `<span>` is not editable, and `click` events do not register on it.

### Setting off-screen elements to inert using a view timeline

This example shows horizontally-scrolling paginated content, with each page snapped to using [CSS Scroll Snap](Web-CSS-Guides-Scroll_snap--4f97903a2d.md), and the inertness controlled via a [scroll-driven animation](Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md) that uses a [view progress timeline](Web-CSS-Reference-Properties-view-timeline-name--44cf5d55f6.md). Content displayed in the [scroll container](https://developer.mozilla.org/en-US/docs/Glossary/scroll%20container) is interactive; it becomes inert when it moves out into the overflowing content.

#### HTML

The HTML consists of a top-level [heading](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) and an [unordered list](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) with four [list items](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md), each containing the content for a separate page.

```html live-sample___offscreen-inert
<h1>Pagination interactivity demo</h1>
<ul>
  <li>
    <h2>Page 1</h2>
    <p>This is the first page of content.</p>
    <p><a href="#">A demo link</a>.</p>
    <p><button>Press me</button></p>
  </li>
  <li>
    <h2>Page 2</h2>
    <p>This is the second page of content.</p>
    <p><a href="#">A demo link</a>.</p>
    <p><button>Press me</button></p>
  </li>
  <li>
    <h2>Page 3</h2>
    <p>This is the third page of content.</p>
    <p><a href="#">A demo link</a>.</p>
    <p><button>Press me</button></p>
  </li>
  <li>
    <h2>Page 4</h2>
    <p>This is the fourth page of content.</p>
    <p><a href="#">A demo link</a>.</p>
    <p><button>Press me</button></p>
  </li>
</ul>
```

#### CSS

A [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md) of `100vw` is set on the unordered list to make it as wide as the viewport. We add a fixed [height](Web-CSS-Reference-Properties-height--40f535d07f.md), some [padding](Web-CSS-Reference-Properties-padding--304cfc6ba6.md), and an [overflow-x](Web-CSS-Reference-Properties-overflow-x--91e14fea6d.md) value of `scroll` so overflowing content will scroll. Its child list items are laid out horizontally with [display: flex](https://developer.mozilla.org/en-US/docs/Web/CSS/display). This flex container is given a [scroll-snap-type](Web-CSS-Reference-Properties-scroll-snap-type--fde7266e02.md) value of `x mandatory` to make it into a [scroll snap container](https://developer.mozilla.org/en-US/docs/Glossary/Scroll_snap#scroll_snap_container). The `x` keyword causes the container's [snap targets](https://developer.mozilla.org/en-US/docs/Glossary/Scroll_snap#snap_target) to be snapped horizontally. The `mandatory` keyword means that the container will always snap to a snap target at the end of a scrolling action.

```css hidden live-sample___offscreen-inert
* {
  box-sizing: border-box;
}

body {
  margin: 0;
  font-family: "Helvetica", "Arial", sans-serif;
}

h1 {
  text-align: center;
  margin: 0;
}

button {
  background-color: white;
}
```

```css live-sample___offscreen-inert
ul {
  width: 100vw;
  height: 250px;
  padding: 1vw;
  overflow-x: scroll;
  display: flex;
  gap: 1vw;
  scroll-snap-type: x mandatory;
}
```

Each list item has the following styles applied:

- A [flex](Web-CSS-Reference-Properties-flex--8a44a2eb92.md) value of `0 0 98vw`, forcing each item to be as big as the scroll container minus the [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md) set on the list (see the `gap` declaration in the `ul` rule shown earlier). This also has the effect of centering each page inside the scroll container.
- A [scroll-snap-align](Web-CSS-Reference-Properties-scroll-snap-align--391483bab6.md) value of `center`, to cause the scroll container to snap to the center of each snap target.
- A [view-timeline](Web-CSS-Reference-Properties-view-timeline--5a332c60f7.md) value of `--inner-change inline`, to declare the element as the subject of the `--inner-change` view progress timeline, and set that timeline to progress in the inline direction as it moves through its ancestor scroll container.
- An [animation-timeline](Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md) value with the same name as the [view-timeline-name](Web-CSS-Reference-Properties-view-timeline-name--44cf5d55f6.md), as defined in the `view-timeline` shorthand, which means that the named view progress timeline will be used to control the progress of animations applied to the element.
- An [animation-name](Web-CSS-Reference-Properties-animation-name--ab72a78739.md) and [animation-fill-mode](Web-CSS-Reference-Properties-animation-fill-mode--63f7ee882e.md) defining the animation applied to this element and its fill mode. The `both` value is required because you want the starting animation state to apply to the element before the animation starts, and the end animation state to apply to the element after the animation finishes. If the animation isn't persisted, the `interactivity: inert` declaration applied via the animation won't apply to list items when they are outside the scroll container.

```css live-sample___offscreen-inert
li {
  list-style-type: none;
  background-color: #eeeeee;
  border: 1px solid #dddddd;
  padding: 20px;

  flex: 0 0 98vw;

  scroll-snap-align: center;

  view-timeline: --inner-change inline;
  animation-timeline: --inner-change;
  animation-name: inert-change;
  animation-fill-mode: both;
}
```

Finally, the animation [@keyframes](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) are defined. `interactivity: inert` is set at positions `entry 0%` and `exit 100%` of the view timeline. Combined with the `animation-fill-mode: both` value, this means that the list items will be inert before the start and after the end of the view timeline, that is, when they are outside the scroll container. Between positions `entry 1%` and `exit 99%`, `interactivity: auto` is set on the list items, meaning they can be interacted with normally when they are inside the scroll container.

```css live-sample___offscreen-inert
@keyframes inert-change {
  entry 0%,
  exit 100% {
    interactivity: inert;
  }

  entry 1%,
  exit 99% {
    interactivity: auto;
  }
}
```

See the [animation-range](Web-CSS-Reference-Properties-animation-range--7fffec50d3.md) reference page for an explanation of the position values.

#### Result

Scroll the unordered list horizontally to see the pagination effect — each page snaps into view. Try tabbing between the links and the buttons; you'll find that only the ones on-screen are interactive and can be tabbed to.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interactivity)

## Accessibility concerns

Consider accessibility carefully when making elements inert. By default, there is no visual way to tell whether or not an element or its subtree is inert. As a web developer, it is your responsibility to clearly indicate the content parts that are active and those that are inert.

While providing visual and non-visual cues about content inertness, also remember that the visual viewport may contain only sections of content. Users may be zoomed in to a small section of content, or users may not be able to view the content at all. Inert sections not being obviously inert can lead to frustration and bad user experience.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interactivity)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/interactivity)

## See also

- HTML [`inert`](../web-html/Web-HTML-Reference-Global_attributes-inert--6c86944128.md) attribute
- [HTMLElement.inert](../web-api/Web-API-HTMLElement-inert--3a4ac21d18.md)
