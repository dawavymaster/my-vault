---
title: MDN — Using the Popover API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Popover_API/Using
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e969228f53622bb037918ed87e3ad33a9a308509598e0b33d884a2ee5cc407c2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 4419
---

# MDN — Using the Popover API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Inset properties](../glossary/Glossary-Inset_properties--f13a06a25a.md) · [Customizable select elements](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md) · [Document: querySelectorAll() method](Web-API-Document-querySelectorAll--02146c012d.md) · [Element: blur event](Web-API-Element-blur_event--6ff9d8d26b.md) · [Element: mouseout event](Web-API-Element-mouseout_event--32527dfa98.md) · [Element: requestFullscreen() method](Web-API-Element-requestFullscreen--3504e4d927.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Popover_API/Using) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/popover_api/using/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/popover_api/using/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — Popover API](https://developer.mozilla.org/en-US/docs/Web/API/Popover_API/Using)

The **Popover API** provides developers with a standard, consistent, flexible mechanism for displaying popover content on top of other page content. Popover content can be controlled either declaratively using HTML attributes, or via JavaScript. This article provides a detailed guide to using all of its features.

## Creating declarative popovers

In its simplest form, a popover is created by adding the [`popover`](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) attribute to the element that you want to contain your popover content. An `id` is also needed to associate the popover with its controls.

```html
<div id="mypopover" popover>Popover content</div>
```

> [!NOTE]
> Setting the `popover` attribute with no value is equivalent to setting `popover="auto"`.

Adding this attribute causes the element to be hidden on page load by having [display: none](https://developer.mozilla.org/en-US/docs/Web/CSS/display) set on it. To show/hide the popover, you need to add at least one control button (also known as the popover **invoker**). You can set a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) (or [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) of `type="button"`) as a popover control button by giving it a [`popovertarget`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) attribute, the value of which should be the ID of the popover to control:

```html
<button popovertarget="mypopover">Toggle the popover</button>
<div id="mypopover" popover>Popover content</div>
```

The default behavior is for the button to be a toggle button — pressing it repeatedly will toggle the popover between showing and hidden.

If you want to change that behavior, you can use the [`popovertargetaction`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) attribute — this takes a value of `"hide"`, `"show"`, or `"toggle"`. For example, to create separate show and hide buttons, you could do this:

```html
<button popovertarget="mypopover" popovertargetaction="show">
  Show popover
</button>
<button popovertarget="mypopover" popovertargetaction="hide">
  Hide popover
</button>
<div id="mypopover" popover>Popover content</div>
```

You can see how the previous code snippet renders in our [Basic declarative popover example](https://mdn.github.io/dom-examples/popover-api/basic-declarative/) ([source](https://github.com/mdn/dom-examples/tree/main/popover-api/basic-declarative)).

> [!NOTE]
> If the `popovertargetaction` attribute is omitted, `"toggle"` is the default action that will be performed by a control button.

When a popover is shown, it has `display: none` removed from it and it is put into the [top layer](https://developer.mozilla.org/en-US/docs/Glossary/top%20layer) so it will sit on top of all other page content.

### `command` and `commandfor`

The [`commandfor`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) and [`command`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) attributes provide very similar functionality to `popovertarget` and `popovertargetaction`, but with a more general design aimed at providing other functionality beyond popover commands, including custom commands.

The previous code snippet could be rewritten like this:

```html live-sample___command-commandfor
<button commandfor="mypopover" command="show-popover">Show popover</button>
<button commandfor="mypopover" command="hide-popover">Hide popover</button>
<div id="mypopover" popover>Popover content</div>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Popover_API/Using)

## auto state, and "light dismiss"

When a popover element is set with `popover` or `popover="auto"` as shown above, it is said to have **auto state**. The important behaviors to note about auto state are:

- The popover can be "light dismissed" — this means that you can hide the popover by clicking outside it.
- The popover can also be closed, using browser-specific mechanisms such as pressing the <kbd>Esc</kbd> key.
- Usually, only one `auto` popover can be shown at a time — showing a second popover when one is already shown will hide the first one. The exception to this rule is when you have nested auto popovers. See the [Nested popovers](#nested_popovers) section for more details.

> [!NOTE]
> `popover="auto"` popovers are also dismissed by successful [HTMLDialogElement.showModal()](Web-API-HTMLDialogElement-showModal--120b4d756c.md) and [Element.requestFullscreen()](Web-API-Element-requestFullscreen--3504e4d927.md) calls on other elements in the document. Bear in mind however that calling these methods on a shown popover will result in failure because those behaviors don't make sense on an already-shown popover. You can however call them on an element with the `popover` attribute that isn't currently being shown.

Auto state is useful when you only want to show a single popover at once. Perhaps you have multiple teaching UI messages that you want to show, but don't want the display to start getting cluttered and confusing, or perhaps you are showing status messages where the new status overrides any previous status.

You can see the behavior described above in action in our [Multiple auto popovers example](https://mdn.github.io/dom-examples/popover-api/multiple-auto/) ([source](https://github.com/mdn/dom-examples/tree/main/popover-api/multiple-auto)). Try light dismissing the popovers after they are shown, and see what happens when you try to show both at the same time.

## Popover accessibility features

When a relationship is established between a popover and its control (invoker) via the `popovertarget` attribute, the API automatically makes two other changes to the environment to allow keyboard and assistive technology (AT) users to more easily interact with the popover:

- When the popover is shown, the keyboard focus navigation order is updated so that the popover is next in the sequence: for example, when a button is pressed to show a popover, any buttons inside the popover will be next in the tabbing order (will be focused by pressing the <kbd>Tab</kbd> key). Conversely, when closing the popover via the keyboard (usually via the <kbd>Esc</kbd> key), focus is shifted back to the invoker.
- To allow AT such as screen readers to make sense of the relationship between the invoker and the popover, an implicit [`aria-details`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-details--57f78f3e94.md) and [`aria-expanded`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-expanded--f570bf8730.md) relationship is set up between them.

Setting up a relationship between a popover and its control in this manner also creates an implicit anchor reference between the two — see [Popover anchor positioning](#popover_anchor_positioning) for more details.

## Other ways to set up a popover-invoker relationship

You can set up a popover-invoker relationship in other ways, in addition to using the `popovertarget` attribute:

- Using the `source` option of the [HTMLElement.showPopover()](Web-API-HTMLElement-showPopover--9377b18059.md) or [HTMLElement.togglePopover()](Web-API-HTMLElement-togglePopover--636d3c3c92.md) methods. Bear in mind that in this case, only the focus navigation order changes are made, not the implicit ARIA relationship. This is because the `source` option can be set to any kind of element, not just `<button>` elements, and it cannot be guaranteed that the relationship would make sense.
- Between a [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element and its dropdown picker, when opting it into [customizable select element](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md) functionality via the [appearance](../web-css/Web-CSS-Reference-Properties-appearance--57c927fd1b.md) property `base-select` value. In this case, an implicit popover-invoker relationship is created between the two.

## Using manual popover state

One alternative to auto state is **manual state**, achieved by setting `popover="manual"` on your popover element:

```html
<div id="mypopover" popover="manual">Popover content</div>
```

In this state:

- The popover cannot be "light dismissed", although declarative show/hide/toggle buttons (as seen earlier) will still work.
- Multiple independent popovers can be shown simultaneously.

You can see this behavior in action in our [Multiple manual popovers example](https://mdn.github.io/dom-examples/popover-api/multiple-manual/) ([source](https://github.com/mdn/dom-examples/tree/main/popover-api/multiple-manual)).

## The `beforetoggle` and `toggle` events

You can respond to a popover being shown or hidden using the [`beforetoggle`](Web-API-HTMLElement-beforetoggle_event--4c603a107e.md) and [`toggle`](Web-API-HTMLElement-toggle_event--dcf21abbcc.md) events:

- `beforetoggle` is fired just before a popover is shown or hidden. This can be used for example to prevent the popover being shown or hidden (using [Event.preventDefault()](Web-API-Event-preventDefault--09dc14c50e.md)), to add animation classes to a popover to animate it, or to clean up the state of a popover after it has been used.
- `toggle` is fired just after a popover is shown or hidden. This is generally used to run other code in response to a popover toggle state changing.

Both of these events have a [ToggleEvent](Web-API-ToggleEvent--67b61de916.md) event object. This event has the following features in addition to those inherited from the default [Event](Web-API-Event--dafe6b375e.md) object:

- The [oldState](https://developer.mozilla.org/en-US/docs/Web/API/ToggleEvent/oldState) and [newState](https://developer.mozilla.org/en-US/docs/Web/API/ToggleEvent/newState) properties indicate which state the popover has just transitioned from and to, allowing you to respond specifically to a popover opening or closing.
- The [source](Web-API-ToggleEvent-source--ffdd2eb1d8.md) property contains a reference to the HTML popover control element that initiated the toggle, allowing you to run different code in response to the toggle event depending on which control initiated it.

Typical usage might look something like this:

```js
const popover = document.getElementById("mypopover");

popover.addEventListener("toggle", (e) => {
  console.log(e.newState);
});
```

Note that calling [showPopover()](Web-API-HTMLElement-showPopover--9377b18059.md), [hidePopover()](Web-API-HTMLElement-hidePopover--735bc09ab5.md), or [togglePopover()](Web-API-HTMLElement-togglePopover--636d3c3c92.md) from within a `beforetoggle` event listener while another popover is already being shown or hidden is not permitted, and will throw an `InvalidStateError` `DOMException`.

See the previous reference links for more information and examples.

## Showing popovers via JavaScript

You can also control popovers using a JavaScript API.

The [HTMLElement.popover](Web-API-HTMLElement-popover--52e6c6a3d6.md) property can be used to get or set the [`popover`](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) attribute. This can be used to create a popover via JavaScript, and is also useful for feature detection. For example:

```js
function supportsPopover() {
  return Object.hasOwn(HTMLElement.prototype, "popover");
}
```

Similarly:

- [HTMLButtonElement.popoverTargetElement](Web-API-HTMLButtonElement-popoverTargetElement--5d349b39f0.md) and [HTMLInputElement.popoverTargetElement](Web-API-HTMLInputElement-popoverTargetElement--a22828410b.md) provide an equivalent to the [`popovertarget`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) attribute, allowing you to set up the control button(s) for a popover, although the property value taken is a reference to the popover DOM element to control.
- [HTMLButtonElement.popoverTargetAction](Web-API-HTMLButtonElement-popoverTargetAction--580de7ffba.md) and [HTMLInputElement.popoverTargetAction](Web-API-HTMLInputElement-popoverTargetAction--61a07f2c04.md) provide an equivalent to the [`popovertargetaction`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) global HTML attribute, allowing you to specify the action taken by a control button.

Putting these three together, you can programmatically set up a popover and its control button, like so:

```js
const popover = document.getElementById("mypopover");
const toggleBtn = document.getElementById("toggleBtn");

const popoverSupported = supportsPopover();

if (popoverSupported) {
  popover.popover = "auto";
  toggleBtn.popoverTargetElement = popover;
  toggleBtn.popoverTargetAction = "toggle";
} else {
  toggleBtn.style.display = "none";
}
```

You also have several methods to control showing and hiding:

- [HTMLElement.showPopover()](Web-API-HTMLElement-showPopover--9377b18059.md) to show a popover.
- [HTMLElement.hidePopover()](Web-API-HTMLElement-hidePopover--735bc09ab5.md) to hide a popover.
- [HTMLElement.togglePopover()](Web-API-HTMLElement-togglePopover--636d3c3c92.md) to toggle a popover.

For example, you might want to provide the ability to toggle a help popover on and off by clicking a button or pressing a particular key on the keyboard. The first one could be achieved declaratively, or you could do it using JavaScript as shown above.

For the second one, you could create an event handler that programs two separate keys — one to open the popover and one to close it again:

```js
document.addEventListener("keydown", (event) => {
  if (event.key === "h") {
    if (popover.matches(":popover-open")) {
      popover.hidePopover();
    }
  }

  if (event.key === "s") {
    if (!popover.matches(":popover-open")) {
      popover.showPopover();
    }
  }
});
```

This example uses [Element.matches()](https://developer.mozilla.org/en-US/docs/Web/API/Element/matches) to programmatically check whether a popover is currently showing. The [:popover-open](https://developer.mozilla.org/en-US/docs/Web/CSS/:popover-open) pseudo-class matches only popovers that are currently being shown. This is important to avoid the errors that are thrown if you try to show an already-shown popover, or hide an already-hidden popover.

Alternatively, you could program a single key to show _and_ hide the popover like this:

```js
document.addEventListener("keydown", (event) => {
  if (event.key === "h") {
    popover.togglePopover();
  }
});
```

See our [Toggle help UI example](https://mdn.github.io/dom-examples/popover-api/toggle-help-ui/) ([source](https://github.com/mdn/dom-examples/tree/main/popover-api/toggle-help-ui)) to see the popover JavaScript properties, feature detection, and `togglePopover()` method in action.

## Nested popovers

There is an exception to the rule about not displaying multiple auto popovers at once — when they are nested inside one another. In such cases, multiple popovers are allowed to both be open at the same time, due to their relationship with each other. This pattern is supported to enable use cases such as nested popover menus.

There are three different ways to create nested popovers:

1. Direct DOM descendants:

   ```html
   <div popover>
     Parent
     <div popover>Child</div>
   </div>
   ```

2. Via invoking/control elements:

   ```html
   <div popover>
     Parent
     <button popovertarget="foo">Click me</button>
   </div>

   <div popover id="foo">Child</div>
   ```

3. Via the `anchor` attribute:

   ```html
   <div popover id="foo">Parent</div>

   <div popover anchor="foo">Child</div>
   ```

> [!NOTE]
> An `auto` popover cannot have a `hint` popover as its parent in the `auto` [popover stack](#popover_openclose_interaction_rules) (though it can nest `auto` popovers or `hint` popovers).
> If an `auto` popover is structurally nested within a `hint` popover — for example, the `auto` is a DOM descendant of the hint, or its invoker sits inside the hint — the browser automatically downgrades the `auto` popover's effective type to `hint`, and it is treated as such.

See our [Nested popover menu example](https://mdn.github.io/dom-examples/popover-api/nested-popovers/) ([source](https://github.com/mdn/dom-examples/tree/main/popover-api/nested-popovers)) for an example. You'll notice that quite a few event handlers have been used to display and hide the subpopover appropriately during mouse and keyboard access, and also to hide both menus when an option is selected from either. Depending on how you handle loading of new content, either in an SPA or multi-page website, some or all of these may not be necessary, but they have been included in this demo for illustrative purposes.

### Creating the sub-menus with `popover="auto"`

The popup sub-menus are created declaratively, using `auto` popovers.

First, the control buttons:

```html
<section id="button-bar">
  <button popovertarget="submenu-1" popovertargetaction="toggle" id="menu-1">
    Menu A
  </button>

  <button popovertarget="submenu-2" popovertargetaction="toggle" id="menu-2">
    Menu B
  </button>

  <button popovertarget="submenu-3" popovertargetaction="toggle" id="menu-3">
    Menu C
  </button>
</section>
```

Now, the popovers themselves:

```html
<div id="submenu-1" popover="auto">
  <button>Option A</button><br /><button>Option B</button>
</div>
<div id="submenu-2" popover="auto">
  <button>Option A</button><br /><button>Option B</button>
</div>
<div id="submenu-3" popover="auto">
  <button>Option A</button><br /><button>Option B</button>
</div>
```

## Using "hint" popover state

There is a third type of popover you can create — **hint popovers**, designated by setting `popover="hint"` on your popover element.
They can be light dismissed and will respond to close requests.

`hint` popovers do not close `auto` popovers when they are displayed, but will close other `hint` popovers that are not its ancestors in the [hint stack](#popover_openclose_interaction_rules).
The reverse is also true: closing an `auto` popover by pressing <kbd>Esc</kbd> or light-dismiss does not affect `hint` popovers unless they are descendants of the closed auto popover.

This is useful for situations where, for example, you have toolbar buttons that can be pressed to show UI popovers, but you also want to reveal tooltips when the buttons are hovered without closing the UI popovers.

`hint` popovers tend to be shown and hidden in response to non-click JavaScript events such as [`mouseover`](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseover_event)/[`mouseout`](Web-API-Element-mouseout_event--32527dfa98.md) and [`focus`](https://developer.mozilla.org/en-US/docs/Web/API/Element/focus_event)/[`blur`](Web-API-Element-blur_event--6ff9d8d26b.md).
Note that you might also click a button to open a `hint` popover, but the click will light-dismiss any `auto` popovers that the button is outside of (which is not likely to be your intent).

See our [popover hint demo](https://mdn.github.io/dom-examples/popover-api/popover-hint/) ([source](https://github.com/mdn/dom-examples/tree/main/popover-api/popover-hint)) for an example that behaves exactly as described above. The demo features a button bar; when pressed, the buttons show `auto` popup sub-menus inside which further options can be selected. However, when hovered over or focused, the buttons also show tooltips (`hint` popovers) to give the user an idea of what each button does, which do not hide a currently-showing sub-menu.

In the below sections, we'll walk through all the important parts of the code.

> [!NOTE]
> You _can_ use `hint` popovers alongside `manual` popovers, although there is not really much of a reason to. They are designed to circumvent some of the limitations of `auto` popovers, enabling use cases like the one detailed in this section.
>
> Note also that `popover="hint"` falls back to `popover="manual"` in unsupporting browsers.

> [!NOTE]
> There is a related feature — **interest invokers** — that can be used to create hover/focus popover functionality conveniently and consistently, without requiring JavaScript. Check out [Using interest invokers](Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md) to learn more.

### Creating the tooltips with `popover="hint"`

The sub-menu popovers work fine as they are, opening when the toolbar buttons are pressed, but how do we also show tooltips on button hover/focus? First, we create the tooltips in HTML, using `hint` popovers:

```html
<div id="tooltip-1" class="tooltip" popover="hint">Tooltip A</div>
<div id="tooltip-2" class="tooltip" popover="hint">Tooltip B</div>
<div id="tooltip-3" class="tooltip" popover="hint">Tooltip C</div>
```

> [!NOTE]
> In the demo [source code](https://github.com/mdn/dom-examples/tree/main/popover-api/popover-hint), the tooltips are nested inside the popover control buttons. This is because it provides a better fallback in browsers that don't support CSS anchor positioning — the `hint` popovers appear next to their associated control buttons rather than somewhere else entirely.

To control the showing/hiding, we need to use JavaScript. First of all, we grab references to the `hint` popovers and the control buttons in two separate [NodeList](Web-API-NodeList--2c2c092e66.md)s using [Document.querySelectorAll()](Web-API-Document-querySelectorAll--02146c012d.md):

```js
const tooltips = document.querySelectorAll(".tooltip");
const btns = document.querySelectorAll("#button-bar button");
```

Next, we create a function, `addEventListeners()`, which sets four event listeners (via [EventTarget.addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md)) on a given [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md), chosen by grabbing the `<button>` at a specific index value of the `btns` `NodeList`. The functions act on the `hint` popover at the same index value of the `tooltips` `NodeList`, allowing us to keep the buttons and the tooltips in sync — showing/hiding the correct tooltip when a button is interacted with.

The event listeners [show](Web-API-HTMLElement-showPopover--9377b18059.md) the popover on [`mouseover`](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseover_event) and [`focus`](https://developer.mozilla.org/en-US/docs/Web/API/Element/focus_event), and [hide](Web-API-HTMLElement-hidePopover--735bc09ab5.md) the popover on [`mouseout`](Web-API-Element-mouseout_event--32527dfa98.md) and [`blur`](Web-API-Element-blur_event--6ff9d8d26b.md), meaning that the tooltips can be accessed via mouse and keyboard.

```js
function addEventListeners(i) {
  btns[i].addEventListener("mouseover", () => {
    tooltips[i].showPopover({ source: btns[i] });
  });

  btns[i].addEventListener("mouseout", () => {
    tooltips[i].hidePopover();
  });

  btns[i].addEventListener("focus", () => {
    tooltips[i].showPopover({ source: btns[i] });
  });

  btns[i].addEventListener("blur", () => {
    tooltips[i].hidePopover();
  });
}
```

Finally, we use a [`for`](../web-javascript/Web-JavaScript-Reference-Statements-for--16c4536db3.md) loop to iterate through the `<button>` elements in the `btns` `NodeList`, calling our `addEventListeners()` function for each one so that all of them have the desired event listeners set.

```js
for (let i = 0; i < btns.length; i++) {
  addEventListeners(i);
}
```

## Popover open/close interaction rules

The browser maintains two independent stacks of open popovers: an **auto stack** for `auto` popovers, and a **hint stack** for `hint` popovers.
When a popover is shown it is pushed onto the appropriate stack; when it is hidden, the browser walks back down that stack, closing any descendant popovers on that stack first.
Because the two stacks are separate, operations on one do not automatically affect the other.

A few specific rules for how popovers interact that derive from this specification are:

- Showing a `hint` popover does not close `auto` popovers.
- Showing a `hint` popover closes other `hint` popovers, except those that are its ancestors in the hint stack.
- Clicking outside a popover light-dismisses all open `auto` and `hint` popovers that are not its ancestor.
- Hiding an `auto` popover does not close `hint` popovers that are not its descendants.
- Showing an `auto` popover as a child of a `hint` popover downgrades the `auto` popover to `hint`.
- Showing a popover while another is in the process of being shown or hidden is not permitted.

Note that `manual` popovers do not participate in either stack — they are shown and hidden independently and do not affect auto or hint popovers.

## Styling popovers

This section covers some CSS selection and positioning techniques relevant to popovers.

### Selecting popovers

You can select all popovers with a simple attribute selector:

```css
[popover] {
  /* Declarations here */
}
```

Alternatively, you can select a specific popover type by including a value in the attribute selector:

```css
[popover="auto"] {
  /* Declarations here */
}
```

You can select only popovers that are showing using the [:popover-open](https://developer.mozilla.org/en-US/docs/Web/CSS/:popover-open) pseudo-class:

```css
:popover-open {
  /* Declarations here */
}
```

### Styling the popover backdrop

The [::backdrop](../web-css/Web-CSS-Reference-Selectors--backdrop--aedba70b25.md) pseudo-element is a full-screen element placed directly behind showing popover elements in the [top layer](https://developer.mozilla.org/en-US/docs/Glossary/top%20layer), allowing effects to be added to the page content behind the popover(s) if desired. You might for example want to blur out the content behind the popover to help focus the user's attention on it:

```css
::backdrop {
  backdrop-filter: blur(3px);
}
```

See our [Popover blur background example](https://mdn.github.io/dom-examples/popover-api/blur-background/) ([source](https://github.com/mdn/dom-examples/tree/main/popover-api/blur-background)) for an idea of how this renders.

### Positioning popovers

When looking at the first couple of examples linked at the start of the article, you may have noticed that the popovers appear in the middle of the viewport, wrap their content, and have a black border. This is the default styling, achieved using the following rule in the UA stylesheet:

```css
[popover] {
  position: fixed;
  inset: 0;
  width: fit-content;
  height: fit-content;
  margin: auto;
  border: solid;
  padding: 0.25em;
  overflow: auto;
  color: CanvasText;
  background-color: Canvas;
}
```

To apply custom sizing and position the popover somewhere else, you could override the above styles with something like this:

```css
:popover-open {
  width: 200px;
  height: 100px;
  position: absolute;
  inset: unset;
  bottom: 5px;
  right: 5px;
  margin: 0;
}
```

You can see an isolated example of this in our [Popover positioning example](https://mdn.github.io/dom-examples/popover-api/popover-positioning/) ([source](https://github.com/mdn/dom-examples/tree/main/popover-api/popover-positioning)).

### Popover anchor positioning

There is another useful positioning option that the Popover API provides. If you want to position a popover relative to its invoker rather than the viewport or a positioned ancestor, you can take advantage of the fact that popovers and their invokers have an **implicit anchor reference**.

[Associating any kind of popover with its invoker](#other_ways_to_set_up_a_popover-invoker_relationship) creates an implicit anchor reference between the two. This causes the invoker to become the popover's **anchor element**, meaning that you can position the popover relative to it using [CSS anchor positioning](../web-css/Web-CSS-Guides-Anchor_positioning--91b2a2291b.md).

Because the association between the popover and the invoker is implicit, you do not need to name the anchor using [anchor-name](../web-css/Web-CSS-Reference-Properties-anchor-name--195dfaa3b3.md). The implicit anchor is adopted automatically when you position the popover with [position-area](../web-css/Web-CSS-Reference-Properties-position-area--7fb5a4269b.md). However, if you position it using [anchor()](../web-css/Web-CSS-Reference-Values-anchor--2ea48a8528.md) or `anchor-center`, `position-anchor: auto` is required to opt in. The initial value of [position-anchor](../web-css/Web-CSS-Reference-Properties-position-anchor--89b7aaeb70.md) is `normal`, which behaves as `none` while `position-area` is `none`.

For example, you could use a combination of an `anchor()` function value set on an [inset property](https://developer.mozilla.org/en-US/docs/Glossary/inset%20properties), and an `anchor-center` value set on an alignment property:

```css
.my-popover {
  margin: 0;
  position-anchor: auto;
  top: calc(anchor(bottom) + 10px);
  justify-self: anchor-center;
}
```

Or you could use a [position-area](../web-css/Web-CSS-Reference-Properties-position-area--7fb5a4269b.md) property:

```css
.my-popover {
  position-area: top;
}
```

When using `anchor()` and `anchor-center` to position popovers, be aware that [the default styles for popovers](https://html.spec.whatwg.org/multipage/rendering.html#flow-content-3:~:text=%5Bpopover%5D%20%7B) may conflict with the position you're trying to achieve. The usual culprit is the default style for [margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md) (`auto`); it's advisable to set the popover's `margin` to `0`, or a positive `<length>` if you want to create some space between the positioned element and the anchor, so that your positioning works as expected. You can see an example in the first code snippet in this section.

This is not an issue with popovers positioned with [position-area](../web-css/Web-CSS-Reference-Properties-position-area--7fb5a4269b.md) because the used value of `auto` margin (and [inset](../glossary/Glossary-Inset_properties--f13a06a25a.md)) properties resolves to `0` on any element that has a `position-area` value set other than `none`.

See [Using CSS anchor positioning](../web-css/Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) for more details on associating anchor and positioned elements, and positioning elements relative to their anchor.

> [!NOTE]
> For an example that uses this implicit association, see our [popover hint demo](https://mdn.github.io/dom-examples/popover-api/popover-hint/) ([source](https://github.com/mdn/dom-examples/tree/main/popover-api/popover-hint)). If you check out the CSS code, you'll see implicit association examples using both `position-area` and `anchor()`/`anchor-center`.

> [!NOTE]
> If you want to remove the implicit anchor reference to stop the popover from being anchored to its invoker, you can do so by setting the `position-anchor` property of the popover to `none`, or to an anchor name that doesn't exist in the current document, such as `--not-an-anchor-name`. See also [removing an anchor association](../web-css/Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md).

## Animating popovers

Popovers are set to `display: none;` when hidden and `display: block;` when shown, as well as being removed from / added to the [top layer](https://developer.mozilla.org/en-US/docs/Glossary/top%20layer) and the [accessibility tree](../web-performance/Web-Performance-Guides-How_browsers_work--b1ce4900f0.md). Therefore, for popovers to be animated, the [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) property needs to be animatable. [Supporting browsers](../web-css/Web-CSS-Reference-Properties-display--50b77cc262.md) animate `display` with a variation on the [discrete animation type](../web-css/Web-CSS-Guides-Animations-Animatable_properties--f5d2a1b98f.md). Specifically, the browser will flip between `none` and another value of `display` so that the animated content is shown for the entire animation duration. So, for example:

- When animating `display` from `none` to `block` (or another visible `display` value), the value will flip to `block` at `0%` of the animation duration so it is visible throughout.
- When animating `display` from `block` (or another visible `display` value) to `none`, the value will flip to `none` at `100%` of the animation duration so it is visible throughout.

> [!NOTE]
> When animating using [CSS transitions](../web-css/Web-CSS-Guides-Transitions--20447be368.md), [`transition-behavior: allow-discrete`](../web-css/Web-CSS-Reference-Properties-transition-behavior--9d63e930b9.md) needs to be set to enable the above behavior. When animating with [CSS animations](../web-css/Web-CSS-Guides-Animations--e40e6db0ad.md), the above behavior is available by default; an equivalent step is not required.

### Transitioning a popover

When animating popovers with CSS transitions, the following features are required:

- [@starting-style](../web-css/Web-CSS-Reference-At-rules--starting-style--09664ab03a.md) at-rule
  - : Provides a set of starting values for properties set on the popover that you want to transition from when it is first shown. This is needed to avoid unexpected behavior. By default, CSS transitions only occur when a property changes from one value to another on a visible element; they are not triggered on an element's first style update, or when the `display` type changes from `none` to another type.
- [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) property
  - : Add `display` to the transitions list so that the popover will remain as `display: block` (or another visible `display` value) for the duration of the transition, ensuring the other transitions are visible.
- [overlay](../web-css/Web-CSS-Reference-Properties-overlay--fddcab66ec.md) property
  - : Include `overlay` in the transitions list to ensure the removal of the popover from the top layer is deferred until the transition completes, again ensuring the transition is visible.
- [transition-behavior](../web-css/Web-CSS-Reference-Properties-transition-behavior--9d63e930b9.md) property
  - : Set `transition-behavior: allow-discrete` on the `display` and `overlay` transitions (or on the [transition](../web-css/Web-CSS-Reference-Properties-transition--5d723926a0.md) shorthand) to enable discrete transitions on these two properties that are not by default animatable.

Let's have a look at an example so you can see what this looks like:

#### HTML

The HTML contains a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element declared to be a popover via the global [`popover`](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) HTML attribute, and a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) element designated as the popover's display control:

```html
<button popovertarget="mypopover">Show the popover</button>
<div popover="auto" id="mypopover">I'm a Popover! I should animate.</div>
```

#### CSS

The two popover properties we want to transition are [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity) and [transform](../web-css/Web-CSS-Reference-Properties-transform--5b65cb0acf.md). We want the popover to fade in or out while growing or shrinking horizontally. To achieve this, we set a starting state for these properties on the hidden state of the popover element (selected with the `[popover]` [attribute selector](../web-css/Web-CSS-Reference-Selectors-Attribute_selectors--03a89582bc.md)) and an end state for the shown state of the popover (selected via the [:popover-open](https://developer.mozilla.org/en-US/docs/Web/CSS/:popover-open) pseudo-class). We also use the [transition](../web-css/Web-CSS-Reference-Properties-transition--5d723926a0.md) property to define the properties to animate and the animation's duration as the popover gets shown or hidden.

```css
html {
  font-family: "Helvetica", "Arial", sans-serif;
}

/* Transition for the popover itself */

[popover]:popover-open {
  opacity: 1;
  transform: scaleX(1);
}

[popover] {
  font-size: 1.2rem;
  padding: 10px;

  /* Final state of the exit animation */
  opacity: 0;
  transform: scaleX(0);

  transition:
    opacity 0.7s,
    transform 0.7s,
    overlay 0.7s allow-discrete,
    display 0.7s allow-discrete;
  /* Equivalent to
  transition: all 0.7s allow-discrete; */
}

/* Needs to be after the previous [popover]:popover-open rule
to take effect, as the specificity is the same */
@starting-style {
  [popover]:popover-open {
    opacity: 0;
    transform: scaleX(0);
  }
}

/* Transition for the popover's backdrop */

[popover]::backdrop {
  background-color: transparent;
  transition:
    display 0.7s allow-discrete,
    overlay 0.7s allow-discrete,
    background-color 0.7s;
  /* Equivalent to
  transition: all 0.7s allow-discrete; */
}

[popover]:popover-open::backdrop {
  background-color: rgb(0 0 0 / 25%);
}

/* The nesting selector (&) cannot represent pseudo-elements
so this starting-style rule cannot be nested */

@starting-style {
  [popover]:popover-open::backdrop {
    background-color: transparent;
  }
}
```

As discussed earlier, we have also:

- Set a starting state for the `transition` inside the `@starting-style` block.
- Added `display` to the list of transitioned properties so that the animated element is visible (set to `display: block`) throughout the popover's entry and exit animations. Without this, the exit animation would not be visible; in effect, the popover would just disappear.
- Added `overlay` to the list of transitioned properties to make sure that the removal of the element from the top layer is deferred until the animation has been completed. The effect of this may not be noticeable for basic animations such as this one, but in more complex cases, omitting this property can result in the element being removed from the overlay before the transition completes.
- Set `allow-discrete` on both properties in the above transitions to enable [discrete transitions](../web-css/Web-CSS-Guides-Animations-Animatable_properties--f5d2a1b98f.md).

You'll note that we've also included a transition on the [::backdrop](../web-css/Web-CSS-Reference-Selectors--backdrop--aedba70b25.md) appearing behind the popover when it opens, providing a nice darkening animation.

#### Result

The code renders as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Popover_API/Using)

> [!NOTE]
> Because popovers change from `display: none` to `display: block` each time they are shown, the popover transitions from its `@starting-style` styles to its `[popover]:popover-open` styles every time the entry transition occurs. When the popover closes, it transitions from its `[popover]:popover-open` state to the default `[popover]` state.
>
> It is possible for the style transition on entry and exit to be different in such cases. See our [Demonstration of when starting styles are used](../web-css/Web-CSS-Reference-At-rules--starting-style--09664ab03a.md) example for a proof of this.

### A popover keyframe animation

When animating a popover with CSS keyframe animations, there are some differences to note:

- You don't provide a `@starting-style`; you include your "to" and "from" `display` values in keyframes.
- You don't explicitly enable discrete animations; there is no equivalent to `allow-discrete` inside keyframes.
- You don't need to set `overlay` inside keyframes either; the `display` animation handles the animation of the popover from shown to hidden.

Let's look at an example.

#### HTML

The HTML contains a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element declared as a popover, and a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) element designated as the popover's display control:

```html
<button popovertarget="mypopover">Show the popover</button>
<div popover="auto" id="mypopover">I'm a Popover! I should animate.</div>
```

#### CSS

We have defined keyframes that specify the desired entry and exit animations, and an entry animation for the backdrop only. Note that it wasn't possible to animate the backdrop fade out — the backdrop is immediately removed from the DOM when the popover is closed, so there is nothing to animate.

```css
html {
  font-family: "Helvetica", "Arial", sans-serif;
}

[popover] {
  font-size: 1.2rem;
  padding: 10px;
  animation: fade-out 0.7s ease-out;
}

[popover]:popover-open {
  animation: fade-in 0.7s ease-out;
}

[popover]:popover-open::backdrop {
  animation: backdrop-fade-in 0.7s ease-out forwards;
}

/* Animation keyframes */

@keyframes fade-in {
  0% {
    opacity: 0;
    transform: scaleX(0);
  }

  100% {
    opacity: 1;
    transform: scaleX(1);
  }
}

@keyframes fade-out {
  0% {
    opacity: 1;
    transform: scaleX(1);
    /* display needed on the closing animation to keep the popover
    visible until the animation ends */
    display: block;
  }

  100% {
    opacity: 0;
    transform: scaleX(0);
    /* display: none not required here because it is the default value
    for a closed popover, but including it so the behavior is clear */
    display: none;
  }
}

@keyframes backdrop-fade-in {
  0% {
    background-color: transparent;
  }

  100% {
    background-color: rgb(0 0 0 / 25%);
  }
}
```

#### Result

The code renders as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Popover_API/Using)

## See also

- Collection of [Popover API examples](https://mdn.github.io/dom-examples/popover-api/)
