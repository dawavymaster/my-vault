---
title: MDN — `::view-transition-image-pair()` CSS pseudo-element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::view-transition-image-pair
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1bae2abd0d4b50a957fa5b8667a365b3814625f0a2d5741a0aff3e6a4707b1d3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 264
---

# MDN — `::view-transition-image-pair()` CSS pseudo-element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [View Transition API](../web-api/Web-API-View_Transition_API--5fc7f2d06c.md) · [Using the View Transition API](../web-api/Web-API-View_Transition_API-Using--c38cdedf20.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`view-transition-class` CSS property](Web-CSS-Reference-Properties-view-transition-class--649aa7b515.md) · [`view-transition-name` CSS property](Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md) · [`::view-transition-group()` CSS pseudo-element](Web-CSS-Reference-Selectors--view-transition-group--da8ca977f0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::view-transition-image-pair) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_view-transition-image-pair/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_view-transition-image-pair/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-element`
- browser-compat: `css.selectors.view-transition-image-pair`

## Reference text

The **`::view-transition-image-pair()`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-element](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) represents a container for a [view transition's](../web-api/Web-API-View_Transition_API--5fc7f2d06c.md) "old" and "new" view states — before and after the transition.

During a view transition, `::view-transition-image-pair()` is included in the associated pseudo-element tree as explained in [The view transition pseudo-element tree](../web-api/Web-API-View_Transition_API-Using--c38cdedf20.md). It is only ever a child of a [::view-transition-group()](Web-CSS-Reference-Selectors--view-transition-group--da8ca977f0.md). In terms of children, it can have a [::view-transition-new()](Web-CSS-Reference-Selectors--view-transition-new--86fa2308a8.md) or a [::view-transition-old()](Web-CSS-Reference-Selectors--view-transition-old--f10fe7007a.md), or both.

`::view-transition-image-pair()` is given the following default styling in the UA stylesheet:

```css
:root::view-transition-image-pair(*) {
  position: absolute;
  inset: 0;

  animation-duration: inherit;
  animation-fill-mode: inherit;
  animation-delay: inherit;
}
```

During a view transition, `::view-transition-image-pair()` has [isolation: isolate](https://developer.mozilla.org/en-US/docs/Web/CSS/isolation) set on it in the view transition style sheet so that its children can be blended with non-normal blend modes without affecting other visual outputs.

## Syntax

```css-nolint
::view-transition-image-pair([ <pt-name-selector> <pt-class-selector>? ] | <pt-class-selector>) {
  /* ... */
}
```

### Parameters

- `*`
  - : The [universal selector (`*`)](Web-CSS-Reference-Selectors-Universal_selectors--3f06e8f3b1.md); selects all view transition groups on a page.
- `root`
  - : Causes the pseudo-element to match the default `root` view transition snapshot group created by the user agent to contain the view transition for the overall page. This group includes any element not assigned to its own specific view transition snapshot group via the [view-transition-name](Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md) property.
- `<pt-name-selector>`
  - : The [custom-ident](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md) set as the value of the [view-transition-name](Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md) property.
- `<pt-class-selector>`
  - : The [custom-ident](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md) set as the value of the [view-transition-class](Web-CSS-Reference-Properties-view-transition-class--649aa7b515.md) property preceded by a period (`.`).

## Examples

```css
::view-transition-image-pair(root) {
  isolation: auto;
}

::view-transition-image-pair(.card) {
  isolation: isolate;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::view-transition-image-pair)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::view-transition-image-pair)

## See also

- [View Transition API](../web-api/Web-API-View_Transition_API--5fc7f2d06c.md)
- [Smooth transitions with the View Transition API](https://developer.chrome.com/docs/web-platform/view-transitions/)
