---
title: 'MDN — IntersectionObserver: scrollMargin property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/scrollMargin
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6dc9355bcb439d4ff75a74c07b575b4ffbe2b6deb66c2ff7f6bdd61eace09f1a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 667
---

# MDN — IntersectionObserver: scrollMargin property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [IntersectionObserver](Web-API-IntersectionObserver--561e97a8d3.md) · [IntersectionObserver: observe() method](Web-API-IntersectionObserver-observe--7c9207e939.md) · [IntersectionObserver: rootMargin property](Web-API-IntersectionObserver-rootMargin--d696cfa923.md) · [Intersection Observer API](Web-API-Intersection_Observer_API--1f86403826.md) · [`margin` CSS property](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md) · [`<div>` HTML content division element](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/scrollMargin) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/intersectionobserver/scrollmargin/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/intersectionobserver/scrollmargin/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.IntersectionObserver.scrollMargin`

## Reference text

The **`scrollMargin`** read-only property of the [IntersectionObserver](Web-API-IntersectionObserver--561e97a8d3.md) interface adds a margin to all nested [scroll containers](https://developer.mozilla.org/en-US/docs/Glossary/scroll%20container) within the root element, including the root element if it is a scroll container.

This grows or shrinks the clipping rectangle of the scrollable containers before calculating intersections.
This lets you, for example, adjust the bounds of the scroll container so that the target element is considered visible even if its pixels are not yet displayed in the container's viewport, or to treat the target as partially hidden if an edge is too close to the edge of the container's bounding box.

Note that if the root element is also a scrollable container, then the `scrollMargin` and [rootMargin](Web-API-IntersectionObserver-rootMargin--d696cfa923.md) are combined to determine the effective bounding rectangle used for calculating intersections with the target.

For more information see [The intersection root and scroll margin](Web-API-Intersection_Observer_API--1f86403826.md) in the API overview.

## Value

A string, formatted similarly to the CSS [margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md) property's value.

The specified margin defines offsets for one or more sides of a scroll container clipping rectangle.
If `scrollMargin` isn't specified when the object was instantiated, it defaults to the string `"0px 0px 0px 0px"`.

## Example

### Carousel with scroll margin

This example defines a scrollable box (the root element), which contains an image carousel that is initially out of view.
An observer on the root element observes the image element targets within the carousel.
When an image element starts to intersect with the root element, the image is loaded, the intersection is logged, and the observer is removed.

The example allows you to modify the `scrollMargin` in order to see how this changes when targets within the carousel scrollable container start to intersect.

#### HTML

```html hidden
<button id="reset" type="button">Reset</button>
```

The code below defines the `root-container` [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element, which we will use as the root element of the intersection observer.
This in turn contains a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element that is used to push the other elements out of view "by default", a `carousel` `<div>` , and a `margin-indicator` (used to indicate the size of the margin applied to scrollable elements within the root element).

The [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) elements within the carousel have a `data-src` attribute that contains a file name.
In our observer code, we will use this attribute to set the `img.src` when each image starts to intersect with the root element, which will load the image.

```html
<div id="root-container">
  <p>content before (scroll down to carousel)</p>

  <div class="flex-container">
    <div class="carousel">
      <img
        src=""
        data-src="ballon-portrait.jpg"
        class="lazy-carousel-img"
        alt="Balloon portrait" />
      <img
        src=""
        data-src="balloon-small.jpg"
        class="lazy-carousel-img"
        alt="balloon-small" />
      <img
        src=""
        data-src="surfer.jpg"
        class="lazy-carousel-img"
        alt="surfer" />
      <img
        src=""
        data-src="border-diamonds.png"
        class="lazy-carousel-img"
        alt="border-diamonds" />
      <img src="" data-src="fire.png" class="lazy-carousel-img" alt="fire" />
      <img
        src=""
        data-src="puppy-header.jpg"
        class="lazy-carousel-img"
        alt="puppy" />
      <img src="" data-src="moon.jpg" class="lazy-carousel-img" alt="moon" />
      <img src="" data-src="rhino.jpg" class="lazy-carousel-img" alt="rhino" />
    </div>
    <div id="margin-indicator"></div>
  </div>
  <p>content after</p>
</div>
```

```html
<div class="controls">
  <label>
    Set the right margin of the scroll root:
    <input id="margin" type="number" value="0" step="5" />px
  </label>
</div>
```

```html hidden
<pre id="log"></pre>
```

#### CSS

```css
#root-container {
  height: 250px;
  overflow-y: auto;
  border: solid blue;
}

p {
  height: 50vh;
}

.flex-container {
  display: flex;
}

#margin-indicator {
  position: relative;
  height: 100px;
  width: 1px;
  background-color: red;
  opacity: 0.5;
  display: flex;
}

.carousel {
  width: 300px;
  overflow-x: auto;
  scroll-snap-type: x mandatory;
  display: flex;
  border: solid;
  /* outline: 200px solid rgba(0, 0, 0, 0.1); */
}
.carousel img {
  scroll-snap-stop: always;
  scroll-snap-align: start;
  display: block;
  width: 195px;
  height: 99px;
  min-width: 195px;
  min-height: 99px;
  margin-right: 10px;
  background-color: #eeeeee; /* Placeholder background */
}

.controls {
  margin-top: 10px;
}
```

```css hidden
#log {
  height: 100px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

#### JavaScript

```js hidden
const reload = document.querySelector("#reset");

reload.addEventListener("click", () => {
  window.location.reload(true);
});

const logElement = document.querySelector("#log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

The first part of the code defines the function `createImageObserver()` that we use to create `IntersectionObserver` objects and assign to the `imageObserver` variable.
We use a function because observer options can't be changed after construction, and we want to be able to demonstrate the effects of different `scrollMargin` values.

The `IntersectionObserver` is created with no `rootMargin`, a near-zero `threshold`, and a `scrollMargin` that takes its value from the `margin` input, and that will be applied to all sides of the scroll container.

The callback is called for all observed targets.
For intersecting targets it sets the `img.src` to the name of the image to be loaded (from the `img.dataset.src`), logs the intersection, and then stops observing the image.

The code at the end of the function calls [IntersectionObserver.observe()](Web-API-IntersectionObserver-observe--7c9207e939.md) on each image to start the observer.

```js
const rootContainer = document.getElementById("root-container");
const marginIndicator = document.getElementById("margin-indicator");
const carousel = document.querySelector(".carousel");
const lazyImages = carousel.querySelectorAll(".lazy-carousel-img");
let imageObserver;

function createImageObserver() {
  if (imageObserver) {
    imageObserver.disconnect();
  }

  let observerOptions = {
    root: rootContainer,
    rootMargin: "0px", // No extra margin
    scrollMargin: `${margin.valueAsNumber}px`, // No extra margin / Can be set
    threshold: 0.01, // Trigger when 1% of the image is visible
  };

  imageObserver = new IntersectionObserver((entries, observer) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        const img = entry.target;
        log(`intersect: ${img.dataset.src}`); // Only on first intersection
        img.src = `https://mdn.github.io/shared-assets/images/examples/${img.dataset.src}`; // Load image by setting src
        img.classList.remove("lazy-carousel-img"); // Remove the class
        observer.unobserve(img); // Stop observing once loaded
      }
    });
  }, observerOptions);

  if (margin.valueAsNumber < 0) {
    marginIndicator.style.width = `${-margin.valueAsNumber}px`;
    marginIndicator.style.left = `${margin.valueAsNumber}px`;
    marginIndicator.style.backgroundColor = "blue";
  } else {
    marginIndicator.style.width = `${margin.valueAsNumber}px`;
    marginIndicator.style.left = "0px";
    marginIndicator.style.backgroundColor = "green";
  }

  lazyImages.forEach((image) => {
    imageObserver.observe(image); // Start observing each image
  });
}
```

The following code creates the observer using `createImageObserver()` on start and whenever the `margin` input value is changed.
If the `IntersectionObserver` interface isn't supported, it loads all the images immediately.

```js
if ("IntersectionObserver" in window) {
  createImageObserver();
  margin.addEventListener("input", () => {
    createImageObserver();
  });
} else {
  // Fallback for browsers that don't support Intersection Observer
  // Loads all images immediately if Intersection Observer is not supported.
  lazyImages.forEach((img) => {
    img.src = img.dataset.src;
    img.classList.remove("lazy-carousel-img");
  });
  console.warn(
    "Intersection Observer not supported. All carousel images loaded.",
  );
}
```

#### Results

Scroll down to display the carousel.
The visible images should immediately load.
If you scroll the carousel right, you should observe that the images are loaded as soon as the element becomes visible.

You can use the provided control to change the scroll margin percentage (after resetting the example)
If you set a positive value like 20px the clip rectangle of the scroll container will be increased by 20px, and you should observe that images are detected and loaded before they come into view.
Similarly, a negative value will mean that the intersection is detected once images are already in view.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/scrollMargin)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/scrollMargin)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/IntersectionObserver/scrollMargin)
