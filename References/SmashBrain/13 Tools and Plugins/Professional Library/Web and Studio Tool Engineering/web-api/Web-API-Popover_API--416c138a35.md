---
title: MDN — Popover API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Popover_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8cf94987d3b729729753b6600baec32f13ebf37de0066a4ce0c98ecc0e4c4dcf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1060
---

# MDN — Popover API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLAnchorElement](Web-API-HTMLAnchorElement--788be217c9.md) · [HTMLAreaElement](Web-API-HTMLAreaElement--85e0a80794.md) · [HTMLButtonElement](Web-API-HTMLButtonElement--784a9da456.md) · [HTMLButtonElement: popoverTargetAction property](Web-API-HTMLButtonElement-popoverTargetAction--580de7ffba.md) · [HTMLButtonElement: popoverTargetElement property](Web-API-HTMLButtonElement-popoverTargetElement--5d349b39f0.md) · [HTMLElement: beforetoggle event](Web-API-HTMLElement-beforetoggle_event--4c603a107e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Popover_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/popover_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/popover_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.HTMLElement.popover', 'api.HTMLElement.beforetoggle_event.popover_elements', 'api.HTMLElement.toggle_event.popover_elements']`

## Reference text

[MDN DefaultAPISidebar — Popover API](https://developer.mozilla.org/en-US/docs/Web/API/Popover_API)

The **Popover API** provides developers with a standard, consistent, flexible mechanism for displaying popover content on top of other page content. Popover content can be controlled either using HTML attributes, or via JavaScript.

## Concepts and usage

A very common pattern on the web is to show content over the top of other content, drawing the user's attention to specific important information or actions that need to be taken. This content can take several different names — overlays, popups, popovers, dialogs, etc. We will refer to them as popovers through the documentation. Generally speaking, these can be:

- **modal**, meaning that while a popover is being shown, the rest of the page is rendered non-interactive until the popover is actioned in some way (for example an important choice is made).
- **non-modal**, meaning that the rest of the page can be interacted with while the popover is being shown.

Popovers created using the Popover API are always non-modal. If you want to create a modal popover, a [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) element is the right way to go. There is significant overlap between the two — you might for example want to create a popover that persists, but control it using HTML. You can turn a `<dialog>` element into a popover (`<dialog popover>` is perfectly valid) if you want to combine popover control with dialog semantics.

Typical use cases for the popover API include user-interactive elements like action menus, custom "toast" notifications, form element suggestions, content pickers, or teaching UI.

You can create popovers in multiple ways:

- Via a set of new HTML attributes. A simple popover with a toggle button can be created using the following code:

  ```html
  <button popovertarget="mypopover">Toggle the popover</button>
  <div id="mypopover" popover>Popover content</div>
  ```

- Via a JavaScript API. For example, [HTMLElement.togglePopover()](Web-API-HTMLElement-togglePopover--636d3c3c92.md) can be used to toggle a popover between shown and hidden.

The Popover API also provides events to react to a popover being toggled and CSS features to aid in styling popovers. See [Using the popover API](Web-API-Popover_API-Using--289f850fee.md) for a detailed guide to the API.

A related feature — **interest invokers** — can be used to show popovers on hover/focus, without requiring JavaScript. Check out [Using interest invokers](Web-API-Popover_API-Using_interest_invokers--4daa59dc4d.md) to learn more.

## HTML attributes

- [`interestfor`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) *[experimental]*
  - : Defines an HTML [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md), [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md), or [area](../web-html/Web-HTML-Reference-Elements-area--c7ff5b173a.md) element, or an SVG [`<a>`](../web-svg/Web-SVG-Reference-Element-a--808a2fe716.md) element, as an interest invoker. Its value is the `id` of the target element, which will be affected in some way (normally shown or hidden) when interest is shown or lost on the invoker element.
- [`popover`](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md)
  - : A global attribute that turns an element into a popover element; takes a popover state (`"auto"`, `"hint"`, or `"manual"`) as its value.
- [`popovertarget`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md)
  - : Turns a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) or [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element into a popover control button; takes the ID of the popover element to control as its value.
- [`popovertargetaction`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md)
  - : Specifies the action to be performed (`"hide"`, `"show"`, or `"toggle"`) on the popover element being controlled by a control [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) or [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md).

## CSS features

- [::backdrop](../web-css/Web-CSS-Reference-Selectors--backdrop--aedba70b25.md)
  - : The `::backdrop` pseudo-element is a full-screen element placed directly behind popover elements, allowing effects to be added to the page content behind the popover(s) if desired (for example blurring it out).
- [interest-delay](../web-css/Web-CSS-Reference-Properties-interest-delay--ba11187246.md), [interest-delay-start](../web-css/Web-CSS-Reference-Properties-interest-delay-start--d0555177ac.md), and [interest-delay-end](../web-css/Web-CSS-Reference-Properties-interest-delay-end--93a4e7e992.md) *[experimental]*
  - : The `interest-delay` shorthand property and its related `interest-delay-start` and `interest-delay-end` longhands can be used to add a delay between the user showing or losing interest and the browser acting on that change.
- [:interest-source](../web-css/Web-CSS-Reference-Selectors--interest-source--5696e30f41.md) and [:interest-target](../web-css/Web-CSS-Reference-Selectors--interest-target--fb3a52daab.md)
  - : These selectors can be used to apply styles to the interest invoker and its associated target element, respectively, only when interest is indicated.
- [:popover-open](https://developer.mozilla.org/en-US/docs/Web/CSS/:popover-open)
  - : The `:popover-open` pseudo-class matches a popover element only when it is in the showing state — it can be used to style popover elements when they are showing.

## Interfaces

- [InterestEvent](https://developer.mozilla.org/en-US/docs/Web/API/InterestEvent) *[experimental]*
  - : The event object for the [interest](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/interest_event) and [loseinterest](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/loseinterest_event) events. This includes a `source` property that contains a reference to the associated interest invoker element.
- [ToggleEvent](Web-API-ToggleEvent--67b61de916.md)
  - : Represents an event that fires when a popover element is toggled between being shown and hidden. It is the event object for the [beforetoggle](Web-API-HTMLElement-beforetoggle_event--4c603a107e.md) and [toggle](Web-API-HTMLElement-toggle_event--dcf21abbcc.md) events, which fire on popovers when their state changes.

## Extensions to other interfaces

### Instance properties

- [interestForElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLButtonElement/interestForElement) *[experimental]*
  - : Gets or sets a reference to the element being targeted by an interest invoker. If an HTML or SVG interest invoker references a target element in its `interestfor` attribute, that element will be referenced in the equivalent DOM object's `interestForElement` property. Available on the [HTMLButtonElement](Web-API-HTMLButtonElement--784a9da456.md), [HTMLAnchorElement](Web-API-HTMLAnchorElement--788be217c9.md), [HTMLAreaElement](Web-API-HTMLAreaElement--85e0a80794.md), and [SVGAElement](Web-API-SVGAElement--9570012226.md) interfaces.
- [HTMLElement.popover](Web-API-HTMLElement-popover--52e6c6a3d6.md)
  - : Gets and sets an element's popover state via JavaScript (`"auto"`, `"hint"`, or `"manual"`), and can be used for feature detection. Reflects the value of the [`popover`](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) global HTML attribute.
- [HTMLButtonElement.popoverTargetElement](Web-API-HTMLButtonElement-popoverTargetElement--5d349b39f0.md) and [HTMLInputElement.popoverTargetElement](Web-API-HTMLInputElement-popoverTargetElement--a22828410b.md)
  - : Gets and sets the popover element being controlled by the control button. The JavaScript equivalent of the [`popovertarget`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) HTML attribute.
- [HTMLButtonElement.popoverTargetAction](Web-API-HTMLButtonElement-popoverTargetAction--580de7ffba.md) and [HTMLInputElement.popoverTargetAction](Web-API-HTMLInputElement-popoverTargetAction--61a07f2c04.md)
  - : Gets and sets the action to be performed (`"hide"`, `"show"`, or `"toggle"`) on the popover element being controlled by the control button. Reflects the value of the [`popovertargetaction`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) HTML attribute.

### Instance methods

- [HTMLElement.hidePopover()](Web-API-HTMLElement-hidePopover--735bc09ab5.md)
  - : Hides a popover element by removing it from the top layer and styling it with `display: none`.
- [HTMLElement.showPopover()](Web-API-HTMLElement-showPopover--9377b18059.md)
  - : Shows a popover element by adding it to the top layer.
- [HTMLElement.togglePopover()](Web-API-HTMLElement-togglePopover--636d3c3c92.md)
  - : Toggles a popover element between the showing and hidden states.

### Events

- [beforetoggle](Web-API-HTMLElement-beforetoggle_event--4c603a107e.md) event
  - : Fired just before a popover element's state changes between showing and hidden, or vice versa.
    Can be used to prevent a popover from opening, or to update other elements that need to be triggered by popover state.
- [toggle](Web-API-HTMLElement-toggle_event--dcf21abbcc.md) event
  - : Fired just after a popover element's state changes between showing and hidden, or vice versa.
- [interest](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/interest_event) *[experimental]*
  - : Fired on an interest invoker's target element when interest is shown, allowing code to be run in response.
- [loseinterest](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/loseinterest_event) *[experimental]*
  - : Fired on an interest invoker's target element when interest is lost, allowing code to be run in response.

## Examples

- See our collection of [Popover API examples](https://mdn.github.io/dom-examples/popover-api/).
- See our collection of [interest invoker examples](https://mdn.github.io/dom-examples/interest-invokers/).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Popover_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Popover_API)

## See also

- [`popover`](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) HTML global attribute
- [`popovertarget`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) HTML attribute
- [`popovertargetaction`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) HTML attribute
- [::backdrop](../web-css/Web-CSS-Reference-Selectors--backdrop--aedba70b25.md) CSS pseudo-element
- [:popover-open](https://developer.mozilla.org/en-US/docs/Web/CSS/:popover-open) CSS pseudo-class
