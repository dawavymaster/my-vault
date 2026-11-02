---
title: MDN — `@view-transition` CSS at-rule
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@view-transition
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 204a3fb00062047c2a0880d0e1e7930d1a84e1dc18ad9a10a5f315fe624fbc79
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 445
---

# MDN — `@view-transition` CSS at-rule

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [View Transition API](../web-api/Web-API-View_Transition_API--5fc7f2d06c.md) · [Using view transition types](../web-api/Web-API-View_Transition_API-Using_types--9234027e49.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [At-rules](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) · [`@keyframes` CSS at-rule](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) · [CSS at-rule functions](Web-CSS-Reference-At-rules-At-rule_functions--d007570d32.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@view-transition) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@view-transition/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@view-transition/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-at-rule`
- browser-compat: `css.at-rules.view-transition`

## Reference text

The **`@view-transition`** [CSS](Web-CSS--2f6ea8623d.md) [at-rule](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) is used to opt in the current and destination documents to undergo a [view transition](../web-api/Web-API-View_Transition_API--5fc7f2d06c.md), in the case of a cross-document navigation.

For a cross-document view transition to work, the current and destination documents of the navigation need to be on the same origin.

## Syntax

```css
@view-transition {
  navigation: auto | none;
  types: none | <custom-ident>#;
}
```

### Descriptors

- `navigation`
  - : A keyword specifying the effect this at-rule will have on the document's view transition behavior. Possible values are:
    - `auto`
      - : The document will undergo a view transition when taking part in a navigation, provided the navigation is [same-origin](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md), without cross-origin redirects, and its [navigationType](https://developer.mozilla.org/en-US/docs/Web/API/NavigateEvent/navigationType) is `traverse`, `push`, or `replace`. In the case of `push` or `replace`, the navigation must be initiated by a user interacting with the page content, not by a browser UI feature.
    - `none`
      - : The document will not undergo a view transition.

- `types`
  - : Specifies the view transition [types](../web-api/Web-API-View_Transition_API-Using_types--9234027e49.md) to set on the active view transition for the current and destination documents. Possible values are:
    - `<custom-ident>+`
      - : One or more space-separated [&lt;custom-ident&gt;](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md) values representing the types to set.
    - `none`
      - : No types are set.

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@view-transition)

## Examples

### Transitioning page view

The following code snippets show key concepts used in a page transition demo.
The demo uses cross-document view-transitions; a half second transition that occurs when navigating between two pages of a site.
For the full demo, see the [View transitions multi-page app demo](https://mdn.github.io/dom-examples/view-transitions/mpa/).

The `@view-transition` at-rule is specified in the CSS for both your current and destination documents of a navigation to opt them both in to the view transition:

```css
@view-transition {
  navigation: auto;
}
```

In addition to the `@view-transition` at-rule, we use the [@keyframes](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) at-rule to define two keyframe animations and use the [animation](Web-CSS-Reference-Properties-animation--7e44d06d6b.md) shorthand property to apply those keyframe animations to the elements in the outbound ([::view-transition-old()](Web-CSS-Reference-Selectors--view-transition-old--f10fe7007a.md)) and inbound ([::view-transition-new()](Web-CSS-Reference-Selectors--view-transition-new--86fa2308a8.md)) pages that we want to animate.

```css
/* Create a custom animation */
@keyframes move-out {
  from {
    transform: translateY(0%);
  }

  to {
    transform: translateY(-100%);
  }
}

@keyframes move-in {
  from {
    transform: translateY(100%);
  }

  to {
    transform: translateY(0%);
  }
}

/* Apply the custom animation to the old and new page states */
::view-transition-old(root) {
  animation: 0.4s ease-in both move-out;
}

::view-transition-new(root) {
  animation: 0.4s ease-in both move-in;
}
```

See this [transitions multi-page app](https://mdn.github.io/dom-examples/view-transitions/mpa/) demo live.

### Using view transition types

Our [MPA transition types example](https://mdn.github.io/dom-examples/view-transitions/mpa-chapter-nav-transition-types/) ([source code](https://github.com/mdn/dom-examples/tree/main/view-transitions/mpa-chapter-nav-transition-types)) demonstrates how to use `types` via `@view-transition`:

```css
@view-transition {
  navigation: auto;
  types: slide;
}
```

See [Using types with cross-document view transitions via `@view-transition`](../web-api/Web-API-View_Transition_API-Using_types--9234027e49.md) for a walkthrough of the referenced example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@view-transition)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@view-transition)

## See also

- [::view-transition](https://developer.mozilla.org/en-US/docs/Web/CSS/::view-transition)
- [::view-transition-new()](Web-CSS-Reference-Selectors--view-transition-new--86fa2308a8.md)
- [::view-transition-old()](Web-CSS-Reference-Selectors--view-transition-old--f10fe7007a.md)
- [::view-transition-group()](Web-CSS-Reference-Selectors--view-transition-group--da8ca977f0.md)
- [::view-transition-image-pair()](Web-CSS-Reference-Selectors--view-transition-image-pair--103fa4689a.md)
- [View Transition API](../web-api/Web-API-View_Transition_API--5fc7f2d06c.md)
- [Using view transition types](../web-api/Web-API-View_Transition_API-Using_types--9234027e49.md)
- [CSS at-rules](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md)
- [CSS at-rule functions](Web-CSS-Reference-At-rules-At-rule_functions--d007570d32.md)
