---
title: 'MDN — Animation: commitStyles() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Animation/commitStyles
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b9ea3ad2ba6d8b03c925a743b5cf79d6c26ed717cbf4f4d337b022db80db2ae4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 813
---

# MDN — Animation: commitStyles() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Animation](Web-API-Animation--17408d4e35.md) · [KeyframeEffect: KeyframeEffect() constructor](Web-API-KeyframeEffect-KeyframeEffect--74fff209cd.md) · [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md) · [Using the Web Animations API](Web-API-Web_Animations_API-Using_the_Web_Animations_API--4500059bad.md) · [Introduction to the CSS cascade](../web-css/Web-CSS-Guides-Cascade-Introduction--7e4399a250.md) · [CSS property value processing](../web-css/Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Animation/commitStyles) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/animation/commitstyles/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/animation/commitstyles/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Animation.commitStyles`

## Reference text

The `commitStyles()` method of the [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)'s [Animation](Web-API-Animation--17408d4e35.md) interface writes the [computed values](../web-css/Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) of the animation's current styles into its target element's [`style`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/style) attribute.

It is primarily used to write the styles for the final state of an animation into the target element, so that the styling persists after the animation ends.

## Syntax

```js-nolint
commitStyles()
```

### Parameters

None.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Description

The `commitStyles()` method is primarily used to write the [computed values](../web-css/Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) for the final state of an animation into the target element's [`style`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/style) attribute, so that the styling persists after the animation ends.
This can be done when the animation has finished (that is, the [Animation](Web-API-Animation--17408d4e35.md) object's [finished](https://developer.mozilla.org/en-US/docs/Web/API/Animation/finished) property has resolved).

### `commitStyles()` alongside fill mode

On older browsers, you must specify the [`fill` mode](Web-API-KeyframeEffect-KeyframeEffect--74fff209cd.md) in order to be able to commit the styles to the element _after_ the animation has finished.

The code below shows how you can animate an element named `animatedElement`, setting [`fill: "forwards"`](Web-API-KeyframeEffect-KeyframeEffect--74fff209cd.md) to persist the animation styles after it finishes.
Once the animation is finished we commit the styles to the element with `commitStyles()`.

```js
// Start the animation
const animation = animatedElement.animate(
  { transform: "translate(100px)" },
  { duration: 500, fill: "forwards" },
);

// Wait for the animation to finish
await animation.finished;
// Commit animation state to he animatedElement style attribute
animation.commitStyles();
// Cancel the animation
animation.cancel();
```

As `fill` persists the animation indefinitely, once we've committed the styles, we cancel the animation.

Note that the same effect could be achieved with `fill` alone, but [using indefinitely filling animations is discouraged](https://drafts.csswg.org/web-animations-1/#fill-behavior).
Animations [take precedence over all static styles](../web-css/Web-CSS-Guides-Cascade-Introduction--7e4399a250.md), so an indefinite filling animation can prevent the target element from ever being styled normally.

> [!NOTE]
> You might also avoid having to explicitly save the final state by setting them as the element initial styles and animating to the final styles.

### `commitStyles()` without setting fill mode

In newer browsers you do not need to set the [`fill` mode](Web-API-KeyframeEffect-KeyframeEffect--74fff209cd.md) (see the [browser compatibility table](#browser_compatibility) for specific versions).

> [!NOTE]
> There is no way to feature check for this new behavior.
> For now most code should continue to set `fill` as shown in the previous section.

The code below shows how you can animate an element named `animatedElement`, wait on the animation to complete using the [finished](https://developer.mozilla.org/en-US/docs/Web/API/Animation/finished) property, and then commit the styles to the element with `commitStyles()`.
Because we're not setting `fill` we don't have to cancel the animation afterwards.

```js
// Start the animation
const animation = animatedElement.animate(
  { transform: "translate(100px)" },
  { duration: 500 },
);

// Wait for the animation to finish
await animation.finished;

// Commit animation state to the animatedElement style attribute
animation.commitStyles();
```

`commitStyles()` works even if the animation has been [automatically removed](Web-API-Web_Animations_API-Using_the_Web_Animations_API--4500059bad.md).
After the element's styles have been committed they can be modified and replaced as normal.

## Examples

### Animation with and without using fill

This example demonstrates how you can use `commitStyles()` to save the computed styles at the end of the animation, both with and without using `fill`.
It also provides an example of what happens if neither `commitStyles()` nor `fill` are used, for comparison.

The example first displays two buttons labeled "commitStyles() only" and "commitStyles() with fill".
Both buttons animate when you click them, and both buttons call `commitStyles()` to persist the final state of the animation.
The difference is that "commitStyles() only" does not specify `fill: "forwards"` to persist the animation's final state.
On browsers that don't match the current specification the final state may not be captured.

The code then displays a button "No commitStyles() or fill" that can be used for comparison, and a "Reset" button.

#### HTML

```html
<button class="commit-styles">commitStyles() only</button>
<button class="commit-with-fill">commitStyles() with fill</button>
<button class="no-commit-or-fill">No commitStyles() or fill</button>
```

```html hidden
<button id="reset" type="button">Reset</button>
```

```css hidden
button {
  margin: 0.5rem;
  display: block;
}
```

```js hidden
const reload = document.querySelector("#reset");

reload.addEventListener("click", () => {
  window.location.reload(true);
});
```

#### JavaScript

This code defines a click handler for the "commitStyles() only" button.
This animates the button to move right or left when it is clicked.
Note that `commitStyles()` is called immediately after the animation is finished.

```js
let offset1 = 0;

const commitStyles = document.querySelector(".commit-styles");

commitStyles.addEventListener("click", async (event) => {
  // Start the animation
  offset1 = 100 - offset1;
  const animation = commitStyles.animate(
    { transform: `translate(${offset1}px)` },
    { duration: 500 },
  );

  // Wait for the animation to finish
  await animation.finished;
  // Commit animation state to style attribute
  animation.commitStyles();
});
```

This code defines a click handler for the "commitStyles() with fill" button.
This also animates the button to move right or left when it is clicked.
As it defines a `fill` it needs to cancel the animation afterwards.

Note that `commitStyles()` is called immediately after the animation is finished.

```js
const commitStylesWithFill = document.querySelector(".commit-with-fill");
let offset2 = 0;

commitStylesWithFill.addEventListener("click", async (event) => {
  // Start the animation
  offset2 = 100 - offset2;
  const animation = commitStylesWithFill.animate(
    { transform: `translate(${offset2}px)` },
    { duration: 500, fill: "forwards" },
  );

  // Wait for the animation to finish
  await animation.finished;
  // Commit animation state to style attribute
  animation.commitStyles();
  // Cancel the animation
  animation.cancel();
});
```

This code defines a click handler for the "No commitStyles() or fill" button.
This also animates the button to move right or left when it is clicked.
It doesn't define a fill and we don't cancel the animation.

```js
const noCommitStylesOrFill = document.querySelector(".no-commit-or-fill");
let offset3 = 0;

noCommitStylesOrFill.addEventListener("click", async (event) => {
  // Start the animation
  offset3 = 100 - offset3;
  const animation = noCommitStylesOrFill.animate(
    { transform: `translate(${offset3}px)` },
    { duration: 500 },
  );
});
```

#### Result

Click the buttons to animate them.
Note that the first button will "jump" at the end of the animation if the current browser still requires `fill` for styles to be committed after the end of the animation.
The "No commitStyles() or fill" button always jumps at the end, because the final state is not saved.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Animation/commitStyles)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Animation/commitStyles)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Animation/commitStyles)

## See also

- [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)
- [Animation](Web-API-Animation--17408d4e35.md) for other methods and properties you can use to control web page animation.
