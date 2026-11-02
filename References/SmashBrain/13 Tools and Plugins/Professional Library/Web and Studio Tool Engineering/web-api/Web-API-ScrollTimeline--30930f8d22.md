---
title: MDN — ScrollTimeline
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ScrollTimeline
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f3f57a56b03b5c39bf9a7762210a4886c7f3c5c053f4e9b1bd34160b7b22f832
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 291
---

# MDN — ScrollTimeline

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Animation: Animation() constructor](Web-API-Animation-Animation--caf82dd4a7.md) · [Element: animate() method](Web-API-Element-animate--327b01fe89.md) · [ScrollTimeline: ScrollTimeline() constructor](Web-API-ScrollTimeline-ScrollTimeline--2fb285ab88.md) · [ScrollTimeline: axis property](Web-API-ScrollTimeline-axis--11cb51cbd3.md) · [ViewTimeline](Web-API-ViewTimeline--21b6b5b8c0.md) · [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ScrollTimeline) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/scrolltimeline/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/scrolltimeline/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ScrollTimeline`

## Reference text

The **`ScrollTimeline`** interface of the [Web Animations API](https://developer.mozilla.org/en-US/docs/Web/API/Web%20Animations%20API) represents a scroll progress timeline (see [CSS scroll-driven animations](../web-css/Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md) for more details).

Pass a `ScrollTimeline` instance to the [Animation()](Web-API-Animation-Animation--caf82dd4a7.md) constructor or the [animate()](Web-API-Element-animate--327b01fe89.md) method to specify it as the timeline that will control the progress of the animation.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ScrollTimeline)

## Constructor

- [ScrollTimeline()](Web-API-ScrollTimeline-ScrollTimeline--2fb285ab88.md)
  - : Creates a new `ScrollTimeline` object instance.

## Instance properties

_This interface also inherits the properties of its parent, [AnimationTimeline](https://developer.mozilla.org/en-US/docs/Web/API/AnimationTimeline)._

- [source](https://developer.mozilla.org/en-US/docs/Web/API/ScrollTimeline/source) *[read-only]*
  - : Returns a reference to the scrollable element (_scroller_) whose scroll position is driving the progress of the timeline and therefore the animation.
- [axis](Web-API-ScrollTimeline-axis--11cb51cbd3.md) *[read-only]*
  - : Returns an enumerated value representing the scroll axis that is driving the progress of the timeline.

## Instance methods

_This interface inherits the methods of its parent, [AnimationTimeline](https://developer.mozilla.org/en-US/docs/Web/API/AnimationTimeline)._

## Examples

### Displaying the source and axis of a scroll progress timeline

In this example, we animate an element with a `class` of `box` along a view progress timeline — it animates across the screen as the document scrolls. We output the `source` element and scroll `axis` to an `output` element in the top-right corner.

#### HTML

The HTML for the example is shown below.

```html
<div class="content"></div>
<div class="box"></div>
<div class="output"></div>
```

#### CSS

The CSS for the example looks like this:

```css
.content {
  height: 2000px;
}

.box {
  width: 100px;
  height: 100px;
  border-radius: 10px;
  background-color: rebeccapurple;
  position: fixed;
  top: 20px;
  left: 0%;
}

.output {
  font-family: "Helvetica", "Arial", sans-serif;
  position: fixed;
  top: 5px;
  right: 5px;
}
```

#### JavaScript

In the JavaScript, we grab references to the `box` and `output` `<div>`s, then create a new `ScrollTimeline`, specifying that the element that will drive the scroll timeline progress is the document ([html](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md)) element, and the scroll axis is the `block` axis. We then animate the `box` element with the Web Animations API. Last of all, we display the source element and axis in the `output` element.

```js
const box = document.querySelector(".box");
const output = document.querySelector(".output");

const timeline = new ScrollTimeline({
  source: document.documentElement,
  axis: "block",
});

box.animate(
  {
    rotate: ["0deg", "720deg"],
    left: ["0%", "100%"],
  },
  {
    timeline,
  },
);

output.textContent = `Timeline source element: ${timeline.source.nodeName}. Timeline scroll axis: ${timeline.axis}`;
```

#### Result

Scroll to see the box being animated.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ScrollTimeline)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ScrollTimeline)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ScrollTimeline)

## See also

- [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)
- [CSS scroll-driven animations](../web-css/Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md)
- [AnimationTimeline](https://developer.mozilla.org/en-US/docs/Web/API/AnimationTimeline), [ViewTimeline](Web-API-ViewTimeline--21b6b5b8c0.md)
