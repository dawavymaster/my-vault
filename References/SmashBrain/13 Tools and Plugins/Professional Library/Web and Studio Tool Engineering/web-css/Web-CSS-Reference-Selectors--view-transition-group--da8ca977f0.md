---
title: MDN — `::view-transition-group()` CSS pseudo-element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::view-transition-group
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 573b64ca6b627afab8aa42c5614af8429bf3b4bef1a0666b6b8f8e08f0cedbff
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 417
---

# MDN — `::view-transition-group()` CSS pseudo-element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [View Transition API](../web-api/Web-API-View_Transition_API--5fc7f2d06c.md) · [Using the View Transition API](../web-api/Web-API-View_Transition_API-Using--c38cdedf20.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md) · [`height` CSS property](Web-CSS-Reference-Properties-height--40f535d07f.md) · [`view-transition-class` CSS property](Web-CSS-Reference-Properties-view-transition-class--649aa7b515.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::view-transition-group) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_view-transition-group/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_view-transition-group/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-element`
- browser-compat: `css.selectors.view-transition-group`

## Reference text

The **`::view-transition-group()`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-element](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) represents a single view transition snapshot group.

During a view transition, `::view-transition-group()` is included in the associated pseudo-element tree as explained in [The view transition pseudo-element tree](../web-api/Web-API-View_Transition_API-Using--c38cdedf20.md). It is only ever a child of [::view-transition](https://developer.mozilla.org/en-US/docs/Web/CSS/::view-transition), and has a [::view-transition-image-pair()](Web-CSS-Reference-Selectors--view-transition-image-pair--103fa4689a.md) as a child.

`::view-transition-group()` is given the following default styling in the UA stylesheet:

```css
:root::view-transition-group(*) {
  position: absolute;
  top: 0;
  left: 0;

  animation-duration: 0.25s;
  animation-fill-mode: both;
}
```

By default, selected elements initially mirror the size and position of the [::view-transition-old()](Web-CSS-Reference-Selectors--view-transition-old--f10fe7007a.md) pseudo-element representing the "old" view state, or the [::view-transition-new()](Web-CSS-Reference-Selectors--view-transition-new--86fa2308a8.md) pseudo-element representing the "new" view state if there isn't an "old" view state.

If there's both an "old" and "new" view state, styles in the view transition style sheet animate this pseudo-element's [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md) and [height](Web-CSS-Reference-Properties-height--40f535d07f.md) from the size of the "old" view state's border box to that of the "new" view state's border box.

> [!NOTE]
> View transition styles are dynamically generated during the view transition; see the specification [setup transition pseudo-elements](https://drafts.csswg.org/css-view-transitions-1/#setup-transition-pseudo-elements) and [update pseudo-element styles](https://drafts.csswg.org/css-view-transitions-1/#update-pseudo-element-styles) sections for more details.

In addition, the element's transform is animated from the "old" view state's screen space transform to the new view state's screen space transform. This style is generated dynamically since the values of animated properties are determined at the time that the transition begins.

## Syntax

```css-nolint
::view-transition-group([ <pt-name-selector> <pt-class-selector>? ] | <pt-class-selector>) {
  /* ... */
}
```

### Parameters

- `*`
  - : The [universal selector (`*`)](Web-CSS-Reference-Selectors-Universal_selectors--3f06e8f3b1.md); selects all view transition groups on a page.
- `root`
  - : The [view-transition-name](Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md) applied to [:root](https://developer.mozilla.org/en-US/docs/Web/CSS/:root) causes the pseudo-element to match the default `root` view transition group. This is the snapshot group created by the user agent to contain the view transition for the overall page. This group includes any element not assigned to its own specific view transition snapshot group via the `view-transition-name` property.
- `<pt-name-selector>`
  - : The [custom-ident](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md) set as the value of the [view-transition-name](Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md) property.
- `<pt-class-selector>`
  - : The [custom-ident](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md) set as the value of the [view-transition-class](Web-CSS-Reference-Properties-view-transition-class--649aa7b515.md) property, preceded by a period (`.`).

The [specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md) of the named view transition pseudo-element is equal to the [specificity of the type selector](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md), unless the parameter used is the universal selector is used, in which case the specificity is zero.

## Examples

```css
::view-transition-group(embed-container) {
  animation-duration: 0.3s;
  animation-timing-function: ease;
  z-index: 1;
}

::view-transition-group(.card) {
  animation-duration: 1s;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::view-transition-group)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::view-transition-group)

## See also

- [View Transition API](../web-api/Web-API-View_Transition_API--5fc7f2d06c.md)
- [Smooth transitions with the View Transition API](https://developer.chrome.com/docs/web-platform/view-transitions/)
