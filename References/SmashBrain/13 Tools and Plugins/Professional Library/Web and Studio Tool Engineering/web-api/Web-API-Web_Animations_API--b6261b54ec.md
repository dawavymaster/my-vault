---
title: MDN — Web Animations API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Web_Animations_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a7997176d78d92d7b20bcfa79f5df59aa0e3b37dfa1a8f66ba8b043312d467e0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 477
---

# MDN — Web Animations API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Animation](Web-API-Animation--17408d4e35.md) · [Animation: Animation() constructor](Web-API-Animation-Animation--caf82dd4a7.md) · [AnimationEvent](Web-API-AnimationEvent--b6f27cb49f.md) · [Document](Web-API-Document--50ea3a2869.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: animate() method](Web-API-Element-animate--327b01fe89.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Web_Animations_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_animations_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_animations_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- spec-urls: `https://drafts.csswg.org/web-animations/`

## Reference text

[MDN DefaultAPISidebar — Web Animations](https://developer.mozilla.org/en-US/docs/Web/API/Web_Animations_API)

The **Web Animations API** allows for synchronizing and timing changes to the presentation of a Web page, i.e., animation of DOM elements. It does so by combining two models: the Timing Model and the Animation Model.

## Concepts and usage

The Web Animations API provides a common language for browsers and developers to describe animations on DOM elements. To get more information on the concepts behind the API and how to use it, read [Using the Web Animations API](Web-API-Web_Animations_API-Using_the_Web_Animations_API--4500059bad.md).

### Accessibility

Blinking and flashing animation can be problematic for people with cognitive concerns such as Attention Deficit Hyperactivity Disorder (ADHD). Additionally, certain kinds of motion can be a trigger for Vestibular disorders, epilepsy, and migraine, and Scotopic sensitivity.

Consider providing a mechanism for pausing or disabling animation, as well as using the [Reduced Motion Media Query](../web-css/Web-CSS-Reference-At-rules--media-prefers-reduced-motion--ced208205c.md) (or equivalent [user agent client hint](../web-http/Web-HTTP-Guides-Client_hints--ad1b5b9ce2.md) [Sec-CH-Prefers-Reduced-Motion](../web-http/Web-HTTP-Reference-Headers-Sec-CH-Prefers-Reduced-Motion--ac8960283b.md)) to create a complementary experience for users who have expressed a preference for no animated experiences.

- [Designing Safer Web Animation For Motion Sensitivity · An A List Apart Article](https://alistapart.com/article/designing-safer-web-animation-for-motion-sensitivity/)
- [An Introduction to the Reduced Motion Media Query | CSS-Tricks](https://css-tricks.com/introduction-reduced-motion-media-query/)
- [Responsive Design for Motion | WebKit](https://webkit.org/blog/7551/responsive-design-for-motion/)
- [MDN Understanding WCAG, Guideline 2.2 explanations](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Operable--458c657409.md)
- [Understanding Success Criterion 2.2.2 | W3C Understanding WCAG 2.0](https://www.w3.org/TR/UNDERSTANDING-WCAG20/time-limits-pause.html)

## Web Animations interfaces

- [Animation](Web-API-Animation--17408d4e35.md)
  - : Provides playback controls and a timeline for an animation node or source. Can take an object created with the [KeyframeEffect()](Web-API-KeyframeEffect-KeyframeEffect--74fff209cd.md) constructor.
- [KeyframeEffect](Web-API-KeyframeEffect--7b819aad49.md)
  - : Describes sets of animatable properties and values, called **keyframes** and their timing options. These can then be played using the [Animation()](Web-API-Animation-Animation--caf82dd4a7.md) constructor.
- [AnimationTimeline](https://developer.mozilla.org/en-US/docs/Web/API/AnimationTimeline)
  - : Represents the timeline of animation. This interface exists to define timeline features (inherited by [DocumentTimeline](https://developer.mozilla.org/en-US/docs/Web/API/DocumentTimeline) and future timeline objects) and is not itself accessed by developers.
- [AnimationEvent](Web-API-AnimationEvent--b6f27cb49f.md)
  - : Part of the [CSS Animations](../web-css/Web-CSS-Guides-Animations--e40e6db0ad.md) module, capturing the animation name and elapsed time.
- [DocumentTimeline](https://developer.mozilla.org/en-US/docs/Web/API/DocumentTimeline)
  - : Represents animation timelines, including the default document timeline (accessed using the [Document.timeline](https://developer.mozilla.org/en-US/docs/Web/API/Document/timeline) property).

## Extensions to other interfaces

The Web Animations API adds features to [document](Web-API-Document--50ea3a2869.md) and [element](Web-API-Element--269bf6482f.md).

### Extensions to the `Document` interface

- [document.timeline](https://developer.mozilla.org/en-US/docs/Web/API/document/timeline)
  - : The `DocumentTimeline` object representing the default document timeline.
- [document.getAnimations()](https://developer.mozilla.org/en-US/docs/Web/API/document/getAnimations)
  - : Returns an Array of [Animation](Web-API-Animation--17408d4e35.md) objects currently in effect on elements in the `document`.

### Extensions to the `Element` interface

- [Element.animate()](Web-API-Element-animate--327b01fe89.md)
  - : A shortcut method for creating and playing an animation on an element. It returns the created [Animation](Web-API-Animation--17408d4e35.md) object instance.
- [Element.getAnimations()](Web-API-Element-getAnimations--d93d2be750.md)
  - : Returns an Array of [Animation](Web-API-Animation--17408d4e35.md) objects currently affecting an element or which are scheduled to do so in the future.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Web_Animations_API)

## See also

- CSS [animation](../web-css/Web-CSS-Reference-Properties-animation--7e44d06d6b.md) shorthand property
- CSS [animation-timeline](../web-css/Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md) property
- [Using the Web Animations API](Web-API-Web_Animations_API-Using_the_Web_Animations_API--4500059bad.md)
- [Using CSS animations](../web-css/Web-CSS-Guides-Animations-Using--529aa3a3f6.md)
- [CSS animations](../web-css/Web-CSS-Guides-Animations--e40e6db0ad.md) module
- [CSS scroll-driven animations](../web-css/Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md) module
