---
title: MDN — Using element-scoped view transitions
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API/Using_element-scoped
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dc33c5315836aee789ec3aa8b8f5bd4f33d09f51fcb6f0b6ae2d1f565bd1641e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1812
---

# MDN — Using element-scoped view transitions

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Flexbox](../learn_web_development/Learn_web_development-Core-CSS_layout-Flexbox--b4668412f8.md) · [Document: startViewTransition() method](Web-API-Document-startViewTransition--436016824b.md) · [Element: startViewTransition() method](Web-API-Element-startViewTransition--b51cd64b9a.md) · [View Transition API](Web-API-View_Transition_API--5fc7f2d06c.md) · [Using the View Transition API](Web-API-View_Transition_API-Using--c38cdedf20.md) · [Using view transition types](Web-API-View_Transition_API-Using_types--9234027e49.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API/Using_element-scoped) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/view_transition_api/using_element-scoped/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/view_transition_api/using_element-scoped/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — View Transition API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API/Using_element-scoped)

Element-scoped view transitions are scoped to a particular element's DOM subtree. They have many advantages over document-scoped view transitions: you can run transitions on subsections of the document while keeping the rest of it interactive, run multiple transitions simultaneously — including nested transitions — and solve several other issues.

This article covers how element-scoped view transitions work and how to use them.

> [!NOTE]
> "Document-scoped view transitions" refer to same-document view transitions, that is, transitions initiated via the [Document.startViewTransition()](Web-API-Document-startViewTransition--436016824b.md) method.
>
> Element-scoped view transitions are initiated via the same method, called on an individual element (see [Element.startViewTransition()](Web-API-Element-startViewTransition--b51cd64b9a.md)). Element-scoped view transitions are not available for cross-document transitions.

## Problems with document-scoped view transitions

Document-scoped view transitions are useful for animating DOM content updates across a whole document. You can apply [different animations to different parts of the page](Web-API-View_Transition_API-Using--c38cdedf20.md), a single transition animation to the whole page, or no animations at all.

You can also use different [view transition types](Web-API-View_Transition_API-Using_types--9234027e49.md) to apply different animations to the same element depending on the circumstance - for example, whether it is the next or previous element in a sequence.

However, document-scoped view transitions have several shortcomings:

- You can't run more than one view transition at a time.
- When a view transition is running, the page ceases to be interactive until the transition is finished.
- The [pseudo-element tree](Web-API-View_Transition_API-Using--c38cdedf20.md) associated with a document-scoped view transition sits over the top of everything else on the page. If another element is positioned above the updating part of the page when the transition animation starts (for example, using [z-index](../web-css/Web-CSS-Reference-Properties-z-index--251e9b18fb.md)), the positioned element will disappear underneath the transition for the animation's duration, which is probably not the effect you want.
- Related to the previous issue, if the updating part of the page is clipped by an ancestor wrapper using [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow), it will spill out of the container when the animation starts.

Element-scoped view transitions can solve these problems. Let's look at some examples to see how.

## Basic element-scoped example

This example features a list of links. When a link is clicked, its content changes, and that change is animated via an element-scoped view transition. The example also contains an element that slightly overlaps the transitioning element; we're using this to show how `z-index` problems can be avoided.

### HTML

The markup includes a [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) list of links between two [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) elements containing text content.

```html live-sample___basic-element-scoped
<p>
  Lorem ipsum dolor sit amet, consectetur adipisicing elit. Donec a diam lectus.
  Set sit amet ipsum mauris.
</p>

<ul>
  <li><a href="#">Standard</a></li>
  <li><a href="#">Standard</a></li>
  <li><a href="#">Standard</a></li>
  <li><a href="#">Standard</a></li>
</ul>

<p>
  Maecenas congue ligula as quam viverra nec consectetur ant hendrerit. Donec et
  mollis dolor.
</p>
```

### CSS

We start by giving the `<ul>` some background and [border](../web-css/Web-CSS-Reference-Properties-border--0cf5caaf6b.md) styling. We also give it a [position](../web-css/Web-CSS-Reference-Properties-position--eb23718820.md) of `relative`, so we can absolutely position descendants relative to the `<ul>`.

```css hidden live-sample___basic-element-scoped
body {
  font: 1.2em / 1.5 sans-serif;
  width: 50%;
  max-width: 700px;
  margin: 0 auto;
}

ul {
  list-style-type: none;
  padding-left: 0;
}

a {
  text-decoration: none;
  color: black;
  display: block;
  padding: 10px;
  text-align: center;
  background: white;
  margin: 10px;
  outline: none;
}
```

```css live-sample___basic-element-scoped
ul {
  border: 2px solid #999999;
  background: #cccccc;
  position: relative;
}
```

Next, we give the [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) elements their own `border` styles and apply a [transition](../web-css/Web-CSS-Reference-Properties-transition--5d723926a0.md) so that `border` style updates on state changes are smoothly animated. On [:hover](../web-css/Web-CSS-Reference-Selectors--hover--6ff31c8f66.md) and [:focus](../web-css/Web-CSS-Reference-Selectors--focus--326e3930ee.md), we change the link [border-color](../web-css/Web-CSS-Reference-Properties-border-color--f1fc4640ec.md) to `black`.

```css live-sample___basic-element-scoped
a {
  border: 2px solid #aaaaaa;
  transition: border 0.6s;
}

a:hover,
a:focus {
  border-color: black;
}
```

The most relevant CSS for view transitions defines custom `animation` settings for the [old](../web-css/Web-CSS-Reference-Selectors--view-transition-old--f10fe7007a.md) and [new](../web-css/Web-CSS-Reference-Selectors--view-transition-new--86fa2308a8.md) transition states, which rotate the old DOM state out and the new DOM state in. Note that we've applied an [animation-delay](../web-css/Web-CSS-Reference-Properties-animation-delay--3a107b39e2.md) value to the `rotate-in` animation (the second `0.3s` value) to ensure that it starts only when the `rotate-out` animation ends.

```css live-sample___basic-element-scoped
::view-transition-old(*) {
  animation: rotate-out 0.3s 1 both linear;
}

::view-transition-new(*) {
  animation: rotate-in 0.3s 0.3s 1 both linear;
}

@keyframes rotate-out {
  from {
    rotate: 0deg x;
  }

  to {
    rotate: 90deg x;
  }
}

@keyframes rotate-in {
  from {
    rotate: -90deg x;
  }

  to {
    rotate: 0deg x;
  }
}
```

Finally, we create some generated content on the `<ul>` element using the [::before](../web-css/Web-CSS-Reference-Selectors--before--6ca277e890.md) pseudo-element and positioning it over the `<ul>` element. The generated content contains a transparent gradient effect.

```css live-sample___basic-element-scoped
ul::before {
  content: "";
  position: absolute;
  top: 0;
  bottom: 0;
  left: -5px;
  width: 100px;
  background-image: linear-gradient(
    to right,
    white,
    white 25%,
    rgb(255 255 255 / 0)
  );
  z-index: 1;
}
```

### JavaScript

In the script, we grab a reference to the `<ul>` element and add a `click` event listener to it. When it is clicked, we check that the event target is an `<a>` element. If it is, we invoke [startViewTransition()](Web-API-Element-startViewTransition--b51cd64b9a.md) on the clicked `<a>` element, toggling its content between "Standard" and "Alternative" via the `toggleText()` function.

Note that we've also included feature detection to ensure the code works in browsers that don't support `startViewTransition()`: before running `startViewTransition()`, we check that it exists on the target element. If not, we just run the `toggleText()` function and `return`, so the DOM still updates, but without the transition animation.

```js live-sample___basic-element-scoped
const list = document.querySelector("ul");

list.addEventListener("click", handleClick);

function handleClick(e) {
  function toggleText() {
    if (e.target.textContent === "Standard") {
      e.target.textContent = "Alternative";
    } else {
      e.target.textContent = "Standard";
    }
  }
  if (e.target.tagName === "A") {
    if (!e.target.startViewTransition) {
      toggleText();
      return;
    }
    e.target.startViewTransition(() => {
      toggleText();
    });
  }
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API/Using_element-scoped)

Click/activate the links to see the view transition on each one.

Each `<a>` element has its own view transition, scoped just to that element. The rest of the page stays interactive while a view transition is ongoing, so you can run multiple view transitions at the same time. In addition, the transitioning elements stay below the overlapping generated content positioned above them.

## Differences between element- and document-scoped transitions

The previous example demonstrates how element-scoped view transitions fix some of the issues of their document-scoped counterparts. This is largely thanks to the difference in pseudo-element tree placement. Instead of being added inside the [:root](https://developer.mozilla.org/en-US/docs/Web/CSS/:root) element, the browser adds element-scoped view transition trees inside the element on which `Element.startViewTransition()` is called.

In the previous example, one of the pseudo-element trees would look like this:

```plain
<a href="#">
  ├─ ::view-transition
  │  └─ ::view-transition-group(root)
  │     └─ ::view-transition-image-pair(root)
  │        ├─ ::view-transition-old(root)
  │        └─ ::view-transition-new(root)
  |
  |
  "Alternative"
</a>
```

This means that the transition is scoped to the `<a>` element (referred to as the "transition root" or "scope") and its DOM content, so it doesn't interfere with other elements or ongoing view transitions. When the view transition starts, the browser looks for elements to snapshot only inside that scope. During the snapshotting process — up until the [ViewTransition.updateCallbackDone](https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/updateCallbackDone) promise fulfills — rendering is paused only inside the scope.

The `::view-transition` pseudo-element has the same size and shape as the transition root element, and renders only on top of it, not the rest of the page. Because of this, the layering order of elements outside of the transition root is respected.

## Self-participating scopes and clipping

Another key feature of element-scoped view transitions is that, when the transitioned element is clipped by its container (via `overflow: scroll`, for example), the element remains clipped during the transition animation.

This happens because the following are automatically set on the scope root element:

- A [view-transition-name](../web-css/Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md) value of `root`, which ensures that the root element participates in its own transition (referred to as self-participation).
- A `view-transition-group` value of `contain`, which enables [nested view transition groups](https://developer.chrome.com/docs/css-ui/view-transitions/nested-view-transition-groups) for the scope. An [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow) value of `clip` is then set on the resulting [::view-transition-group()](../web-css/Web-CSS-Reference-Selectors--view-transition-group--da8ca977f0.md) pseudo-element, which causes the pseudo-element tree's contents to be clipped to the scope.
- A [view-transition-scope](../web-css/Web-CSS-Reference-Properties-view-transition-scope--a335448242.md) value of `all`, which ensures that [view-transition-name](../web-css/Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md) values scope to the element's subtree (see [Nested element-scoped view transitions](#nested_element-scoped_view_transitions) for more details).

> [!NOTE]
> You can opt a view transition out of self-participation by setting `view-transition-name: none` on the transition root element. However, this can result in undesirable behavior, such as the transition spilling out of the root in clipping cases. If you choose to do this, test carefully and make sure the scope does not clip its contents.

Let's look at another example, this time to demonstrate the clipping behavior.

### HTML

The HTML is similar to the previous example, except that the central element is now a [section](../web-html/Web-HTML-Reference-Elements-section--172d75b2e5.md) containing a paragraph of text. We also include a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) that can be pressed to change the paragraph content.

```html live-sample___element-scoped-clipping
<p>
  Lorem ipsum dolor sit amet, consectetur adipisicing elit. Donec a diam lectus.
  Set sit amet ipsum mauris.
</p>

<section>
  <p>
    Maecenas congue ligula as quam viverra nec consectetur ant hendrerit. Donec
    et mollis dolor. Praesent et diam eget libero egestas mattis sit amet vitae
    augue. Nam tincidunt congue enim, ut porta lorem lacinia consectetur. Donec
    ut librero sed accu vehicula ultricies a non tortor. Lorem ipsum dolor sit
    amet, consectetur adipisicing elit. Aenean ut gravida lorem. Ut turpis
    felis, pulvinar a semper sed, adipiscing id dolor.
  </p>
</section>
<button>Change!</button>

<p>
  Maecenas congue ligula as quam viverra nec consectetur ant hendrerit. Donec et
  mollis dolor.
</p>
```

### CSS

To begin with, we set a fixed `height` and `overflow-y: scroll` on the `<section>` to cause the `<p>` content to scroll vertically.

```css hidden live-sample___element-scoped-clipping
body {
  font: 1.2em / 1.5 sans-serif;
  width: 50%;
  max-width: 700px;
  margin: 0 auto;
}

section {
  border: 2px solid #999999;
  background: #dddddd;
  margin: 0 auto;
}

section p {
  margin: 1rem 5rem;
}

@keyframes rotate-out {
  from {
    rotate: 0deg y;
  }

  to {
    rotate: 90deg y;
  }
}

@keyframes rotate-in {
  from {
    rotate: -90deg y;
  }

  to {
    rotate: 0deg y;
  }
}
```

```css live-sample___element-scoped-clipping
section {
  height: 150px;
  overflow-y: scroll;
}
```

Next, we set a [view-transition-name](../web-css/Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md) on the nested `<p>` element, with matching names in the custom [::view-transition-old()](../web-css/Web-CSS-Reference-Selectors--view-transition-old--f10fe7007a.md) and [::view-transition-new()](../web-css/Web-CSS-Reference-Selectors--view-transition-new--86fa2308a8.md) pseudo-elements. This means that only `<p>` will animate, not the rest of the transition scope.

```css live-sample___element-scoped-clipping
section p {
  view-transition-name: content;
}

::view-transition-old(content) {
  animation: rotate-out 0.3s 1 both linear;
}

::view-transition-new(content) {
  animation: rotate-in 0.3s 0.3s 1 both linear;
}
```

For brevity, the [@keyframes](../web-css/Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) definition code is hidden. It is nearly identical to the [previous example](#:~:text=%40keyframes%20rotate%2Dout); the only difference is that the rotation in this example occurs around the y-axis rather than the x-axis.

### JavaScript

The script defines a `content` array containing two different strings to swap the `<p>` content between. We then grab references to the `<section>`, `<p>`, and `<button>` elements.

```js hidden live-sample___element-scoped-clipping
const content = [
  "Maecenas congue ligula as quam viverra nec consectetur ant hendrerit. Donec et mollis dolor. Praesent et diam eget libero egestas mattis sit amet vitae augue. Nam tincidunt congue enim, ut porta lorem lacinia consectetur. Donec ut librero sed accu vehicula ultricies a non tortor. Lorem ipsum dolor sit amet, consectetur adipisicing elit. Aenean ut gravida lorem. Ut turpis felis, pulvinar a semper sed, adipiscing id dolor.",
  "Nam vulputate diam nec tempor bibendum. Donec luctus augue eget malesuada ultrices. Phasellus turpis est, posuere sit amet dapibus ut, facilisis sed est. Nam id risus quis ante semper consectetur eget aliquam lorem. Vivamus tristique elit dolor, sed pretium metus suscipit vel. Mauris ultricies lectus sed lobortis finibus. Vivamus eu urna eget velit cursus viverra quis vestibulum sem. Aliquam tincidunt eget purus in interdum.",
];

const section = document.querySelector("section");
const para = document.querySelector("section p");
const btn = document.querySelector("button");
```

```js
const content = ["Maecenas congue ligula ...", "Nam vulputate diam ..."];

const section = document.querySelector("section");
const para = document.querySelector("section p");
const btn = document.querySelector("button");
```

Next, we add a `click` event listener to the `<button>`. Each time the button is clicked, a view transition is triggered: inside the `startViewTransition()` call, the `<p>` element's `textContent` is toggled between the two `content` array elements via the `toggleText()` function. We've also included simple feature detection that falls back to running `toggleText()` directly in browsers that don't support `Element.startViewTransition()`.

```js live-sample___element-scoped-clipping
btn.addEventListener("click", handleClick);

function toggleText() {
  if (para.className === "1") {
    para.className = "0";
  } else {
    para.className = "1";
  }
  para.textContent = content[Number(para.className)];
}

function handleClick() {
  if (!section.startViewTransition) {
    toggleText();
    return;
  }
  const vt = section.startViewTransition(() => {
    toggleText();
  });
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API/Using_element-scoped)

Click the button, and note how the transition doesn't spill outside the `<section>` — it remains clipped to the transition scope.

## Nested element-scoped view transitions

One more aspect of element-scoped view transitions worth noting is that you can nest view transitions and have them running concurrently without interference. This is possible because, as mentioned earlier, the browser automatically assigns a [view-transition-scope](../web-css/Web-CSS-Reference-Properties-view-transition-scope--a335448242.md) value of `all` to the scope root elements. This ensures that [view-transition-name](../web-css/Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md) values scope to the element's subtree, and prevents elements and their contents from being captured by an outer, concurrent view transition. Browsers ignore elements that have `view-transition-scope: all` set during the snapshotting process.

Let's look at a demonstration of nested element-scoped view transitions.

The HTML is the same as for the [first example](#basic_element-scoped_example), except there are now two lists of links inside an extra wrapper element.

```html hidden live-sample___element-scoped-nested
<p>
  Lorem ipsum dolor sit amet, consectetur adipisicing elit. Donec a diam lectus.
  Set sit amet ipsum mauris.
</p>
<div class="wrapper">
  <ul class="one">
    <li><a href="#">Standard</a></li>
    <li><a href="#">Standard</a></li>
    <li><a href="#">Standard</a></li>
    <li><a href="#">Standard</a></li>
  </ul>

  <ul class="two">
    <li><a href="#">Standard</a></li>
    <li><a href="#">Standard</a></li>
    <li><a href="#">Standard</a></li>
    <li><a href="#">Standard</a></li>
  </ul>
</div>
<p>
  Maecenas congue ligula as quam viverra nec consectetur ant hendrerit. Donec et
  mollis dolor.
</p>
```

### CSS

The two lists are arranged side-by-side within the `.wrapper` element using [flexbox](../learn_web_development/Learn_web_development-Core-CSS_layout-Flexbox--b4668412f8.md). We give the wrapper a `view-transition-name` of `wrapper`, and then we give each list a different background color:

```css hidden live-sample___element-scoped-nested
body {
  font: 1.2em / 1.5 sans-serif;
  width: 50%;
  max-width: 700px;
  margin: 0 auto;
}

ul {
  list-style-type: none;
  padding-left: 0;
  border: 2px solid #999999;
  margin: 0 auto;
  position: relative;
  flex: 1;
}

a {
  text-decoration: none;
  color: black;
  display: block;
  padding: 10px;
  text-align: center;
  background: white;
  margin: 10px;
  border: 2px solid #aaaaaa;
  transition: border 0.6s;
}

a:hover,
a:focus {
  border-color: black;
  outline: none;
}

@keyframes rotate-out {
  from {
    rotate: 0deg x;
  }

  to {
    rotate: 90deg x;
  }
}

@keyframes rotate-in {
  from {
    rotate: -90deg x;
  }

  to {
    rotate: 0deg x;
  }
}

@keyframes fade-out {
  from {
    opacity: 1;
  }

  to {
    opacity: 0;
  }
}

@keyframes fade-in {
  from {
    opacity: 0;
  }

  to {
    opacity: 1;
  }
}
```

```css live-sample___element-scoped-nested
.wrapper {
  display: flex;
  gap: 20px;
  view-transition-name: wrapper;
}

.one {
  background-color: orange;
}

.two {
  background-color: green;
}
```

We also apply different animations to the general old and new transition pseudo-elements, and then separate animations to the `wrapper` old and new transition pseudo-elements:

```css live-sample___element-scoped-nested
::view-transition-old(*) {
  animation: rotate-out 0.3s 1 both linear;
}

::view-transition-new(*) {
  animation: rotate-in 0.3s 0.3s 1 both linear;
}

::view-transition-old(wrapper) {
  animation: fade-out 0.3s 1 both linear;
}

::view-transition-new(wrapper) {
  animation: fade-in 0.3s 0.3s 1 both linear;
}
```

We have hidden the rest of the CSS for brevity.

### JavaScript

The JavaScript is similar to the first example, except that here two element-scoped view transitions run concurrently each time a link is clicked. The first one toggles the text of the link between "Standard" and "Alternative" (via the `toggleText()` function), and the second one swaps the position of the two lists inside the DOM (via the `togglePosition()` function). As before, we've included feature detection code, so the example still works in browsers that don't support `Element.startViewTransition()`.

```js live-sample___element-scoped-nested
const lists = document.querySelectorAll("ul");
const wrapper = document.querySelector(".wrapper");

lists.forEach((list) => {
  list.addEventListener("click", handleClick);
});

function handleClick(e) {
  function toggleText() {
    if (e.target.textContent === "Standard") {
      e.target.textContent = "Alternative";
    } else {
      e.target.textContent = "Standard";
    }
  }
  function togglePosition() {
    if (lists[0].nextElementSibling === lists[1]) {
      wrapper.insertBefore(lists[1], lists[0]);
    } else {
      wrapper.insertBefore(lists[0], lists[1]);
    }
  }
  if (e.target.tagName === "A") {
    if (!e.target.startViewTransition) {
      toggleText();
      togglePosition();
      return;
    }

    e.target.startViewTransition(() => {
      toggleText();
    });
    wrapper.startViewTransition(() => {
      togglePosition();
    });
  }
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API/Using_element-scoped)

Click the text inside any box. Note how the text toggle and the list swap happen simultaneously - both nested transitions run at the same time without interfering with one another.

## Querying active view transitions

The following properties enable you to query active element-scoped view transitions:

- [ViewTransition.transitionRoot](https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/transitionRoot): Returns a reference to the root element of the view transition's scope.
- [Element.activeViewTransition](https://developer.mozilla.org/en-US/docs/Web/API/Element/activeViewTransition): Returns a reference to an element's active `ViewTransition`, if one exists.

For example, if you want to process the animations active on an element in some way during a transition, you can access them using `transitionRoot`:

```js
function processAnimations(transition) {
  const anims = transition.transitionRoot.getAnimations();
  // ...
}

// ...

const transition = el.startViewTransition();
transition.ready.then(() => processAnimations(transition));
```

## See also

- [View Transition API](Web-API-View_Transition_API--5fc7f2d06c.md)
- [Run concurrent and nested view transitions with element-scoped view transitions](https://developer.chrome.com/docs/css-ui/view-transitions/element-scoped-view-transitions) on developer.chrome.com
