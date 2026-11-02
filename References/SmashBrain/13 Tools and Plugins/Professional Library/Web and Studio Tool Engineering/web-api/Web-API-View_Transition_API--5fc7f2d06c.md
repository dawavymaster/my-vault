---
title: MDN — View Transition API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c6979a3aa70a9ad5d6dc8ccd2143e5298d139847aab6d35049643dd07d0bcea0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1009
---

# MDN — View Transition API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Prerender](../glossary/Glossary-Prerender--b20e851161.md) · [bfcache](../glossary/Glossary-bfcache--a2bd9f1ffa.md) · [Document: startViewTransition() method](Web-API-Document-startViewTransition--436016824b.md) · [PageRevealEvent](Web-API-PageRevealEvent--68e6dbef14.md) · [PageSwapEvent](Web-API-PageSwapEvent--e1b59cf0f5.md) · [ViewTransition](Web-API-ViewTransition--46e9c090bf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/view_transition_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/view_transition_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.Document.startViewTransition', 'css.at-rules.view-transition']`
- spec-urls: `['https://drafts.csswg.org/css-view-transitions-2/', 'https://drafts.csswg.org/css-view-transitions/']`

## Reference text

[MDN DefaultAPISidebar — View Transition API](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API)

The **View Transition API** provides a mechanism for easily creating animated transitions between different website and element views. This includes animating between DOM states in a single-page app (SPA), and animating the navigation between documents in a multi-page app (MPA).

## Concepts and usage

View transitions are a popular design choice for reducing users' cognitive load, helping them stay in context, and reducing perceived loading latency as they move between states or views of an application.

However, creating view transitions on the web has historically been difficult:

- Transitions between states in single-page apps (SPAs) tend to involve writing significant CSS and JavaScript to:
  - Handle the loading and positioning of the old and new content.
  - Animate the old and new states to create the transition.
  - Stop accidental user interactions with the old content from causing problems.
  - Remove the old content once the transition is complete.
    Accessibility issues like loss of reading position, focus confusion, and strange live region announcement behavior can also result from having the new and old content both present in the DOM at once.
- Cross-document view transitions (i.e., across navigations between different pages in MPAs) have historically been impossible.

The View Transition API provides an easy way of handling the required view changes and transition animations for both the above use cases.

Creating a view transition that uses the browser's default transition animations is very quick to do, and there are features that allow you to both customize the transition animation and manipulate the view transition itself (for example specify circumstances under which the animation is skipped), for both SPA and MPA view transitions.

For more information, see:

- [Using the View Transition API](Web-API-View_Transition_API-Using--c38cdedf20.md)
- [Using view transition types](Web-API-View_Transition_API-Using_types--9234027e49.md)
- [Using element-scoped view transitions](Web-API-View_Transition_API-Using_element-scoped--f02bde6b44.md)

## Interfaces

- [CSSViewTransitionRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSViewTransitionRule)
  - : Represents a [@view-transition](../web-css/Web-CSS-Reference-At-rules--view-transition--1102a144e3.md) [at-rule](../web-css/Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md).
- [ViewTransition](Web-API-ViewTransition--46e9c090bf.md)
  - : Represents a view transition, and provides functionality to react to the transition reaching different states (e.g., ready to run the animation, or animation finished) or skip the transition altogether.
- [ViewTransitionTypeSet](Web-API-ViewTransitionTypeSet--120212ebdd.md)
  - : A [set-like object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md) representing the types of an active view transition, which enables the types to be queried or modified on-the-fly during a transition.

## Extensions to other interfaces

- [Document.startViewTransition()](Web-API-Document-startViewTransition--436016824b.md)
  - : Starts a new same-document (SPA) view transition and returns a [ViewTransition](Web-API-ViewTransition--46e9c090bf.md) object to represent it.
- [PageRevealEvent](Web-API-PageRevealEvent--68e6dbef14.md)
  - : The event object for the [pagereveal](https://developer.mozilla.org/en-US/docs/Web/API/Window/pagereveal_event) event. During a cross-document navigation, it allows you to manipulate the related view transition (providing access to the relevant [ViewTransition](Web-API-ViewTransition--46e9c090bf.md) object) from the document being navigated _to_, if a view transition was triggered by the navigation.
- [PageSwapEvent](Web-API-PageSwapEvent--e1b59cf0f5.md)
  - : The event object for the [pageswap](https://developer.mozilla.org/en-US/docs/Web/API/Window/pageswap_event) event. During a cross-document navigation, it allows you to manipulate the related view transition (providing access to the relevant [ViewTransition](Web-API-ViewTransition--46e9c090bf.md) object) from the document being navigated _from_, if a view transition was triggered by the navigation. It also provides access to information on the navigation type and current and destination document history entries.
- The [Window](Web-API-Window--0813be973f.md) [pagereveal](https://developer.mozilla.org/en-US/docs/Web/API/Window/pagereveal_event) event
  - : Fired when a document is first rendered, either when loading a fresh document from the network or activating a document (either from [back/forward cache](../glossary/Glossary-bfcache--a2bd9f1ffa.md) (bfcache) or [prerender](../glossary/Glossary-Prerender--b20e851161.md)).
- The [Window](Web-API-Window--0813be973f.md) [pageswap](https://developer.mozilla.org/en-US/docs/Web/API/Window/pageswap_event) event
  - : Fired when a document is about to be unloaded due to a navigation.

## HTML additions

- [`<link rel="expect">`](../web-html/Web-HTML-Reference-Attributes-rel--a25936ab9e.md)
  - : Identifies the most critical content in the associated document for the user's initial view of the page. Document rendering will be blocked until the critical content has been parsed, ensuring a consistent first paint — and therefore, view transition — across all supporting browsers.

## CSS additions

### At-rules

- [@view-transition](../web-css/Web-CSS-Reference-At-rules--view-transition--1102a144e3.md)
  - : In the case of a cross-document navigation, `@view-transition` is used to opt in the current and destination documents to undergo a view transition.

### Properties

- [view-transition-name](../web-css/Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md)
  - : Specifies the view transition snapshot that selected elements will participate in, which enables an element to be animated separately from the rest of the page during a view transition.
- [view-transition-class](../web-css/Web-CSS-Reference-Properties-view-transition-class--649aa7b515.md)
  - : Provides an additional method of styling selected elements that have a `view-transition-name`.
- [view-transition-scope](../web-css/Web-CSS-Reference-Properties-view-transition-scope--a335448242.md)
  - : Enables the discoverability of elements with `view-transition-name` values set on them (and therefore the creation of view transition [snapshots](Web-API-View_Transition_API-Using--c38cdedf20.md)) to be isolated to a specific element subtree.

### Pseudo-classes

- [:active-view-transition](../web-css/Web-CSS-Reference-Selectors--active-view-transition--2811f14e30.md)
  - : Matches elements when a view transition is in progress.
- [:active-view-transition-type()](../web-css/Web-CSS-Reference-Selectors--active-view-transition-type--7a151784fc.md)
  - : Matches elements when a view transition with one or more specific types is in progress.

### Pseudo-elements

- [::view-transition](https://developer.mozilla.org/en-US/docs/Web/CSS/::view-transition)
  - : The root of the view transitions overlay, which contains all view transitions and sits over the top of all other page content.
- [::view-transition-group()](../web-css/Web-CSS-Reference-Selectors--view-transition-group--da8ca977f0.md)
  - : The root of a single view transition.
- [::view-transition-image-pair()](../web-css/Web-CSS-Reference-Selectors--view-transition-image-pair--103fa4689a.md)
  - : The container for a view transition's old and new views — before and after the transition.
- [::view-transition-old()](../web-css/Web-CSS-Reference-Selectors--view-transition-old--f10fe7007a.md)
  - : A static snapshot of the old view, before the transition.
- [::view-transition-new()](../web-css/Web-CSS-Reference-Selectors--view-transition-new--86fa2308a8.md)
  - : A live representation of the new view, after the transition.

## Examples

- [Basic View Transitions SPA demo](https://mdn.github.io/dom-examples/view-transitions/spa/): A basic image gallery demo with view transitions, featuring separate animations between old and new images, and old and new captions.
- [Basic View Transitions MPA demo](https://mdn.github.io/dom-examples/view-transitions/mpa/): A sample two-page site that demonstrates usage of cross-document (MPA) view transitions, providing a custom "swipe up" transition when the two pages are navigated between.
- [View transitions `match-element` demo](../web-css/Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md): An SPA featuring animated list items, demonstrating the use of the `match-element` value of the `view-transition-name` property to animate individual elements.
- [HTTP 203 playlist](https://http203-playlist.netlify.app/): A video player demo app that features several different SPA view transitions, many of which are explained in [Smooth transitions with the View Transition API](https://developer.chrome.com/docs/web-platform/view-transitions/).
- [Chrome DevRel view transitions demos](https://view-transitions.chrome.dev/): A series of View Transition API demos.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API)

## See also

- [Smooth transitions with the View Transition API](https://developer.chrome.com/docs/web-platform/view-transitions/) on developer.chrome.com (2024)
- [View Transitions API: Single Page Apps Without a Framework](https://www.debugbear.com/blog/view-transitions-spa-without-framework) on DebugBear (2024)
- [Run concurrent and nested view transitions with element-scoped view transitions](https://developer.chrome.com/docs/css-ui/view-transitions/element-scoped-view-transitions) on developer.chrome.com
