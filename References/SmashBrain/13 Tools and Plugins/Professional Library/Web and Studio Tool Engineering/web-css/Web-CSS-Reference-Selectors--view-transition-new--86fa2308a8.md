---
title: MDN — `::view-transition-new()` CSS pseudo-element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::view-transition-new
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4cb3372e172ae95f021393fdfc0a041e1df0cd362a7c036cda70576ead79b883
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 273
---

# MDN — `::view-transition-new()` CSS pseudo-element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [View Transition API](../web-api/Web-API-View_Transition_API--5fc7f2d06c.md) · [Using the View Transition API](../web-api/Web-API-View_Transition_API-Using--c38cdedf20.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`object-fit` CSS property](Web-CSS-Reference-Properties-object-fit--6391e771d4.md) · [`object-position` CSS property](Web-CSS-Reference-Properties-object-position--befd35a627.md) · [`view-transition-class` CSS property](Web-CSS-Reference-Properties-view-transition-class--649aa7b515.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::view-transition-new) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_view-transition-new/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_view-transition-new/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-element`
- browser-compat: `css.selectors.view-transition-new`

## Reference text

The **`::view-transition-new()`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-element](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) represents the "new" view state of a view transition — a snapshot live representation of the state after the transition.

During a view transition, `::view-transition-new()` is included in the associated pseudo-element tree as explained in [The view transition pseudo-element tree](../web-api/Web-API-View_Transition_API-Using--c38cdedf20.md). It is only ever a child of a [::view-transition-image-pair()](Web-CSS-Reference-Selectors--view-transition-image-pair--103fa4689a.md), and never has any children.

It is a replaced element and therefore can be manipulated with properties such as [object-fit](Web-CSS-Reference-Properties-object-fit--6391e771d4.md) and [object-position](Web-CSS-Reference-Properties-object-position--befd35a627.md). It has natural dimensions equal to the content's size.

The following default styling is included in the UA stylesheet:

```css
:root::view-transition-old(*),
:root::view-transition-new(*) {
  position: absolute;
  inset-block-start: 0;
  inline-size: 100%;
  block-size: auto;

  animation-duration: inherit;
  animation-fill-mode: inherit;
  animation-delay: inherit;
}

/* Keyframes for blending when there are 2 images */
@keyframes -ua-mix-blend-mode-plus-lighter {
  from {
    mix-blend-mode: plus-lighter;
  }
  to {
    mix-blend-mode: plus-lighter;
  }
}

@keyframes -ua-view-transition-fade-in {
  from {
    opacity: 0;
  }
}
```

> [!NOTE]
> Additional view transition styles are also setup to animate `::view-transition-new()`. These are dynamically generated during the view transition; see the specification [setup transition pseudo-elements](https://drafts.csswg.org/css-view-transitions-1/#setup-transition-pseudo-elements) and [update pseudo-element styles](https://drafts.csswg.org/css-view-transitions-1/#update-pseudo-element-styles) sections for more details.

## Syntax

```css-nolint
::view-transition-new([ <pt-name-selector> <pt-class-selector>? ] | <pt-class-selector>) {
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
figcaption {
  view-transition-name: figure-caption;
}

@keyframes grow-x {
  from {
    transform: scaleX(0);
  }
  to {
    transform: scaleX(1);
  }
}

@keyframes shrink-x {
  from {
    transform: scaleX(1);
  }
  to {
    transform: scaleX(0);
  }
}

::view-transition-old(figure-caption),
::view-transition-new(figure-caption) {
  height: auto;
  right: 0;
  left: auto;
  transform-origin: right center;
}

::view-transition-old(figure-caption) {
  animation: 0.25s linear both shrink-x;
}

::view-transition-new(figure-caption) {
  animation: 0.25s 0.25s linear both grow-x;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::view-transition-new)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::view-transition-new)

## See also

- [View Transition API](../web-api/Web-API-View_Transition_API--5fc7f2d06c.md)
- [Smooth transitions with the View Transition API](https://developer.chrome.com/docs/web-platform/view-transitions/)
