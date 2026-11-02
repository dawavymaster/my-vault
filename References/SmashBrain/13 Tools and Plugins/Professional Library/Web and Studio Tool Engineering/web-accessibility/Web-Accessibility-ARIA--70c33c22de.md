---
title: MDN — ARIA
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ec529a0bceac673fab06c8c3831e7bf8304911f7b9304180648b20bb39d9c74b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 932
---

# MDN — ARIA

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML: A good basis for accessibility](../learn_web_development/Learn_web_development-Core-Accessibility-HTML--08ce3ad5cc.md) · [ARIA guides](Web-Accessibility-ARIA-Guides--3ee94f8ad9.md) · [ARIA live regions](Web-Accessibility-ARIA-Guides-Live_regions--4cc74eb2ec.md) · [ARIA states and properties (attributes)](Web-Accessibility-ARIA-Reference-Attributes--4075cc4267.md) · [ARIA: aria-valuemax attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-valuemax--2e2f9b8306.md) · [ARIA: aria-valuemin attribute](Web-Accessibility-ARIA-Reference-Attributes-aria-valuemin--841de3e973.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/accessibility/aria/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

Accessible Rich Internet Applications **(<abbr>ARIA</abbr>)** is a set of [roles](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) and [attributes](Web-Accessibility-ARIA-Reference-Attributes--4075cc4267.md) that define ways to make web content and web applications (especially those developed with JavaScript) more accessible to people with disabilities.

ARIA supplements HTML so that interactions and widgets commonly used in applications can be passed to assistive technologies when there is not otherwise a mechanism. For example, ARIA enables accessible JavaScript widgets, form hints and error messages, live content updates, and more.

## Before using ARIA

> [!WARNING]
> Many of these widgets are fully supported in modern browsers. **Developers should prefer using the correct semantic HTML element over using ARIA**, if such an element exists. For instance, native elements have built-in [keyboard accessibility](Web-Accessibility-Guides-Keyboard-navigable_JavaScript_widgets--cca2ce9588.md), roles and states. However, if you choose to use ARIA, you are responsible for mimicking the equivalent browser behavior in script.

[The first rule of ARIA](https://w3c.github.io/using-aria/#rule1) use is "If you can use a native HTML element or attribute with the semantics and behavior you require already built in, instead of re-purposing an element and adding an ARIA role, state or property to make it accessible, then do so."

> [!NOTE]
> There is a saying "No ARIA is better than bad ARIA." In [WebAim's survey of over one million home pages](https://webaim.org/projects/million/#aria), they found that Home pages with ARIA present averaged 41% more detected errors than those without ARIA. While ARIA is designed to make web pages more accessible, if used incorrectly, it can do more harm than good.

Here's the markup for a progress bar widget:

```html
<div
  id="percent-loaded"
  role="progressbar"
  aria-valuenow="75"
  aria-valuemin="0"
  aria-valuemax="100"></div>
```

This progress bar is built using a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md), which has no meaning. We include ARIA roles and properties to add meaning. In this example, the [`role="progressbar"`](Web-Accessibility-ARIA-Reference-Roles-progressbar_role--f20fc69dda.md) attribute informs the browser that this element is actually a JavaScript-powered progress bar widget. The [`aria-valuemin`](Web-Accessibility-ARIA-Reference-Attributes-aria-valuemin--841de3e973.md) and [`aria-valuemax`](Web-Accessibility-ARIA-Reference-Attributes-aria-valuemax--2e2f9b8306.md) attributes specify the minimum and maximum values for the progress bar, and the [`aria-valuenow`](Web-Accessibility-ARIA-Reference-Attributes-aria-valuenow--f111676134.md) describes the current state of it and therefore must be kept updated with JavaScript.

Along with placing them directly in the markup, ARIA attributes can be added to the element and updated dynamically using JavaScript code like this:

```js
// Find the progress bar <div> in the DOM.
const progressBar = document.getElementById("percent-loaded");

// Set its ARIA roles and states,
// so that assistive technologies know what kind of widget it is.
progressBar.setAttribute("role", "progressbar");
progressBar.setAttribute("aria-valuemin", 0);
progressBar.setAttribute("aria-valuemax", 100);

// Create a function that can be called at any time to update
// the value of the progress bar.
function updateProgress(percentComplete) {
  progressBar.setAttribute("aria-valuenow", percentComplete);
}
```

All content that is available to non-assistive technology users must be made available to assistive technologies. Similarly, no features should be included targeting assistive technology users that aren't also accessible to those not using assistive technologies. The above progressbar needs to be styled to make it look like a progressbar.

It would have been much simpler to use the native [progress](../web-html/Web-HTML-Reference-Elements-progress--49b10a16ad.md) element instead:

```html
<progress id="percent-loaded" value="75" max="100">75 %</progress>
```

> [!NOTE]
> The `min` attribute is not allowed for the [progress](../web-html/Web-HTML-Reference-Elements-progress--49b10a16ad.md) element; its minimum value is always `0`.

> [!NOTE]
> HTML landmark elements ([main](../web-html/Web-HTML-Reference-Elements-main--406ead69db.md), [header](../web-html/Web-HTML-Reference-Elements-header--c3fa1c92ff.md), [nav](../web-html/Web-HTML-Reference-Elements-nav--d0fb363bf0.md), etc.) have built-in implicit ARIA roles, so there is no need to duplicate them.

## Support

Like any other web technology, there are varying degrees of support for ARIA. Support is based on the operating system and browser being used, as well as the kind of assistive technology interfacing with it. In addition, the version of the operating system, browser, and assistive technology are contributing factors. Older software versions may not support certain ARIA roles, have only partial support, or misreport its functionality.

It is also important to acknowledge that some people who rely on assistive technology are reluctant to upgrade their software, for fear of losing the ability to interact with their computer and browser. Because of this, it is important to [use semantic HTML elements](../learn_web_development/Learn_web_development-Core-Accessibility-HTML--08ce3ad5cc.md) whenever possible, as semantic HTML has far better support for assistive technology.

It is also important to test your authored ARIA with actual assistive technology. This is because browser emulators and simulators are not really effective for testing full support. Similarly, proxy assistive technology solutions are not sufficient to fully guarantee functionality.

## Reference

The [ARIA reference](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference) is a comprehensive list of ARIA attributes and roles that are documented on MDN.

- [ARIA roles](Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md)
  - : ARIA roles can be used to describe elements that don't natively exist in HTML or those which exist but don't yet have wide browser support.
- [ARIA states and properties (attributes)](Web-Accessibility-ARIA-Reference-Attributes--4075cc4267.md)
  - : ARIA attributes enable modifying an element's states and properties as defined in the accessibility tree.

## Guides

The [ARIA guides](Web-Accessibility-ARIA-Guides--3ee94f8ad9.md) are resources that help you improve the accessibility of web page features such as tables, forms, and keyboard-navigation.

## Standardization efforts

- [WAI-ARIA specification](https://w3c.github.io/aria/)
  - : The W3C specification itself.
- [WAI-ARIA authoring practices](https://www.w3.org/WAI/ARIA/apg/)
  - : The official best practices documents how best to ARIA-ify common widgets and interactions. An excellent resource.

## ARIA for scripted widgets

- [Writing keyboard-navigable JavaScript widgets](Web-Accessibility-Guides-Keyboard-navigable_JavaScript_widgets--cca2ce9588.md)
  - : Built-in elements like [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md), [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md), etc. have built-in keyboard accessibility. If you 'fake' these with [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md)s and ARIA, you must ensure your widgets are keyboard accessible.
- [Live regions](Web-Accessibility-ARIA-Guides-Live_regions--4cc74eb2ec.md)
  - : Live regions provide suggestions to screen readers about how to handle changes to the contents of a page.

## Videos

The following talks are a great way to understand ARIA:

[ARIA, Accessibility APIs and coding like you give a damn! – Léonie Watson](https://www.youtube.com/watch?v=qdB8SRhqvFc)
