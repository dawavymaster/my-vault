---
title: MDN — `view()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-timeline/view
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 40c83ae0c4d750b591435b6d8f6f91154b660ca359068301a9da289182130663
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 809
---

# MDN — `view()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Scroll container](../glossary/Glossary-Scroll_container--a79b6c362a.md) · [ViewTimeline](../web-api/Web-API-ViewTimeline--21b6b5b8c0.md) · [Web Animations API](../web-api/Web-API-Web_Animations_API--b6261b54ec.md) · [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) · [Using CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md) · [CSS scroll-driven animations](Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-timeline/view) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/animation-timeline/view/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/animation-timeline/view/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.properties.animation-timeline.view`

## Reference text

The **`view()`** [CSS function](Web-CSS-Reference-Values-Functions--3a99218b28.md) is used with the [animation-timeline](Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md) property to create an [anonymous view progress timeline](Web-CSS-Guides-Scroll-driven_animations-Timelines--109d7050bd.md) based on when an element comes into view inside its nearest [scroll container](https://developer.mozilla.org/en-US/docs/Glossary/scroll%20container). You can adjust the tracking axis and the optional insets to control when the element is considered "in view".

## Syntax

```css
/* No parameters */
animation-timeline: view();

/* Axis parameter */
animation-timeline: view(block);
animation-timeline: view(x);

/* Inset parameter */
animation-timeline: view(auto);
animation-timeline: view(20%);
animation-timeline: view(200px);
animation-timeline: view(20% 40%);
animation-timeline: view(20% 200px);
animation-timeline: view(100px 200px);
animation-timeline: view(auto 200px);

/* Axis and inset parameters */
animation-timeline: view(block auto);
animation-timeline: view(inline 20%);
animation-timeline: view(x 200px auto);
```

### Parameters

- `<axis>`
  - : Specifies the scroll direction used by the view progress timeline. The value can be one of the [axis](Web-CSS-Reference-Values-axis--13e9fdd1da.md) keywords: `block`, `inline`, `x`, or `y`. The default value is `block`.
- `<view-timeline-inset>`
  - : Specifies the inset area that defines when an element is considered "in view". The value can be the keyword `auto` or up to two [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage) values.

## Description

A view progress timeline progresses based on changes in the visibility of a subject element inside its nearest scroll container. The `view()` function is used with the [animation-timeline](Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md) property to create such a view progress timeline.

The function's parameters can specify the scrollbar axis along which timeline progress is tracked and insets that adjust the position of the box in which the subject is considered visible.

- **Axis**: By default, `view()` uses the block axis. You can change this by providing an explicit `<axis>` value. If the chosen axis does not contain a scrollbar, then the animation timeline will be inactive (zero progress).
- **Inset**: By default, the timeline is at `0%` (the `from` keyframe in the [@keyframes](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) animation) when the subject is first visible at one edge of the scroller, and at `100%` (the `to` keyframe) when the subject's outer border edge reaches the opposite edge of the scroller. You can control these points with the `<view-timeline-inset>` parameters.
  The animation lasts as long as the element is in the inset-adjusted view. The inset is used to determine whether the element is in view, which in turn determines the length of the animation timeline. The inset consists of up to two values, each of which can be either `auto` or a [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage).
  - The first value defines the start, an inward offset from the scrollport's beginning.
  - The second value, if present, specifies the end, an inward offset from the scrollport's end. If the value is greater than `0`, it specifies an inset (positive). A negative value defines an outset adjustment to the [scrollport](../glossary/Glossary-Scroll_container--a79b6c362a.md).

The axis and inset components can be specified in any order. Within the inset component, the first value defines the start inset, and the second value defines the end inset.

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-timeline/view)

## Examples

### Creating an anonymous view progress timeline using `view()`

In this example, we create an anonymous view progress timeline for the element with the `subject` and `animation` classes using `animation-timeline: view()`. The result is that as you scroll the document, this element animates as it moves upward through the document.

#### HTML

In the middle of the text, we include the following (note that the HTML includes a lot of content that we've hidden for brevity):

```html live-sample__not_included_in_result
<div class="subject-container">
  <div class="subject animation"></div>
</div>
```

```html hidden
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
    Dolor sed viverra ipsum nunc aliquet. Sed sed risus pretium quam vulputate
    dignissim. Tortor aliquam nulla facilisi cras. A erat nam at lectus urna
    duis convallis convallis. Nibh ipsum consequat nisl vel pretium lectus.
    Sagittis aliquam malesuada bibendum arcu vitae elementum. Malesuada bibendum
    arcu vitae elementum curabitur vitae nunc sed velit.
  </p>

  <div class="subject-container">
    <div class="subject animation"></div>
  </div>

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
</div>
```

We also include two overlays to enable visualizing the animation range:

```html
<div class="overlay top">inset start 50%</div>
<div class="overlay bottom">inset end 10%</div>
```

#### CSS

The styles for the `subject` and `subject-container` include:

```css
.subject {
  width: 300px;
  height: 200px;
  background-color: deeppink;
}
.subject-container {
  border: 2px dashed black;
  width: 300px;
  margin: 0 auto;
}
```

The `subject-container` class shows the bounds of the animation. We define `top` and `bottom` overlays to mark the inset-adjusted scrollport.

```css
.overlay {
  position: fixed;
}

.top {
  top: 0;
  height: 50%;
}

.bottom {
  bottom: 0;
  height: 10%;
}
```

The `<div>` element with the `subject` class is also given a class of `animation`. The `grow` animation causes the `subject` element to grow or shrink. The `animation-timeline: view(block 50% 10%)` rule sets the element to be animated as it progresses through the view progress timeline created by its nearest scroll container (in this case, the document's root element).

While scrolling down, note how the inset values `50% 10%` cause the animation to start when the element is 10% from the bottom of the scrollport and to finish when it is 50% from the top. As the animation progresses along the timeline, the `subject` grows. When scrolling up the animation proceeds in the reverse direction, starting at 50% from the top, moving backward through the keyframes, and ending at 10% from the bottom. So, as the animation runs backward, the `subject` shrinks.

An important point to remember is that the animation lasts only as long as the `subject` element is within view, which is defined here by `50% 10%` inset values.

```css
.animation {
  animation-timeline: view(block 50% 10%);
  animation-name: grow;
  animation-timing-function: linear;
}

@keyframes grow {
  from {
    transform: scaleX(0);
  }

  to {
    transform: scaleX(1);
  }
}
```

```css hidden
.content {
  width: 75%;
  max-width: 800px;
  margin: 0 auto;
}

p {
  font-size: 1.5rem;
  line-height: 1.8;
}

.overlay {
  width: 100%;
  background-color: #f5deb3aa;
  display: flex;
  font-size: 1.2rem;
  font-weight: bold;
  color: red;
  justify-content: flex-end;
}
.top {
  align-items: end;
}

@layer no-support {
  @supports not (animation-timeline: view()) {
    body::after {
      content: "Your browser doesn't support the CSS `view()` function.";
      background-color: wheat;
      display: block;
      text-align: center;
      padding: 1rem 0;

      position: absolute;
      inset: 0;
      bottom: auto;
    }
  }
}
```

The rest of the CSS is hidden for brevity.

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-timeline/view)

Scroll to see the element with the `subject` class animate as it enters and leaves the adjusted inset view.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-timeline/view)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-timeline/view)

## See also

- [animation-timeline](Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md)
- [Scroll-driven animation timelines](Web-CSS-Guides-Scroll-driven_animations-Timelines--109d7050bd.md)
- [Using CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md)
- [CSS scroll-driven animations](Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md) module
- [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) module
- [ViewTimeline](../web-api/Web-API-ViewTimeline--21b6b5b8c0.md)
- [Web Animations API](../web-api/Web-API-Web_Animations_API--b6261b54ec.md)
