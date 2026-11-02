---
title: MDN — Pseudo-classes
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Pseudo-classes
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8b75c3dfac9d79d4d28bea944233a3ffe8fd51b21445f0e998930266b4662897
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1928
---

# MDN — Pseudo-classes

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Customizable select elements](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md) · [Popover API](../web-api/Web-API-Popover_API--416c138a35.md) · [View Transition API](../web-api/Web-API-View_Transition_API--5fc7f2d06c.md) · [WebVTT API](../web-api/Web-API-WebVTT_API--99a8487691.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Pseudo-classes) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/pseudo-classes/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/pseudo-classes/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`
- spec-urls: `['https://html.spec.whatwg.org/multipage/semantics-other.html#pseudo-classes', 'https://drafts.csswg.org/selectors/', 'https://drafts.csswg.org/css-scoping/', 'https://drafts.csswg.org/css-page/']`

## Reference text

A [CSS](Web-CSS--2f6ea8623d.md) **_pseudo-class_** is a keyword added to a selector that lets you select elements based on information that lies outside of the document tree, such as a specific state of the selected element(s). For example, the pseudo-class [:hover](Web-CSS-Reference-Selectors--hover--6ff31c8f66.md) can be used to style a button when a user's pointer hovers over it.

```css
/* Any button over which the user's pointer is hovering */
button:hover {
  color: blue;
}
```

A pseudo-class consists of a colon (`:`) followed by the pseudo-class name (e.g., `:hover`). A functional pseudo-class also contains a pair of parentheses to define the arguments (e.g., `:dir()`). The element that a pseudo-class is attached to is defined as an _anchor element_ (e.g., `button` in case `button:hover`).

Pseudo-classes let you apply a style to an element not only in relation to the content of the document tree, but also in relation to external factors like the history of the navigator ([:visited](Web-CSS-Reference-Selectors--visited--df4170ec5a.md), for example), the status of its content (like [:checked](Web-CSS-Reference-Selectors--checked--8db3775ace.md) on certain form elements), or the position of the mouse (like [:hover](Web-CSS-Reference-Selectors--hover--6ff31c8f66.md), which lets you know if the mouse is over an element or not).

> [!NOTE]
> In contrast to pseudo-classes, [pseudo-elements](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) can be used to style a _specific part_ of an element.

## Elemental pseudo-classes

These pseudo-classes relate to the core identity of elements.

- [:defined](Web-CSS-Reference-Selectors--defined--f1e6003e52.md)
  - : Matches any element that is defined.
- [:heading](Web-CSS-Reference-Selectors--heading--70aa1a03af.md)
  - : Matches any heading element (`<h1>`-`<h6>`).

## Element display state pseudo-classes

These pseudo-classes enable the selection of elements based on their display states.

- [:open](Web-CSS-Reference-Selectors--open--2f985f79c4.md)
  - : Matches an element that can either be open or closed that is currently open.
- [:popover-open](https://developer.mozilla.org/en-US/docs/Web/CSS/:popover-open)
  - : Matches a popover element that is currently in the showing state.
- [:modal](Web-CSS-Reference-Selectors--modal--6e58cb8d67.md)
  - : Matches an element that is in a state in which it excludes all interaction with elements outside it until the interaction has been dismissed.
- [:fullscreen](Web-CSS-Reference-Selectors--fullscreen--c0649c1f30.md)
  - : Matches an element that is currently in fullscreen mode.
- [:picture-in-picture](Web-CSS-Reference-Selectors--picture-in-picture--f99195ccd2.md)
  - : Matches an element that is currently in picture-in-picture mode.
- [:xr-overlay](Web-CSS-Reference-Selectors--xr-overlay--f7384f314c.md)
  - : Matches the DOM overlay element during an immersive AR or VR session.

## Input pseudo-classes

These pseudo-classes relate to form elements, and enable selecting elements based on HTML attributes and the state that the field is in before and after interaction.

- [:enabled](https://developer.mozilla.org/en-US/docs/Web/CSS/:enabled)
  - : Represents a user interface element that is in an enabled state.
- [:disabled](https://developer.mozilla.org/en-US/docs/Web/CSS/:disabled)
  - : Represents a user interface element that is in a disabled state.
- [:read-only](Web-CSS-Reference-Selectors--read-only--5adfe63738.md)
  - : Represents any element that cannot be changed by the user.
- [:read-write](Web-CSS-Reference-Selectors--read-write--29cfbadbdf.md)
  - : Represents any element that is user-editable.
- [:placeholder-shown](https://developer.mozilla.org/en-US/docs/Web/CSS/:placeholder-shown)
  - : Matches an input element that is displaying placeholder text. For example, it will match the `placeholder` attribute in the [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) and [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) elements.
- [:autofill](Web-CSS-Reference-Selectors--autofill--77a001183c.md)
  - : Matches when an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) has been autofilled by the browser.
- [:default](Web-CSS-Reference-Selectors--default--5ee23548c1.md)
  - : Matches one or more UI elements that are the default among a set of elements.
- [:checked](Web-CSS-Reference-Selectors--checked--8db3775ace.md)
  - : Matches when elements such as checkboxes and radio buttons are toggled on.
- [:indeterminate](Web-CSS-Reference-Selectors--indeterminate--1a79eeb29a.md)
  - : Matches UI elements when they are in an indeterminate state.
- [:blank](https://developer.mozilla.org/en-US/docs/Web/CSS/:blank)
  - : Matches a user-input element which is empty, containing an empty string or other null input.
- [:valid](Web-CSS-Reference-Selectors--valid--fad9a971d3.md)
  - : Matches an element with valid contents. For example, an input element with the type 'email' that contains a validly formed email address or an empty value if the control is not required.
- [:invalid](Web-CSS-Reference-Selectors--invalid--297d200ea7.md)
  - : Matches an element with invalid contents. For example, an input element with type 'email' with a name entered.
- [:in-range](Web-CSS-Reference-Selectors--in-range--a130b18a9d.md)
  - : Applies to elements with range limitations. For example, a slider control when the selected value is in the allowed range.
- [:out-of-range](https://developer.mozilla.org/en-US/docs/Web/CSS/:out-of-range)
  - : Applies to elements with range limitations. For example, a slider control when the selected value is outside the allowed range.
- [:required](Web-CSS-Reference-Selectors--required--e7e4df0149.md)
  - : Matches when a form element is required.
- [:optional](Web-CSS-Reference-Selectors--optional--ff5fa96fbc.md)
  - : Matches when a form element is optional.
- [:user-valid](Web-CSS-Reference-Selectors--user-valid--b6ac0d3551.md)
  - : Represents an element with correct input, but only when the user has interacted with it.
- [:user-invalid](https://developer.mozilla.org/en-US/docs/Web/CSS/:user-invalid)
  - : Represents an element with incorrect input, but only when the user has interacted with it.

## Linguistic pseudo-classes

These pseudo-classes reflect the document language and enable the selection of elements based on language or script direction.

- [:dir()](Web-CSS-Reference-Selectors--dir--09037649a1.md)
  - : The directionality pseudo-class selects an element based on its directionality as determined by the document language.
- [:lang()](Web-CSS-Reference-Selectors--lang--c810de4967.md)
  - : Select an element based on its content language.

## Location pseudo-classes

These pseudo-classes relate to links, and to targeted elements within the current document.

- [:any-link](https://developer.mozilla.org/en-US/docs/Web/CSS/:any-link)
  - : Matches an element if the element would match either [:link](Web-CSS-Reference-Selectors--link--3a3d0d6009.md) or [:visited](Web-CSS-Reference-Selectors--visited--df4170ec5a.md).
- [:link](Web-CSS-Reference-Selectors--link--3a3d0d6009.md)
  - : Matches links that have not yet been visited.
- [:visited](Web-CSS-Reference-Selectors--visited--df4170ec5a.md)
  - : Matches links that have been visited.
- [:local-link](https://developer.mozilla.org/en-US/docs/Web/CSS/:local-link)
  - : Matches links whose absolute URL is the same as the target URL. For example, anchor links to the same page.
- [:target](Web-CSS-Reference-Selectors--target--9ceee0e87b.md)
  - : Matches the element which is the target of the document URL.
- [:scope](Web-CSS-Reference-Selectors--scope--3142de7e72.md)
  - : Represents elements that are a reference point for selectors to match against.

> [!NOTE]
> A `:target-within` pseudo-class, to match elements that are or have a descendant which is the target of the document URL, was defined but removed from the specification. Use `:has(:target)` for this purpose.

## Resource state pseudo-classes

These pseudo-classes apply to media that is capable of being in a state where it would be described as playing, such as a video.

- [:playing](https://developer.mozilla.org/en-US/docs/Web/CSS/:playing)
  - : Represents a playable element that is playing.
- [:paused](https://developer.mozilla.org/en-US/docs/Web/CSS/:paused)
  - : Represents a playable element that is paused.
- [:seeking](https://developer.mozilla.org/en-US/docs/Web/CSS/:seeking)
  - : Represents a playable element that is currently seeking a playback position in the media resource.
- [:buffering](https://developer.mozilla.org/en-US/docs/Web/CSS/:buffering)
  - : Represents a playable element that is playing but is temporarily stalled because it is downloading the media resource.
- [:stalled](Web-CSS-Reference-Selectors--stalled--b3d27382f5.md)
  - : Represents a playable element that is playing but is stalled because it cannot download the media resource.
- [:muted](Web-CSS-Reference-Selectors--muted--e3b6bdd09b.md)
  - : Represents a sound-producing element that is muted.
- [:volume-locked](https://developer.mozilla.org/en-US/docs/Web/CSS/:volume-locked)
  - : Represents a sound-producing element that has its volume level locked by the browser.

## Time-dimensional pseudo-classes

These pseudo-classes apply when viewing something which has timing, such as a [WebVTT](../web-api/Web-API-WebVTT_API--99a8487691.md) caption track.

- [:current](Web-CSS-Reference-Selectors--current--158e2f6174.md)
  - : Represents the element or ancestor of the element that is being displayed.
- [:past](https://developer.mozilla.org/en-US/docs/Web/CSS/:past)
  - : Represents an element that occurs entirely before the [:current](Web-CSS-Reference-Selectors--current--158e2f6174.md) element.
- [:future](https://developer.mozilla.org/en-US/docs/Web/CSS/:future)
  - : Represents an element that occurs entirely after the [:current](Web-CSS-Reference-Selectors--current--158e2f6174.md) element.

## Tree-structural pseudo-classes

These pseudo-classes relate to the location of an element within the document tree.

- [:root](https://developer.mozilla.org/en-US/docs/Web/CSS/:root)
  - : Represents an element that is the root of the document. In HTML this is usually the `<html>` element.
- [:empty](Web-CSS-Reference-Selectors--empty--dbcf41dc2f.md)
  - : Represents an element with no children other than white-space characters.
- [:nth-child()](Web-CSS-Reference-Selectors--nth-child--a0883583ca.md)
  - : Uses `An+B` notation to select elements from a list of sibling elements.
- [:nth-last-child()](Web-CSS-Reference-Selectors--nth-last-child--2bc7811175.md)
  - : Uses `An+B` notation to select elements from a list of sibling elements, counting backwards from the end of the list.
- [:first-child](https://developer.mozilla.org/en-US/docs/Web/CSS/:first-child)
  - : Matches an element that is the first of its siblings.
- [:last-child](https://developer.mozilla.org/en-US/docs/Web/CSS/:last-child)
  - : Matches an element that is the last of its siblings.
- [:only-child](https://developer.mozilla.org/en-US/docs/Web/CSS/:only-child)
  - : Matches an element that has no siblings. For example, a list item with no other list items in that list.
- [:heading()](Web-CSS-Reference-Selectors--heading_function--4df90b0432.md)
  - : Uses `An+B` notation to select heading elements (`<h1>`-`<h6>`).
- [:nth-of-type()](Web-CSS-Reference-Selectors--nth-of-type--d14fb903ca.md)
  - : Uses `An+B` notation to select elements from a list of sibling elements that match a certain type from a list of sibling elements.
- [:nth-last-of-type()](https://developer.mozilla.org/en-US/docs/Web/CSS/:nth-last-of-type)
  - : Uses `An+B` notation to select elements from a list of sibling elements that match a certain type from a list of sibling elements counting backwards from the end of the list.
- [:first-of-type](https://developer.mozilla.org/en-US/docs/Web/CSS/:first-of-type)
  - : Matches an element that is the first of its siblings, and also matches a certain type selector.
- [:last-of-type](https://developer.mozilla.org/en-US/docs/Web/CSS/:last-of-type)
  - : Matches an element that is the last of its siblings, and also matches a certain type selector.
- [:only-of-type](https://developer.mozilla.org/en-US/docs/Web/CSS/:only-of-type)
  - : Matches an element that has no siblings of the chosen type selector.

## Shadow-structural pseudo-classes

These pseudo-classes relate to the shadow DOM.

- [:host](Web-CSS-Reference-Selectors--host--38d10f8446.md)
  - : Matches the shadow tree's shadow host.
- [:host()](Web-CSS-Reference-Selectors--host--38d10f8446.md)
  - : Matches an element that matches [:host](Web-CSS-Reference-Selectors--host--38d10f8446.md) and matches any of the selectors in the list provided.
- [:host-context()](https://developer.mozilla.org/en-US/docs/Web/CSS/:host-context)
  - : Selects elements outside of the shadow tree in the context of the shadow host.
- [:has-slotted](https://developer.mozilla.org/en-US/docs/Web/CSS/:has-slotted)
  - : Matches slot elements that have been assigned content.

## User action pseudo-classes

These pseudo-classes require some interaction by the user in order for them to apply, such as holding a mouse pointer over an element.

- [:hover](Web-CSS-Reference-Selectors--hover--6ff31c8f66.md)
  - : Matches when a user designates an item with a pointing device, such as holding the mouse pointer over the item.
- [:active](Web-CSS-Reference-Selectors--active--c517ff6cc6.md)
  - : Matches when an item is being activated by the user. For example, when the item is clicked on.
- [:focus](Web-CSS-Reference-Selectors--focus--326e3930ee.md)
  - : Matches when an element has focus.
- [:focus-visible](Web-CSS-Reference-Selectors--focus-visible--37f8f78042.md)
  - : Matches when an element has focus and the user agent identifies that the element should be visibly focused.
- [:focus-within](https://developer.mozilla.org/en-US/docs/Web/CSS/:focus-within)
  - : Matches an element to which [:focus](Web-CSS-Reference-Selectors--focus--326e3930ee.md) applies, plus any element that has a descendant to which [:focus](Web-CSS-Reference-Selectors--focus--326e3930ee.md) applies.
- [:target-current](https://developer.mozilla.org/en-US/docs/Web/CSS/:target-current)
  - : Matches the [::scroll-marker](Web-CSS-Reference-Selectors--scroll-marker--f9312c90ed.md) pseudo-element of a [scroll-marker-group](Web-CSS-Reference-Properties-scroll-marker-group--bfcbc95f43.md) that is currently scrolled to, in other words, the **active** scroll marker.

### Top-layer ancestor matching boundary

When setting styles using a `:hover`, `:active`, or `:focus-within` pseudo-class selector, the selector matches a nested set of elements up the DOM tree. If the hierarchy includes an element in the [top layer](https://developer.mozilla.org/en-US/docs/Glossary/top%20layer) (for example, a [popover](../web-api/Web-API-Popover_API--416c138a35.md) or [customizable `<select>`](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md) picker), the matching stops at that top-layer element.

For example, the following code features a customizable `<select>` element and a popover. We've set every element in the page to have a thick blue dashed [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md) on hover.

```html live-sample___matching-boundary
<main>
  <select>
    <option>One</option>
    <option>Two</option>
    <option>Three</option>
  </select>

  <div>
    <button popovertarget="mypopover">Toggle popover</button>
    <section id="mypopover" popover>
      <p>I am a popover</p>
      <button>I am a popover button</button>
    </section>
  </div>
</main>
```

```css hidden live-sample___matching-boundary
* {
  padding: 5px;
}
```

```css live-sample___matching-boundary
select,
::picker(select) {
  appearance: base-select;
}

:hover {
  border: 5px dashed blue;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Pseudo-classes)

Note that when you hover over the `<select>` element or the popover toggle button, all ancestors of those elements get the border. However, once the select picker or the popover is open, hovering over one of its descendants applies the border only up to the top-layer element itself (the select picker or the popover), that is, the matching stops at this element.

This behavior stops the pseudo-class matching from spilling out of a top-layer component into the surrounding page, which can otherwise cause a user interface to look broken.

## Functional pseudo-classes

These pseudo-classes accept a [selector list](Web-CSS-Reference-Selectors-Selector_list--074a40ebe6.md) or [forgiving selector list](Web-CSS-Reference-Selectors-Selector_list--074a40ebe6.md) as a parameter.

- [:is()](Web-CSS-Reference-Selectors--is--4becd998bb.md)
  - : The matches-any pseudo-class matches any element that matches any of the selectors in the list provided. The list is forgiving.
- [:not()](Web-CSS-Reference-Selectors--not--ec30b6377e.md)
  - : The negation, or matches-none, pseudo-class represents any element that is not represented by its argument.
- [:where()](Web-CSS-Reference-Selectors--where--034a76ae5c.md)
  - : The specificity-adjustment pseudo-class matches any element that matches any of the selectors in the list provided without adding any specificity weight. The list is forgiving.
- [:has()](Web-CSS-Reference-Selectors--has--96d5097472.md)
  - : The relational pseudo-class represents an element if any of the relative selectors match when anchored against the attached element.

## Custom state pseudo-classes

These pseudo-classes apply to custom elements.

- [:state()](Web-CSS-Reference-Selectors--state--442a3a76b5.md)
  - : Matches custom elements that have the specified custom state.

## Page pseudo-classes

These pseudo-classes relate to pages in a printed document and are used with the [@page](Web-CSS-Reference-At-rules--page--b685b777e3.md) at-rule.

- [:left](Web-CSS-Reference-Selectors--left--b7f6ae1771.md)
  - : Represents all left-hand pages of a printed document.
- [:right](Web-CSS-Reference-Selectors--right--458d7427e7.md)
  - : Represents all right-hand pages of a printed document.
- [:first](https://developer.mozilla.org/en-US/docs/Web/CSS/:first)
  - : Represents the first page of a printed document.
- `:blank`
  - : Represents a blank page in a printed document.

## View transition pseudo-classes

These pseudo-classes relate to elements involved in a [view transition](../web-api/Web-API-View_Transition_API--5fc7f2d06c.md).

- [:active-view-transition](Web-CSS-Reference-Selectors--active-view-transition--2811f14e30.md)
  - : Matches the root element of a document when a [view transition](../web-api/Web-API-View_Transition_API--5fc7f2d06c.md) is in progress (_active_) and stops matching once the transition has completed.
- [:active-view-transition-type()](Web-CSS-Reference-Selectors--active-view-transition-type--7a151784fc.md)
  - : Matches the root element of a document when a specified [view transition](../web-api/Web-API-View_Transition_API--5fc7f2d06c.md) is in progress (_active_) and stops matching once the transition has completed.

## Syntax

```css
selector:pseudo-class {
  property: value;
}
```

Like regular classes, you can chain together as many pseudo-classes as you want in a selector.

## Alphabetical index

Pseudo-classes defined by a set of CSS specifications include the following:

A

- [:active](Web-CSS-Reference-Selectors--active--c517ff6cc6.md)
- [:active-view-transition](Web-CSS-Reference-Selectors--active-view-transition--2811f14e30.md)
- [:active-view-transition-type()](Web-CSS-Reference-Selectors--active-view-transition-type--7a151784fc.md)
- [:any-link](https://developer.mozilla.org/en-US/docs/Web/CSS/:any-link)
- [:autofill](Web-CSS-Reference-Selectors--autofill--77a001183c.md)

B

- [:blank](https://developer.mozilla.org/en-US/docs/Web/CSS/:blank) (input) *[experimental]*
- `:blank` (page)
- [:buffering](https://developer.mozilla.org/en-US/docs/Web/CSS/:buffering)

C

- [:checked](Web-CSS-Reference-Selectors--checked--8db3775ace.md)
- [:current](Web-CSS-Reference-Selectors--current--158e2f6174.md) *[experimental]*

D

- [:default](Web-CSS-Reference-Selectors--default--5ee23548c1.md)
- [:defined](Web-CSS-Reference-Selectors--defined--f1e6003e52.md)
- [:dir()](Web-CSS-Reference-Selectors--dir--09037649a1.md)
- [:disabled](https://developer.mozilla.org/en-US/docs/Web/CSS/:disabled)

E

- [:empty](Web-CSS-Reference-Selectors--empty--dbcf41dc2f.md)
- [:enabled](https://developer.mozilla.org/en-US/docs/Web/CSS/:enabled)

F

- [:first](https://developer.mozilla.org/en-US/docs/Web/CSS/:first)
- [:first-child](https://developer.mozilla.org/en-US/docs/Web/CSS/:first-child)
- [:first-of-type](https://developer.mozilla.org/en-US/docs/Web/CSS/:first-of-type)
- [:focus](Web-CSS-Reference-Selectors--focus--326e3930ee.md)
- [:focus-visible](Web-CSS-Reference-Selectors--focus-visible--37f8f78042.md)
- [:focus-within](https://developer.mozilla.org/en-US/docs/Web/CSS/:focus-within)
- [:fullscreen](Web-CSS-Reference-Selectors--fullscreen--c0649c1f30.md)
- [:future](https://developer.mozilla.org/en-US/docs/Web/CSS/:future)

H

- [:has-slotted](https://developer.mozilla.org/en-US/docs/Web/CSS/:has-slotted)
- [:has()](Web-CSS-Reference-Selectors--has--96d5097472.md)
- [:heading](Web-CSS-Reference-Selectors--heading--70aa1a03af.md)
- [:heading()](Web-CSS-Reference-Selectors--heading_function--4df90b0432.md)
- [:host](Web-CSS-Reference-Selectors--host--38d10f8446.md)
- [:host()](Web-CSS-Reference-Selectors--host--38d10f8446.md)
- [:host-context()](https://developer.mozilla.org/en-US/docs/Web/CSS/:host-context)
- [:hover](Web-CSS-Reference-Selectors--hover--6ff31c8f66.md)

I

- [:in-range](Web-CSS-Reference-Selectors--in-range--a130b18a9d.md)
- [:indeterminate](Web-CSS-Reference-Selectors--indeterminate--1a79eeb29a.md)
- [:interest-source](Web-CSS-Reference-Selectors--interest-source--5696e30f41.md)
- [:interest-target](Web-CSS-Reference-Selectors--interest-target--fb3a52daab.md)
- [:invalid](Web-CSS-Reference-Selectors--invalid--297d200ea7.md)
- [:is()](Web-CSS-Reference-Selectors--is--4becd998bb.md)

L

- [:lang()](Web-CSS-Reference-Selectors--lang--c810de4967.md)
- [:last-child](https://developer.mozilla.org/en-US/docs/Web/CSS/:last-child)
- [:last-of-type](https://developer.mozilla.org/en-US/docs/Web/CSS/:last-of-type)
- [:left](Web-CSS-Reference-Selectors--left--b7f6ae1771.md)
- [:link](Web-CSS-Reference-Selectors--link--3a3d0d6009.md)
- [:local-link](https://developer.mozilla.org/en-US/docs/Web/CSS/:local-link) *[experimental]*

M

- [:modal](Web-CSS-Reference-Selectors--modal--6e58cb8d67.md)
- [:muted](Web-CSS-Reference-Selectors--muted--e3b6bdd09b.md)

N

- [:not()](Web-CSS-Reference-Selectors--not--ec30b6377e.md)
- [:nth-child()](Web-CSS-Reference-Selectors--nth-child--a0883583ca.md)
- [:nth-last-child()](Web-CSS-Reference-Selectors--nth-last-child--2bc7811175.md)
- [:nth-last-of-type()](https://developer.mozilla.org/en-US/docs/Web/CSS/:nth-last-of-type)
- [:nth-of-type()](Web-CSS-Reference-Selectors--nth-of-type--d14fb903ca.md)

O

- [:only-child](https://developer.mozilla.org/en-US/docs/Web/CSS/:only-child)
- [:only-of-type](https://developer.mozilla.org/en-US/docs/Web/CSS/:only-of-type)
- [:open](Web-CSS-Reference-Selectors--open--2f985f79c4.md)
- [:optional](Web-CSS-Reference-Selectors--optional--ff5fa96fbc.md)
- [:out-of-range](https://developer.mozilla.org/en-US/docs/Web/CSS/:out-of-range)

P

- [:past](https://developer.mozilla.org/en-US/docs/Web/CSS/:past)
- [:paused](https://developer.mozilla.org/en-US/docs/Web/CSS/:paused)
- [:picture-in-picture](Web-CSS-Reference-Selectors--picture-in-picture--f99195ccd2.md)
- [:placeholder-shown](https://developer.mozilla.org/en-US/docs/Web/CSS/:placeholder-shown)
- [:playing](https://developer.mozilla.org/en-US/docs/Web/CSS/:playing)
- [:popover-open](https://developer.mozilla.org/en-US/docs/Web/CSS/:popover-open)

R

- [:read-only](Web-CSS-Reference-Selectors--read-only--5adfe63738.md)
- [:read-write](Web-CSS-Reference-Selectors--read-write--29cfbadbdf.md)
- [:required](Web-CSS-Reference-Selectors--required--e7e4df0149.md)
- [:right](Web-CSS-Reference-Selectors--right--458d7427e7.md)
- [:root](https://developer.mozilla.org/en-US/docs/Web/CSS/:root)

S

- [:scope](Web-CSS-Reference-Selectors--scope--3142de7e72.md)
- [:seeking](https://developer.mozilla.org/en-US/docs/Web/CSS/:seeking)
- [:stalled](Web-CSS-Reference-Selectors--stalled--b3d27382f5.md)
- [:state()](Web-CSS-Reference-Selectors--state--442a3a76b5.md)

T

- [:target](Web-CSS-Reference-Selectors--target--9ceee0e87b.md)
- [:target-after](Web-CSS-Reference-Selectors--target-after--acaa913dfd.md)
- [:target-current](https://developer.mozilla.org/en-US/docs/Web/CSS/:target-current)
- [:target-before](Web-CSS-Reference-Selectors--target-before--6917278054.md)

U

- [:user-invalid](https://developer.mozilla.org/en-US/docs/Web/CSS/:user-invalid)
- [:user-valid](Web-CSS-Reference-Selectors--user-valid--b6ac0d3551.md)

V

- [:valid](Web-CSS-Reference-Selectors--valid--fad9a971d3.md)
- [:visited](Web-CSS-Reference-Selectors--visited--df4170ec5a.md)
- [:volume-locked](https://developer.mozilla.org/en-US/docs/Web/CSS/:volume-locked)

W

- [:where()](Web-CSS-Reference-Selectors--where--034a76ae5c.md)

X

- [:xr-overlay](Web-CSS-Reference-Selectors--xr-overlay--f7384f314c.md) *[experimental]*

### Non-standard pseudo-classes

Non-standard vendor-prefixed pseudo-classes include:

#### `-moz-` prefix

- [:-moz-broken](https://developer.mozilla.org/en-US/docs/Web/CSS/:-moz-broken)
- [:-moz-drag-over](https://developer.mozilla.org/en-US/docs/Web/CSS/:-moz-drag-over)
- [:-moz-first-node](https://developer.mozilla.org/en-US/docs/Web/CSS/:-moz-first-node)
- [:-moz-handler-blocked](https://developer.mozilla.org/en-US/docs/Web/CSS/:-moz-handler-blocked)
- [:-moz-handler-crashed](https://developer.mozilla.org/en-US/docs/Web/CSS/:-moz-handler-crashed)
- [:-moz-handler-disabled](https://developer.mozilla.org/en-US/docs/Web/CSS/:-moz-handler-disabled)
- [:-moz-last-node](https://developer.mozilla.org/en-US/docs/Web/CSS/:-moz-last-node)
- [:-moz-loading](https://developer.mozilla.org/en-US/docs/Web/CSS/:-moz-loading)
- [:-moz-locale-dir(ltr)](https://developer.mozilla.org/en-US/docs/Web/CSS/:-moz-locale-dir_ltr)
- [:-moz-locale-dir(rtl)](https://developer.mozilla.org/en-US/docs/Web/CSS/:-moz-locale-dir_rtl)
- [:-moz-only-whitespace](https://developer.mozilla.org/en-US/docs/Web/CSS/:-moz-only-whitespace)
- [:-moz-submit-invalid](https://developer.mozilla.org/en-US/docs/Web/CSS/:-moz-submit-invalid)
- [:-moz-suppressed](https://developer.mozilla.org/en-US/docs/Web/CSS/:-moz-suppressed)
- [:-moz-user-disabled](https://developer.mozilla.org/en-US/docs/Web/CSS/:-moz-user-disabled)
- [:-moz-window-inactive](https://developer.mozilla.org/en-US/docs/Web/CSS/:-moz-window-inactive)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Pseudo-classes)

## See also

- [Pseudo-elements](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md)
- [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md) module
