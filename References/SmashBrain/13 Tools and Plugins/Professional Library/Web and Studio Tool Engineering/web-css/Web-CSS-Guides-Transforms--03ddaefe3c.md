---
title: MDN — CSS transforms
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Transforms
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 393724ddcbeb1d2166c447fab6959f86d28c5d1e8469d5fc324afab86b344ff4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 488
---

# MDN — CSS transforms

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) · [Coordinate systems](../web-api/Web-API-CSSOM_view_API-Coordinate_systems--2f5008cfdd.md) · [Matrix math for the web](../web-api/Web-API-WebGL_API-Matrix_math_for_the_web--d2ac1bbd55.md) · [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) · [Using CSS transforms](Web-CSS-Guides-Transforms-Using--ad5981b56f.md) · [CSS transitions](Web-CSS-Guides-Transitions--20447be368.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Transforms) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/transforms/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/transforms/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `['https://drafts.csswg.org/css-transforms/', 'https://drafts.csswg.org/css-transforms-2/']`

## Reference text

The **CSS transforms** module defines how elements styled with CSS can be transformed in two-dimensional or three-dimensional space.

## CSS transforms in action

Use the sliders in the example below to modify the translation, rotation, scale, and skew CSS transform properties of the cube in 3D space. As you move the cube through 3D space, notice the way it interacts with the element labeled `z:0px`, which is located at the 3D position `(0, 0, 0)`.

```html hidden live-sample___transforms
<article>
  <fieldset id="allTransformFieldset">
    <legend>
      Transform settings
      <button id="resetAllButton" aria-label="Reset">↻</button>
    </legend>
    <section id="fieldsetSection">
      <fieldset class="transformFieldset">
        <legend>
          <label>
            <span>Translation</span>
          </label>
          <button
            id="translateSectionReset"
            class="resetSectionButton"
            aria-label="Reset">
            ↻
          </button>
        </legend>
        <div class="controlsContainer">
          <div>
            <label>
              <span id="translateXLabel">X</span>
              <input
                type="range"
                min="-100"
                max="100"
                value="0"
                data-default="0"
                id="translateXRange"
                aria-labelledby="translateXLabel" />
            </label>
            <output id="translateXOutput" for="translateXRange"></output>
          </div>
          <div>
            <label>
              <span id="translateYLabel">Y</span>
              <input
                type="range"
                min="-100"
                max="100"
                value="0"
                data-default="0"
                id="translateYRange"
                aria-labelledby="translateYLabel" />
            </label>
            <output id="translateYOutput" for="translateYRange"></output>
          </div>
          <div>
            <label>
              <span id="translateZLabel">Z</span>
              <input
                type="range"
                min="-100"
                max="100"
                value="0"
                data-default="0"
                id="translateZRange"
                aria-labelledby="translateZLabel" />
            </label>
            <output id="translateZOutput" for="translateZRange"></output>
          </div>
        </div>
      </fieldset>

      <fieldset class="transformFieldset">
        <legend>
          <label>
            <span>Rotation</span>
          </label>
          <button
            id="rotateSectionReset"
            class="resetSectionButton"
            aria-label="Reset">
            ↻
          </button>
        </legend>
        <div class="controlsContainer">
          <div>
            <label>
              <span id="rotateXLabel">X</span>
              <input
                type="range"
                min="-360"
                max="360"
                value="0"
                data-default="0"
                id="rotateXRange"
                aria-labelledby="rotateXLabel" />
            </label>
            <output id="rotateXOutput" for="rotateXRange"></output>
          </div>
          <div>
            <label>
              <span id="rotateYLabel">Y</span>
              <input
                type="range"
                min="-360"
                max="360"
                value="0"
                data-default="0"
                id="rotateYRange"
                aria-labelledby="rotateYLabel" />
            </label>
            <output id="rotateYOutput" for="rotateYRange"></output>
          </div>
          <div>
            <label>
              <span id="rotateZLabel">Z</span>
              <input
                type="range"
                min="-360"
                max="360"
                value="0"
                data-default="0"
                id="rotateZRange"
                aria-labelledby="rotateZLabel" />
            </label>
            <output id="rotateZOutput" for="rotateZRange"></output>
          </div>
        </div>
      </fieldset>

      <fieldset class="transformFieldset">
        <legend>
          <label>
            <span>Scale</span>
          </label>
          <button
            id="scaleSectionReset"
            class="resetSectionButton"
            aria-label="Reset">
            ↻
          </button>
        </legend>
        <div class="controlsContainer">
          <div>
            <label>
              <span id="scaleXLabel">X</span>
              <input
                type="range"
                min="0.1"
                max="2.5"
                value="1"
                data-default="1"
                step="0.1"
                id="scaleXRange"
                aria-labelledby="scaleXLabel" />
            </label>
            <output id="scaleXOutput" for="scaleXRange"></output>
          </div>
          <div>
            <label id="scaleYLabel">
              <span>Y</span>
              <input
                type="range"
                min="0.1"
                max="2.5"
                value="1"
                data-default="1"
                step="0.1"
                id="scaleYRange"
                aria-labelledby="scaleYLabel" />
            </label>
            <output id="scaleYOutput" for="scaleYRange"></output>
          </div>
          <div>
            <label id="scaleZLabel">
              <span>Z</span>
              <input
                type="range"
                min="0.1"
                max="2.5"
                value="1"
                data-default="1"
                step="0.1"
                id="scaleZRange"
                aria-labelledby="scaleZLabel" />
            </label>
            <output id="scaleZOutput" for="scaleZRange"></output>
          </div>
        </div>
      </fieldset>

      <fieldset class="transformFieldset">
        <legend>
          <label>
            <span>Skew</span>
          </label>
          <button
            id="skewSectionReset"
            class="resetSectionButton"
            aria-label="Reset">
            ↻
          </button>
        </legend>
        <div class="controlsContainer">
          <div>
            <label>
              <span id="skewXLabel">X</span>
              <input
                type="range"
                min="-90"
                max="90"
                value="0"
                data-default="0"
                id="skewXRange"
                aria-labelledby="skewXLabel" />
            </label>
            <output id="skewXOutput" for="skewXRange"></output>
          </div>
          <div>
            <label>
              <span id="skewYLabel">Y</span>
              <input
                type="range"
                min="-90"
                max="90"
                value="0"
                data-default="0"
                id="skewYRange"
                aria-labelledby="skewYLabel" />
            </label>
            <output id="skewYOutput" for="skewYRange"></output>
          </div>
        </div>
      </fieldset>

      <fieldset class="transformFieldset">
        <legend>
          <label>
            <span>Container Perspective</span>
          </label>
          <button
            id="containerPerspectiveSectionReset"
            class="resetSectionButton"
            aria-label="Reset">
            ↻
          </button>
        </legend>
        <div class="controlsContainer">
          <div>
            <label>
              <span id="perspectiveLabel"><code>perspective</code></span>
              <input
                type="range"
                min="75"
                max="500"
                value="200"
                data-default="200"
                id="perspectiveRange"
                aria-labelledby="perspectiveLabel" />
            </label>
            <output id="perspectiveOutput" for="perspectiveRange"></output>
          </div>
          <div>
            <label>
              <span id="perspectiveOriginXLabel"
                ><code>perspective-origin</code> X (%)</span
              >
              <input
                type="range"
                min="0"
                max="100"
                value="50"
                data-default="50"
                id="perspectiveOriginXRange"
                aria-labelledby="perspectiveOriginXLabel" />
            </label>
            <output
              id="perspectiveOriginXOutput"
              for="perspectiveOriginXRange"></output>
          </div>
          <div>
            <label>
              <span><code>perspective-origin</code> Y (%)</span>
              <input
                type="range"
                min="0"
                max="100"
                value="50"
                data-default="50"
                id="perspectiveOriginYRange"
                aria-labelledby="perspectiveOriginYLabel" />
            </label>
            <output
              id="perspectiveOriginYOutput"
              for="perspectiveOriginYRange"></output>
          </div>
        </div>
      </fieldset>

      <fieldset class="transformFieldset">
        <legend>
          <label>
            <span>Other Properties</span>
          </label>
          <button
            id="otherSectionReset"
            class="resetSectionButton"
            aria-label="Reset">
            ↻
          </button>
        </legend>
        <div class="controlsContainer">
          <div>
            <label>
              <span><code>backface-visibility</code></span>
              <input
                type="checkbox"
                checked
                data-default="checked"
                id="backfaceVisibilityCheckbox" />
            </label>
          </div>
        </div>
      </fieldset>
    </section>
  </fieldset>
  <section id="outputSection">
    <div id="outputContainer">
      <div id="cube">
        <div class="face front">1</div>
        <div class="face back">2</div>
        <div class="face right">3</div>
        <div class="face left">4</div>
        <div class="face top">5</div>
        <div class="face bottom">6</div>
      </div>
      <div id="z0"><code>z:0px</code></div>
    </div>
    <div id="perspectiveDot"></div>
  </section>
</article>
```

```css hidden live-sample___transforms
#allTransformFieldset {
  border: none;
  padding: 0;
  margin-bottom: 4px;
  accent-color: blue; /* or any color */
  font-family:
    "Inter", "Segoe UI", "Roboto", "Oxygen", "Ubuntu", "Cantarell", "Fira Sans",
    "Droid Sans", "Helvetica Neue", sans-serif;
}

#allTransformFieldset > legend {
  margin-bottom: 4px;
}

fieldset {
  margin: 0;
}

legend {
  font-weight: bold;
  padding: 0;
}

#fieldsetSection {
  display: flex;
  flex-wrap: wrap;
  align-items: start;
  gap: 8px;
}

#outputSection {
  width: 100%;
  min-height: 400px;
  background: linear-gradient(skyblue, khaki);
  display: flex;
  justify-content: center;
  align-items: center;
  position: relative;
  overflow: clip;
}

#outputContainer {
  position: absolute;
  width: 100%;
  height: 100%;
  perspective: 200px;
  display: flex;
  justify-content: center;
  align-items: center;
  transform-style: preserve-3d;
  pointer-events: none;
}

#z0 {
  width: 50px;
  height: 50px;
  background: linear-gradient(
    to right bottom,
    rgb(223 223 223),
    rgb(190 190 190)
  );
  transform: translateZ(0px);
  position: absolute;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 14px;
  color: black;
  border-radius: 50%;
  outline: 1px solid rgb(0 0 0 / 0.35);
  pointer-events: all;
}

#perspectiveDot {
  width: 4px;
  height: 4px;
  border-radius: 50%;
  background-color: rgb(240 0 0 / 0.5);
  transform: translate3d(-2px, -2px, 0px);
  position: absolute;
}

#cube {
  width: 100px;
  height: 100px;
  transform-style: preserve-3d;
  transition: all 0.075s ease-out;
  position: absolute;
  pointer-events: all;
}

.face {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 100%;
  height: 100%;
  position: absolute;
  backface-visibility: inherit;
  font-size: 60px;
  color: white;
}

.front {
  background: rgb(90 90 90 / 0.7);
  transform: translateZ(50px);
}

.back {
  background: rgb(0 210 0 / 0.7);
  transform: rotateY(180deg) translateZ(50px);
}

.right {
  background: rgb(210 0 0 / 0.7);
  transform: rotateY(90deg) translateZ(50px);
}

.left {
  background: rgb(0 0 210 / 0.7);
  transform: rotateY(-90deg) translateZ(50px);
}

.top {
  background: rgb(210 210 0 / 0.7);
  transform: rotateX(90deg) translateZ(50px);
}

.bottom {
  background: rgb(210 0 210 / 0.7);
  transform: rotateX(-90deg) translateZ(50px);
}

.transformFieldset {
  margin: 0;
}

.controlsContainer {
  display: flex;
  flex-direction: column;
  align-items: start;
  gap: 4px;
}

.controlsContainer {
  width: 100%;
}

.controlsContainer > div {
  display: flex;
  flex-direction: row;
  align-items: center;
  gap: 4px;
}

.controlsContainer > div > label {
  display: flex;
  flex-direction: row;
  align-items: center;
  gap: 4px;
}

button {
  font-size: 18px;
  border-radius: 50%;
  border: #cccccc solid 1px;
  padding: 0;
  width: 26px;
  height: 26px;
  margin-left: 4px;
}

input[type="range"] {
  width: 172px;
}

output {
  width: 3em;
}
```

```js hidden live-sample___transforms
allTransformFieldset
  .querySelectorAll("input[type='range']")
  .forEach((rangeInput) => {
    // Event listeners for when the range inputs change
    rangeInput.addEventListener("input", (el) => {
      updateTransform();
    });

    // Reset the relevant transform setting when the range input is double clicked
    rangeInput.addEventListener("dblclick", (el) => {
      resetInput(el.target);
      updateTransform();
    });
  });

// Event listeners for when checkbox inputs change
allTransformFieldset
  .querySelectorAll("input[type='checkbox']")
  .forEach((checkboxInput) => {
    checkboxInput.addEventListener("input", (el) => {
      updateTransform();
    });
  });

// "Reset All" button event listener
resetAllButton.addEventListener("click", () => {
  allTransformFieldset.querySelectorAll("input").forEach((input) => {
    resetInput(input);
  });
  updateTransform();
});

// Section reset button event listeners
allTransformFieldset
  .querySelectorAll(".resetSectionButton")
  .forEach((resetSectionButton) => {
    resetSectionButton.addEventListener("click", (el) => {
      let allRanges = el.target.parentElement.parentElement.querySelectorAll(
        "input[type='range']",
      );
      allRanges.forEach((range) => {
        resetInput(range);
      });

      let allCheckboxes =
        el.target.parentElement.parentElement.querySelectorAll(
          "input[type='checkbox']",
        );
      allCheckboxes.forEach((check) => {
        resetInput(check);
      });

      updateTransform();
    });
  });

function resetInput(inputEl) {
  if (!inputEl) {
    console.warn(`inputEl \`${inputEl}\` is falsy!`);
    console.trace();
    return;
  }

  const defaultValue = inputEl.getAttribute("data-default");
  if (inputEl.getAttribute("type") === "checkbox") {
    inputEl.checked = defaultValue === "checked";
  } else {
    inputEl.value = defaultValue || "0";
  }
}

function updateOutputs() {
  translateXOutput.value = `${translateXRange.value}px`;
  translateYOutput.value = `${translateYRange.value}px`;
  translateZOutput.value = `${translateZRange.value}px`;

  rotateXOutput.value = `${rotateXRange.value}°`;
  rotateYOutput.value = `${rotateYRange.value}°`;
  rotateZOutput.value = `${rotateZRange.value}°`;

  scaleXOutput.value = `${scaleXRange.value}x`;
  scaleYOutput.value = `${scaleYRange.value}x`;
  scaleZOutput.value = `${scaleZRange.value}x`;

  skewXOutput.value = `${skewXRange.value}°`;
  skewYOutput.value = `${skewYRange.value}°`;

  perspectiveOutput.value = `${perspectiveRange.value}px`;

  perspectiveOriginXOutput.value = `${perspectiveOriginXRange.value}%`;
  perspectiveOriginYOutput.value = `${perspectiveOriginYRange.value}%`;
}

function updateTransform() {
  updateOutputs();

  cube.style.transform = `translate3d(${translateXRange.value}px,
                ${translateYRange.value}px,
                ${translateZRange.value}px)
                rotateX(${rotateXRange.value}deg)
                rotateY(${rotateYRange.value}deg)
                rotateZ(${rotateZRange.value}deg)
                scale3d(${scaleXRange.value},
                ${scaleYRange.value},
                ${scaleZRange.value})
                skewX(${skewXRange.value}deg)
                skewY(${skewYRange.value}deg)`;
  cube.style.backfaceVisibility = `${backfaceVisibilityCheckbox.checked ? "visible" : "hidden"}`;

  outputContainer.style.perspective = `${perspectiveRange.value}px`;
  outputContainer.style.perspectiveOrigin = `${perspectiveOriginXRange.value}% ${perspectiveOriginYRange.value}%`;

  perspectiveDot.style.top = `${perspectiveOriginYRange.value}%`;
  perspectiveDot.style.left = `${perspectiveOriginXRange.value}%`;
}
updateTransform();
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Transforms)

You can also use the `perspective` slider to modify the [perspective](https://developer.mozilla.org/en-US/docs/Web/CSS/perspective) property of the cube's container, which determines the distance between you and the `z=0` plane.

The [perspective-origin](Web-CSS-Reference-Properties-perspective-origin--46f8920b3c.md) sliders determine where you, the viewer, are looking into the 3D space for purposes of determining the view's _vanishing point_. This vanishing point is indicated by a small red dot. You can imagine modifying these sliders as physically moving your head up, down, left, and right to see different parts of the cube without moving the cube itself.

The `backface-visibility` checkbox determines whether the cube's back faces are set to `visible` or `hidden`.

The cube in the above example is comprised of six `<div>` elements, all of which are styled with CSS to create the cube's faces. The cube is not drawn using a 2D or 3D canvas context, so **you can inspect the faces of the cube with your browser's developer tools as you would inspect any other DOM element**. Try using your browser's developer tools element picker to inspect different faces of the cube as you transform its position and rotation.

> [!NOTE]
> The order in which transformations, including 3D rotations, are applied affects the resultant transformation. In the above example, transforms are translated, scaled, rotated, then skewed. The rotations are applied in the order X → Y → Z.

## Reference

### Properties

- [backface-visibility](Web-CSS-Reference-Properties-backface-visibility--682b0d46f7.md)
- [perspective](https://developer.mozilla.org/en-US/docs/Web/CSS/perspective)
- [perspective-origin](Web-CSS-Reference-Properties-perspective-origin--46f8920b3c.md)
- [rotate](https://developer.mozilla.org/en-US/docs/Web/CSS/rotate)
- [scale](https://developer.mozilla.org/en-US/docs/Web/CSS/scale)
- [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md)
- [transform-box](Web-CSS-Reference-Properties-transform-box--46fa0d1cea.md)
- [transform-origin](Web-CSS-Reference-Properties-transform-origin--61efa842a8.md)
- [transform-style](Web-CSS-Reference-Properties-transform-style--5cd95aa351.md)
- [translate](https://developer.mozilla.org/en-US/docs/Web/CSS/translate)

### Functions

- [matrix()](Web-CSS-Reference-Values-transform-function-matrix--409eee6451.md)
- [matrix3d()](Web-CSS-Reference-Values-transform-function-matrix3d--0b1c0f21dc.md)
- [perspective()](Web-CSS-Reference-Values-transform-function-perspective--ade523d515.md)
- [rotate()](Web-CSS-Reference-Values-transform-function-rotate--537bed9523.md)
- [rotate3d()](Web-CSS-Reference-Values-transform-function-rotate3d--3c0ff6a364.md)
- [rotateX()](Web-CSS-Reference-Values-transform-function-rotateX--8374959fdb.md)
- [rotateY()](Web-CSS-Reference-Values-transform-function-rotateY--f1f9195136.md)
- [rotateZ()](Web-CSS-Reference-Values-transform-function-rotateZ--0f49641629.md)
- [scale()](Web-CSS-Reference-Values-transform-function-scale--4bcdc86f93.md)
- [scale3d()](Web-CSS-Reference-Values-transform-function-scale3d--ad74c56687.md)
- [scaleX()](Web-CSS-Reference-Values-transform-function-scaleX--51d609cb50.md)
- [scaleY()](Web-CSS-Reference-Values-transform-function-scaleY--d3f26224da.md)
- [scaleZ()](Web-CSS-Reference-Values-transform-function-scaleZ--42dcf087cc.md)
- [skew()](Web-CSS-Reference-Values-transform-function-skew--e4159a09bc.md)
- [skewX()](Web-CSS-Reference-Values-transform-function-skewX--9fc678f952.md)
- [skewY()](Web-CSS-Reference-Values-transform-function-skewY--a5794f490a.md)
- [translate()](Web-CSS-Reference-Values-transform-function-translate--ba863e3d34.md)
- [translate3d()](Web-CSS-Reference-Values-transform-function-translate3d--2a24876425.md)
- [translateX()](Web-CSS-Reference-Values-transform-function-translateX--f30ac336ad.md)
- [translateY()](Web-CSS-Reference-Values-transform-function-translateY--6f12d0bda1.md)
- [translateZ()](Web-CSS-Reference-Values-transform-function-translateZ--7a334474ec.md)

### Data types

- [&lt;transform-function&gt;](Web-CSS-Reference-Values-transform-function--b633cc70ef.md)

## Guides

- [Using CSS transforms](Web-CSS-Guides-Transforms-Using--ad5981b56f.md)
  - : Step-by-step tutorial about how to transform elements styled with CSS.
- [Coordinate systems](../web-api/Web-API-CSSOM_view_API-Coordinate_systems--2f5008cfdd.md)
  - : Describes the way pixel locations are defined in the CSS object model.
- [Performance fundamentals: Use CSS transforms](../web-performance/Web-Performance-Guides-Fundamentals--948c0b5eff.md)
  - : An overview of web performance fundamentals, including how CSS transforms can improve performance.
- [Matrix math for the web](../web-api/Web-API-WebGL_API-Matrix_math_for_the_web--d2ac1bbd55.md)
  - : Describes how object transformations can be represented by mathematical matrices.

## Related concepts

- CSS Properties:
  - [animation](Web-CSS-Reference-Properties-animation--7e44d06d6b.md)
  - [background-position](Web-CSS-Reference-Properties-background-position--996f99cb33.md)
  - [clip](https://developer.mozilla.org/en-US/docs/Web/CSS/clip)
  - [clip-path](Web-CSS-Reference-Properties-clip-path--9a10446fa0.md)
  - [contain](Web-CSS-Reference-Properties-contain--d523e131ee.md)
  - [content-visibility](Web-CSS-Reference-Properties-content-visibility--14e369d9af.md)
  - [isolation](https://developer.mozilla.org/en-US/docs/Web/CSS/isolation)
  - [mask](Web-CSS-Reference-Properties-mask--77707bece2.md)
  - [mask-border-source](Web-CSS-Reference-Properties-mask-border-source--dc3f36ee21.md)
  - [mask-image](Web-CSS-Reference-Properties-mask-image--54a17646ca.md)
  - [mix-blend-mode](Web-CSS-Reference-Properties-mix-blend-mode--6fb97191ca.md)
  - [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity)
  - [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow)
  - [transition](Web-CSS-Reference-Properties-transition--5d723926a0.md)
  - [visibility](Web-CSS-Reference-Properties-visibility--1a31c14c53.md)
- Data types:
  - [angle](Web-CSS-Reference-Values-angle--351b81e429.md)
  - [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage)
  - [length](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - [number](Web-CSS-Reference-Values-number--b3ba697ee0.md)
  - [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - [position](Web-CSS-Reference-Properties-position--eb23718820.md)
- Glossary terms:
  - [Interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md)
  - [Stacking context](https://developer.mozilla.org/en-US/docs/Glossary/Stacking%20context)
- [SVG](../web-svg/Web-SVG--08f1599d21.md) concepts:
  - [`<animate>`](../web-svg/Web-SVG-Reference-Element-animate--d9c99ed604.md) element
  - [`<animateTransform>`](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/animateTransform) element
  - [`<set>`](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/set) element
  - [`transform`](../web-svg/Web-SVG-Reference-Attribute-transform--b3403bd6de.md) element

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Transforms)

## See also

- [Basic SVG transformations](../web-svg/Web-SVG-Tutorials-SVG_from_scratch-Basic_transformations--3aec3eb089.md) tutorial
- [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) module
- [CSS transitions](Web-CSS-Guides-Transitions--20447be368.md) module
