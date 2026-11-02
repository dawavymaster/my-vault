---
title: MDN — ViewTimeline
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ViewTimeline
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1dc19b8558647a193654b6e06e1d7fc8993bfea59cdfc0b0196589970a988498
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 363
---

# MDN — ViewTimeline

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Animation: Animation() constructor](Web-API-Animation-Animation--caf82dd4a7.md) · [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) · [Element: animate() method](Web-API-Element-animate--327b01fe89.md) · [ScrollTimeline](Web-API-ScrollTimeline--30930f8d22.md) · [ViewTimeline: ViewTimeline() constructor](Web-API-ViewTimeline-ViewTimeline--abc44b49c1.md) · [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ViewTimeline) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/viewtimeline/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/viewtimeline/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ViewTimeline`

## Reference text

The **`ViewTimeline`** interface of the [Web Animations API](https://developer.mozilla.org/en-US/docs/Web/API/Web%20Animations%20API) represents a view progress timeline (see [CSS scroll-driven animations](../web-css/Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md) for more details).

Pass a `ViewTimeline` instance to the [Animation()](Web-API-Animation-Animation--caf82dd4a7.md) constructor or the [animate()](Web-API-Element-animate--327b01fe89.md) method to specify it as the timeline that will control the progress of the animation.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ViewTimeline)

## Constructor

- [ViewTimeline()](Web-API-ViewTimeline-ViewTimeline--abc44b49c1.md)
  - : Creates a new `ViewTimeline` object instance.

## Instance properties

_This interface also inherits the properties of its parent, [ScrollTimeline](Web-API-ScrollTimeline--30930f8d22.md)._

- [subject](https://developer.mozilla.org/en-US/docs/Web/API/ViewTimeline/subject) *[read-only]*
  - : Returns a reference to the subject element whose visibility within its nearest ancestor scrollable element (scroller) is driving the progress of the timeline and therefore the animation.
- [startOffset](https://developer.mozilla.org/en-US/docs/Web/API/ViewTimeline/startOffset) *[read-only]*
  - : Returns a [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) representing the starting (0% progress) scroll position of the timeline as an offset from the start of the overflowing section of content in the scroller.
- [endOffset](https://developer.mozilla.org/en-US/docs/Web/API/ViewTimeline/endOffset) *[read-only]*
  - : Returns a [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) representing the ending (100% progress) scroll position of the timeline as an offset from the start of the overflowing section of content in the scroller.

## Instance methods

_This interface inherits the methods of its parent, [ScrollTimeline](Web-API-ScrollTimeline--30930f8d22.md)._

## Examples

### Displaying the subject and offsets of a view progress timeline

In this example, we animate an element with a `class` of `subject` along a view progress timeline — it animates when moved upwards through the document as it scrolls. We also output the `subject`, `startOffset`, and `endOffset` values to an output element in the top-right corner.

#### HTML

The HTML for the example is shown below.

```html
<div class="content">
  <h1>Content</h1>

  <p>
    Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod
    tempor incididunt ut labore et dolore magna aliqua. Risus quis varius quam
    quisque id. Et ligula ullamcorper malesuada proin libero nunc consequat
    interdum varius. Elit ullamcorper dignissim cras tincidunt lobortis feugiat
    vivamus at augue.
  </p>

  <p>
    Dolor sed viverra ipsum nunc aliquet. Sed risus pretium quam vulputate
    dignissim. Tortor aliquam nulla facilisi cras. A erat nam at lectus urna
    duis convallis convallis. Nibh ipsum consequat nisl vel pretium lectus.
    Sagittis aliquam malesuada bibendum arcu vitae elementum. Malesuada bibendum
    arcu vitae elementum curabitur vitae nunc sed velit.
  </p>

  <div class="subject animation"></div>

  <p>
    Adipiscing enim eu turpis egestas pretium aenean pharetra magna ac. Arcu
    cursus vitae congue mauris rhoncus aenean vel. Sit amet cursus sit amet
    dictum. Augue neque gravida in fermentum et. Gravida rutrum quisque non
    tellus orci ac auctor augue mauris. Risus quis varius quam quisque id diam
    vel quam elementum. Nibh praesent tristique magna sit amet purus gravida
    quis. Duis ultricies lacus sed turpis tincidunt id aliquet. In egestas erat
    imperdiet sed euismod nisi. Eget egestas purus viverra accumsan in nisl nisi
    scelerisque. Netus et malesuada fames ac.
  </p>

  <div class="output"></div>
</div>
```

#### CSS

The CSS for the example looks like this:

```css
.subject {
  width: 300px;
  height: 200px;
  margin: 0 auto;
  background-color: deeppink;
}

.content {
  width: 75%;
  max-width: 800px;
  margin: 0 auto;
}

.output {
  position: fixed;
  top: 5px;
  right: 5px;
}

p,
h1,
div {
  font-family: "Helvetica", "Arial", sans-serif;
}

h1 {
  font-size: 3rem;
}

p {
  font-size: 1.5rem;
  line-height: 1.5;
}
```

#### JavaScript

In the JavaScript, we grab references to the `subject` and `output` `<div>`s, then create a new `ViewTimeline`, associating it with the `subject` element to specify that the timeline progress is based on this element's visibility through its scrolling ancestor, setting a `block` axis, and setting `inset` values to adjust the position of the box in which the subject is deemed to be visible.

We then animate the `subject` element with the Web Animations API. Last of all, we display the `subject`, `startOffset`, and `endOffset` values in the `output` element.

```js
const subject = document.querySelector(".subject");
const output = document.querySelector(".output");

const timeline = new ViewTimeline({
  subject,
  axis: "block",
  inset: [CSS.px("200"), CSS.px("300")],
});

subject.animate(
  {
    opacity: [0, 1],
    transform: ["scaleX(0)", "scaleX(1)"],
  },
  {
    fill: "both",
    timeline,
  },
);

output.textContent += `Subject element: ${timeline.subject.nodeName}, `;
output.textContent += `start offset: ${timeline.startOffset}, `;
output.textContent += `end offset: ${timeline.endOffset}.`;
```

#### Result

Scroll to see the subject element being animated.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ViewTimeline)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ViewTimeline)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ViewTimeline)

## See also

- [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)
- [CSS scroll-driven animations](../web-css/Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md)
- [AnimationTimeline](https://developer.mozilla.org/en-US/docs/Web/API/AnimationTimeline), [ScrollTimeline](Web-API-ScrollTimeline--30930f8d22.md)
