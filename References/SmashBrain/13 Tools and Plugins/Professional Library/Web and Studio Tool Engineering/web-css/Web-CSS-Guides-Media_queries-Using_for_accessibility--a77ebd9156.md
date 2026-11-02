---
title: MDN — Using media queries for accessibility
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Media_queries/Using_for_accessibility
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9eb295066337ffee5871cb22bb656a153d8a8c2ef72b5f081dd70fea92d45c86
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 338
---

# MDN — Using media queries for accessibility

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Accessibility: What personalization helps browse more safely](../web-accessibility/Web-Accessibility-Guides-Browsing_safely--88c03f49fd.md) · [CSS media queries](Web-CSS-Guides-Media_queries--5f79203313.md) · [`inverted-colors` CSS media feature](Web-CSS-Reference-At-rules--media-inverted-colors--6dd40ac834.md) · [`prefers-color-scheme` CSS media feature](Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md) · [`prefers-contrast` CSS media feature](Web-CSS-Reference-At-rules--media-prefers-contrast--990d02a04a.md) · [`prefers-reduced-motion` CSS media feature](Web-CSS-Reference-At-rules--media-prefers-reduced-motion--ced208205c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Media_queries/Using_for_accessibility) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/media_queries/using_for_accessibility/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/media_queries/using_for_accessibility/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[**CSS media queries**](Web-CSS-Guides-Media_queries--5f79203313.md) can be used to help users with disabilities better experience your website.

## Reduced Motion

Blinking and flashing animation can be problematic for people with cognitive concerns such as Attention Deficit Hyperactivity Disorder (ADHD). Additionally, certain kinds of motion can be a trigger for Vestibular disorders, epilepsy, and migraine and Scotopic sensitivity. Reducing animations or switching animation off completely based on the user's preference can also benefit users with low battery or low-end devices.

The [`prefers-reduced-motion`](Web-CSS-Reference-At-rules--media-prefers-reduced-motion--ced208205c.md) media query enables providing an experience with fewer animations and transitions to users who have set their operating system's accessibility preferences to reduce motion. It has two possible values:

- `no-preference`
  - : Indicates that the user has made no preference known to the system.
- `reduce`
  - : Indicates that user has notified the system that they prefer an interface that minimizes the amount of movement or animation, preferably to the point where all non-essential movement is removed.

### Example

This example has an annoying animation unless you turn on Reduce Motion in [your accessibility preferences](../web-accessibility/Web-Accessibility-Guides-Browsing_safely--88c03f49fd.md).

#### HTML

```html
<div class="animation">animated box</div>
```

#### CSS

```css
.animation {
  animation: vibrate 0.3s linear infinite both;
}

@media (prefers-reduced-motion: reduce) {
  .animation {
    animation: none;
  }
}
```

The value of `prefers-reduced-motion` is `reduce`, not "none". This preference does not mean all animations must be removed, which could be achieved with `* {animation: none !important;}`. Rather, users expect motion animation, including those triggered by user interaction, to be disabled unless the animation is essential to the functionality or the information being conveyed (see [WCAG: Animation from Interactions](https://www.w3.org/WAI/WCAG21/Understanding/animation-from-interactions.html)).

## See also

- [`prefers-contrast`](Web-CSS-Reference-At-rules--media-prefers-contrast--990d02a04a.md): to adjust page styles based on user's contrast preference
- [`prefers-reduced-transparency`](Web-CSS-Reference-At-rules--media-prefers-reduced-transparency--99fda0a3b4.md)
- [`prefers-color-scheme`](Web-CSS-Reference-At-rules--media-prefers-color-scheme--340f672b7d.md)
- [`inverted-colors`](Web-CSS-Reference-At-rules--media-inverted-colors--6dd40ac834.md)
- [Designing With Reduced Motion For Motion Sensitivities](https://www.smashingmagazine.com/2020/09/design-reduced-motion-sensitivities/)
