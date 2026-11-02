---
title: MDN — `:active-view-transition-type()` CSS pseudo-class
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:active-view-transition-type
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3abea70e74c06a49918d8061788a2bf1d41c3c0e67740cb1d84a3bc133f50b70
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1030
---

# MDN — `:active-view-transition-type()` CSS pseudo-class

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: startViewTransition() method](../web-api/Web-API-Document-startViewTransition--436016824b.md) · [ViewTransition: types property](../web-api/Web-API-ViewTransition-types--d1a6bc4513.md) · [View Transition API](../web-api/Web-API-View_Transition_API--5fc7f2d06c.md) · [Using the View Transition API](../web-api/Web-API-View_Transition_API-Using--c38cdedf20.md) · [Using view transition types](../web-api/Web-API-View_Transition_API-Using_types--9234027e49.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:active-view-transition-type) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_active-view-transition-type/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_active-view-transition-type/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-class`
- browser-compat: `css.selectors.active-view-transition-type`

## Reference text

The functional **`:active-view-transition-type()`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-class](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) matches elements when a view transition with one or more specific types is in progress (is _active_) and stops matching once the view transition has completed.

```css
html:active-view-transition-type(forwards, backwards) {
  /* ... */
}
```

## Syntax

```css-nolint
:active-view-transition-type(<custom-ident>#) {
  /* ... */
}
```

### Parameters

- `<custom-ident>#`
  - : One or more comma-separated [&lt;custom-ident&gt;](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md) values representing the choice of types that can be applied to the active view transition for this selector to match.

## Description

[View transition types](../web-api/Web-API-View_Transition_API-Using_types--9234027e49.md) provide a mechanism by which different **types** can be specified for active view transitions. Types can be set on view transitions in multiple ways:

- For same-document (SPA) view transitions, specify types in the [`types`](../web-api/Web-API-Document-startViewTransition--436016824b.md) option of the [startViewTransition()](../web-api/Web-API-Document-startViewTransition--436016824b.md) method.
- For cross-document view transitions, specify types in the [`types`](Web-CSS-Reference-At-rules--view-transition--1102a144e3.md) descriptor of the [@view-transition](Web-CSS-Reference-At-rules--view-transition--1102a144e3.md) at-rule.
- You can also modify the active view transition's types on-the-fly via the [types](../web-api/Web-API-ViewTransition-types--d1a6bc4513.md) property of the corresponding `ViewTransition` object:
  - For same-document view transitions, this is the `ViewTransition` object returned by the `startViewTransition()` method.
  - For cross-document view transitions, the `ViewTransition` object is available in the [viewTransition](https://developer.mozilla.org/en-US/docs/Web/API/PageSwapEvent/viewTransition) property of the [pageswap](https://developer.mozilla.org/en-US/docs/Web/API/Window/pageswap_event) event object in the case of the outgoing page, and the [viewTransition](https://developer.mozilla.org/en-US/docs/Web/API/PageRevealEvent/viewTransition) property of the [pagereveal](https://developer.mozilla.org/en-US/docs/Web/API/Window/pagereveal_event) event object in the case of the incoming page.
  - You can also access the active `ViewTransition` via the [Document.activeViewTransition](https://developer.mozilla.org/en-US/docs/Web/API/Document/activeViewTransition) property. This provides a consistent way to access the active view transition in any context.

Once the active view transition has one or more types set on it, the `:active-view-transition-type()` pseudo-class can be applied to the document root element to set custom styles for each type. The pseudo-class takes a comma-separated list of types as its argument to specify the types that can be set on the active view transition for the selector to be matched.

For example, you might want to apply different transition animations to an [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element in an image gallery app as the displayed image changes, depending on whether you are moving forward or backward in the sequence, deleting an image, or adding an image into the sequence.

### OR versus AND behavior

It is important to note that the comma-separated list of types specified inside the `:active-view-transition-type()` pseudo-class provides OR behavior — if one or more of these types are set on the active view transition, the selector will match.

For example, in this case, the selector will match if the active view transition has a type of `forwards`, `backwards`, or both:

```css
html:active-view-transition-type(forwards, backwards) {
  /* ... */
}
```

If you want to specify AND behavior — that is, all the types must be set for the selector to match — you can do so by chaining multiple `:active-view-transition-type()` pseudo-classes together. In the following case, the selector will only match if the active view transition has types of `slide` _and_ `forwards`:

```css
html:active-view-transition-type(slide):active-view-transition-type(forwards) {
  /* ... */
}
```

## Examples

See also [Using view transition types](../web-api/Web-API-View_Transition_API-Using_types--9234027e49.md) for multiple complete examples.

### Basic `:active-view-transition-type()` usage

This example includes a basic document that transitions between two different pieces of content via two different buttons, "Backwards" and "Forwards". We demonstrate how view transition types can be used to animate the transition differently depending on which button was pressed.

#### HTML

The markup includes a single [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element to contain the content and two [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) elements to trigger the view transitions.

```html live-sample___basic_usage
<p>This is my first piece of content. I hope you like it!</p>
<div>
  <button id="backwards">Backwards</button>
  <button id="forwards">Forwards</button>
</div>
```

#### JavaScript

In our script, we create references to both buttons and the content paragraph, and then store our two different pieces of content in two constants.

```js live-sample___basic_usage
const backBtn = document.getElementById("backwards");
const fwdBtn = document.getElementById("forwards");
const content = document.querySelector("p");

const first = "This is my first piece of content. I hope you like it!";
const second =
  "This is my second piece of content. Is it better than the first?";
```

Next, we add `click` event listeners to the backwards and forwards buttons; when they are clicked, the `changeContent()` function is run.

```js live-sample___basic_usage
backBtn.addEventListener("click", changeContent);
fwdBtn.addEventListener("click", changeContent);
```

Finally, we define the `changeContent()` function. We start by declaring a `type` value that will hold our view transition type value. If the event target is the "Backwards" button, we set `type` to `backwards`. If not, we set `type` to `forwards`. We then invoke the [startViewTransition()](../web-api/Web-API-Document-startViewTransition--436016824b.md) method to update the content and start the transition:

- The `update` callback checks whether the paragraph `textContent` is equal to the `first` string. If so, we set it to the `second` string. If not, we set it to the `first` string.
- The `types` array is given one element: the `type` value we declared earlier.

```js live-sample___basic_usage
function changeContent(e) {
  const type = e.target === backBtn ? "backwards" : "forwards";
  document.startViewTransition({
    update() {
      content.textContent === first
        ? (content.textContent = second)
        : (content.textContent = first);
    },
    types: [type],
  });
}
```

#### CSS

In our styles, we start off by creating a set of nested rules using the `:active-view-transition` pseudo-class. These styles will be applied whenever a view transition is active, regardless of the their types. We apply a [view-transition-name](Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md) of `none` to the [:root](https://developer.mozilla.org/en-US/docs/Web/CSS/:root), as we don't want any elements captured and animated on transition except for the `<p>` element, which is given a `view-transition-name` of `slide`.

```css hidden live-sample___basic_usage
html,
body {
  height: 100%;
}

body {
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
}

div {
  display: flex;
  width: 60%;
  justify-content: space-between;
}

p {
  font-size: 1.7em;
  width: 60%;
  color: blue;
  margin-top: 0;
}
```

```css live-sample___basic_usage
html:active-view-transition {
  :root {
    view-transition-name: none;
  }
  p {
    view-transition-name: slide;
  }
}
```

Next, we use the `:active-view-transition-type()` pseudo-class to create two blocks of nested styles, the first of which is only applied when the active view transition has a type of `forwards`, and the second of which is only applied when the active view transition has a type of `backwards`. In each block, we use the [::view-transition-old()](Web-CSS-Reference-Selectors--view-transition-old--f10fe7007a.md) and [::view-transition-new()](Web-CSS-Reference-Selectors--view-transition-new--86fa2308a8.md) pseudo-elements to apply custom [animation-name](Web-CSS-Reference-Properties-animation-name--ab72a78739.md) values to the `slide` capture group's outgoing and incoming views.

As a result:

- When the transition type is `forwards`, the old content view slides out to the left, and the new content view slides in from the right.
- When the transition type is `backwards`, the old content view slides out to the right, and the new content view slides in from the left.

```css live-sample___basic_usage
html:active-view-transition-type(forwards) {
  &::view-transition-old(slide) {
    animation-name: slide-out-to-left;
  }
  &::view-transition-new(slide) {
    animation-name: slide-in-from-right;
  }
}

html:active-view-transition-type(backwards) {
  &::view-transition-old(slide) {
    animation-name: slide-out-to-right;
  }
  &::view-transition-new(slide) {
    animation-name: slide-in-from-left;
  }
}
```

Finally, we use [@keyframes](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) animation blocks to define the animations referenced previously.

```css live-sample___basic_usage
@keyframes slide-in-from-left {
  from {
    translate: -100vw 0;
  }
}
@keyframes slide-in-from-right {
  from {
    translate: 100vw 0;
  }
}
@keyframes slide-out-to-left {
  to {
    translate: -100vw 0;
  }
}
@keyframes slide-out-to-right {
  to {
    translate: 100vw 0;
  }
}
```

#### Result

The example is rendered like so:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:active-view-transition-type)

Try clicking the "Backwards" and "Forwards" buttons, and note how, even though the same code is used to trigger the content update and view transition in each case, a different animation is used for the transition. This is because a different transition type is set depending on which button is pressed.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:active-view-transition-type)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:active-view-transition-type)

## See also

- [Document.activeViewTransition](https://developer.mozilla.org/en-US/docs/Web/API/Document/activeViewTransition)
- [:active-view-transition](Web-CSS-Reference-Selectors--active-view-transition--2811f14e30.md) pseudo-class
- [View Transition API](../web-api/Web-API-View_Transition_API--5fc7f2d06c.md)
- [Using the View Transition API](../web-api/Web-API-View_Transition_API-Using--c38cdedf20.md)
- [Using view transition types](../web-api/Web-API-View_Transition_API-Using_types--9234027e49.md)
