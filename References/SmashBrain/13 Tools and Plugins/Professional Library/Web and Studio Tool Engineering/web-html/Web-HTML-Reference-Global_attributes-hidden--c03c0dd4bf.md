---
title: MDN — `hidden` HTML global attribute
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/hidden
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d1923799f10c7dff16cd4e332aa8d920ba806be2c3d9f3a8c4e1342c0edf3778
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 864
---

# MDN — `hidden` HTML global attribute

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [Element: beforematch event](../web-api/Web-API-Element-beforematch_event--46add40223.md) · [HTMLElement: hidden property](../web-api/Web-API-HTMLElement-hidden--e05d93454f.md) · [ARIA: aria-describedby attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md) · [ARIA: aria-hidden attribute](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-hidden--fdf2c82a4b.md) · [CSS containment](../web-css/Web-CSS-Guides-Containment--7e7f415270.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/hidden) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/hidden/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/global_attributes/hidden/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute`
- browser-compat: `html.global_attributes.hidden`

## Reference text

The **`hidden`** [global attribute](Web-HTML-Reference-Global_attributes--780384c16d.md) is an [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) attribute indicating that the browser should not render the contents of the element. For example, it can be used to hide elements of the page that can't be used until the login process has been completed.

[MDN InteractiveExample — HTML Demo: hidden](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/hidden)

```html interactive-example
<p>
  This content should be read right now, as it is important. I am so glad you
  are able to find it!
</p>

<p hidden>
  This content is not relevant to this page right now, so should not be seen.
  Nothing to see here. Nada.
</p>
```

```css interactive-example
p {
  background: #ffe8d4;
  border: 1px solid #f69d3c;
  padding: 5px;
  border-radius: 5px;
}
```

## Description

The `hidden` attribute indicates that the content of an element should not be presented to the user.
The attribute takes any one of the following values:

- the keyword `hidden`
- the keyword `until-found`
- an empty string or no value

Invalid `hidden` attribute values also place the element in the _hidden_ state. Therefore, all the following elements are in the [_hidden_](#the_hidden_state) state:

```html
<span hidden>I'm hidden</span>
<span hidden="">I'm also hidden</span>
<span hidden="hidden">I'm hidden too!</span>
<span hidden="bananas">I'm equally as hidden!</span>
```

The keyword `until-found` sets the element to the [_hidden until found_](#the_hidden_until_found_state) state:

```html
<span hidden="until-found">I'm hidden until found</span>
```

### The hidden state

The _hidden_ state indicates that the element is not currently relevant to the page, or that it is being used to declare content for reuse by other parts of the page and should not be directly presented to the user. The browser will not render elements that are in the _hidden_ state.

Web browsers may implement the _hidden_ state using `display: none`, in which case the element will not participate in page layout.
Additionally, changing the value of the CSS [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) property on a hidden element will override the _hidden_ state.
For instance, elements styled `display: block` will be displayed despite the `hidden` attribute's presence.

### The hidden until found state

In the _hidden until found_ state, the element is hidden but its content will be accessible to the browser's "Find in page" feature or to fragment navigation.
When these features cause a scroll to an element in a _hidden until found_ subtree, the browser will:

1. Fire a [`beforematch`](../web-api/Web-API-Element-beforematch_event--46add40223.md) event on the hidden element
2. Remove the `hidden` attribute from the element
3. Scroll to the element

This lets you collapse a section of content while still allowing users to find it through search or navigation.

Browsers typically implement _hidden until found_ using [content-visibility: hidden](../web-css/Web-CSS-Reference-Properties-content-visibility--14e369d9af.md).
This means that, unlike elements in the _hidden_ state, elements in the _hidden until-found_ state generate boxes, and:

- they participate in page layout
- their margin, borders, padding, and background are rendered

Also, the element needs to be affected by [layout containment](../web-css/Web-CSS-Guides-Containment--7e7f415270.md) in order to be revealed.
If the element in the _hidden until found_ state has a `display` value of `none`, `contents`, or `inline`, then the element will not be revealed by "Find in page" or fragment navigation.

## Usage notes

The `hidden` attribute must not be used to hide content just from one presentation.
If something is marked hidden, it is hidden from all presentations, including, for instance, screen readers.

Hidden elements shouldn't be linked from visible elements unless using `hidden="until-found"`.
For example, it would be incorrect to use the `href` attribute to link to a section with the `hidden` attribute.
If the content is not applicable or relevant, it shouldn't be linked.

It is fine, however, to use the ARIA [`aria-describedby`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md) attribute to refer to hidden descriptions. While hiding the descriptions implies that they're not useful on their own, they can provide helpful context when referenced in this way.

Similarly, a canvas element with the `hidden` attribute could be used by a scripted graphics engine as an off-screen buffer, and a form control could refer to a hidden form element using its form attribute.

Finally, note that elements that are descendants of a hidden element are still active, which means that script elements can still execute, and form elements can still submit:

```html
<div hidden>
  <script>
    console.warn("Boo! I'm hidden *and* running!");
  </script>
</div>
```

## Examples

### Using the hidden attribute

In this example, we have three [div](Web-HTML-Reference-Elements-div--54711d13fa.md) elements. The first and the third are not hidden, while the second has a `hidden` attribute.
Note that the hidden element has no generated box.

```html
<div>I'm not hidden</div>
<div hidden>I'm hiding!</div>
<div>I'm not hidden, either</div>
```

```css hidden
div {
  height: 40px;
  width: 300px;
  border: 5px dashed black;
  margin: 1rem 0;
  padding: 1rem;
  font-size: 2rem;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/hidden)

### Using the until-found value

In this example, we have three [div](Web-HTML-Reference-Elements-div--54711d13fa.md) elements.
The first and the third are visible, while the second has the `hidden="until-found"` and `id="until-found-box"` attributes.
The element with a `until-found-box` id has a dotted red border and a gray background.

We also have a link that targets the `"until-found-box"` fragment and JavaScript that listens for the `beforematch` event firing on that hidden element.
The event handler changes the text content of the box to illustrate an action that can occur when the _hidden until found_ state is about to be removed.

#### HTML

```html
<a href="#until-found-box">Go to hidden content</a>

<div>I'm not hidden</div>
<div id="until-found-box" hidden="until-found">Hidden until found</div>
<div>I'm not hidden, either</div>
```

```html hidden
<button id="reset">Reset</button>
```

#### CSS

```css
div {
  height: 40px;
  width: 300px;
  border: 5px dashed black;
  margin: 1rem 0;
  padding: 1rem;
  font-size: 2rem;
}

div#until-found-box {
  color: red;
  border: 5px dotted red;
  background-color: lightgray;
}
```

```css hidden
#until-found-box {
  scroll-margin-top: 200px;
}
```

#### JavaScript

```js
const untilFound = document.querySelector("#until-found-box");
untilFound.addEventListener(
  "beforematch",
  () => (untilFound.textContent = "I've been revealed!"),
);
```

```js hidden
document.querySelector("#reset").addEventListener("click", () => {
  document.location.hash = "";
  document.location.reload();
});
```

#### Result

Clicking the "Go to hidden content" link navigates to the _hidden until found_ element. The `beforematch` event fires, the text content is updated, and the element becomes visible.
Note that although the content of the element is hidden, the element still has a generated box, occupying space in the layout and with background and borders rendered.

To run the example again, click "Reset".

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/hidden)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/hidden)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/hidden)

## See also

- [HTMLElement.hidden](../web-api/Web-API-HTMLElement-hidden--e05d93454f.md)
- All [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md)
- The [`aria-hidden`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-hidden--fdf2c82a4b.md) attribute
- The [`beforematch`](../web-api/Web-API-Element-beforematch_event--46add40223.md) event
