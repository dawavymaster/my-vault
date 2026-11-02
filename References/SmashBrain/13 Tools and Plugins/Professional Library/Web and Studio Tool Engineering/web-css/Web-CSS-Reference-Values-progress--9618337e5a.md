---
title: MDN — `progress()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/progress
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c872c6e04fa82cfb3be9946cf166ff9be75c783ff2311edbddc50cc9cc97c833
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1765
---

# MDN — `progress()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: getBoundingClientRect() method](../web-api/Web-API-Element-getBoundingClientRect--9a9c63429b.md) · [Window: resize event](../web-api/Web-API-Window-resize_event--6c708211e3.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using feature queries](Web-CSS-Guides-Conditional_rules-Using_feature_queries--71600474ed.md) · [Using container size and style queries](Web-CSS-Guides-Containment-Container_size_and_style_queries--6c0ebf8f25.md) · [CSS flexible box layout](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/progress) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/progress/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/progress/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.progress`

## Reference text

The **`progress()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) returns a [number](Web-CSS-Reference-Values-number--b3ba697ee0.md) value representing the position of one value (the progress value) relative to two other values (the progress start and end values).

## Syntax

```css-nolint
/* With fixed progress value */
progress(300, 0, 1000)
progress(50px, 0px, 100px)
progress(50%, 30%, 80%)

/* Unclamped return value */
progress(no-clamp 300, 0, 100)
progress(no-clamp 50px, 0px, 100px)

/* With custom property */
progress(var(--container-width), 320, 1200)

/* Inside math function */
calc((progress(var(--container-width), 20%, 80%) / 2) + 0.5)

/* Inside non-math function */
rgb(
  calc(255 * progress(var(--container-width), 320px, 1200px))
  calc(255 * progress(var(--container-width), 320px, 1200px)) 255 / 0.5
);

/* Math function inside progress() */
progress(calc(20 + 30), 0, 100)
```

### Parameters

The `progress()` function takes an optional keyword followed by three comma-separated [&lt;calc-sum&gt;](Web-CSS-Reference-Values-calc-sum--25902bb9a4.md) expressions as parameters:

```plain
progress(no-clamp? <calc-sum>, <calc-sum>, <calc-sum>)
```

These are:

- `no-clamp` *[optional]*
  - : A keyword that stops the return value from being clamped to the range `0` to `1`. It is written before the progress value, and is not followed by a comma. See [Clamping the return value](#clamping_the_return_value).
- Progress
  - : The value to calculate the position of relative to the other two values.
- Progress start
  - : The lower progress bound.
- Progress end
  - : The upper progress bound.

### Return value

A [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) representing the position of the progress value relative to the other two values. This is calculated as follows:

```plain
(progress - progress start) / (progress end - progress start)
```

If the progress value is in between the progress start and progress end values, the return value will be between `0` and `1`, representing a percentage.

If the `no-clamp` keyword is included, then the return value can be any number. Otherwise, the return value is clamped to the range `0` to `1`.

## Description

The CSS `progress()` function provides a way to calculate a progress ratio, which is useful for creating use cases such as progress bar animations, or boxes that fade in as they become wider to reveal their contents.

The simplest possible use might look like this:

```css
opacity: progress(5, 0, 10);
```

In this case, the computed value of [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity) would be `0.5`, as 5 is mid-way between `0` and `10`.

### Clamping the return value

By default, the return value is clamped to the range `0` to `1`, so a progress value outside the progress start and end bounds returns the nearest bound:

```css
/* Computes to 1, not 1.5 */
scale: progress(15, 0, 10);

/* Computes to 0, not -0.5 */
scale: progress(-5, 0, 10);
```

Including the `no-clamp` keyword before the progress value removes this restriction, so the function extrapolates beyond the bounds instead of stopping at them:

```css
/* Computes to 1.5 */
scale: progress(no-clamp 15, 0, 10);

/* Computes to -0.5 */
scale: progress(no-clamp -5, 0, 10);
```

Note that `no-clamp` is a keyword rather than a separate parameter, so it is not followed by a comma.

### Permitted unit types

The parameters of a `progress()` function can be mathematical expressions or simple values. The values (or expression results) can be any [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md), [&lt;dimension&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/dimension), or [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) value. They can have different units, but they must all be of the same type, or else the function is invalid.

The example we saw previously is valid — all of its parameters are unitless `<number>` values:

```css example-good
progress(5, 0, 10)
```

The next example is also valid — all of its parameters have [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) units. Behind the scenes, the computed values are used for the calculation. Provided the [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) is `16px` at the point of calculation, `3em` will resolve to `48px`, which is `48%` of the way between `0px` and `100px`, so the return value will be `0.48`.

```css example-good
progress(3em, 0px, 100px)
```

The final couple of examples in this section is not valid, however. The types do not match, so the resulting calculations do not make sense.

```css example-bad
progress(3s, 0px, 100px)
progress(3em, 0, 100)
```

### Creating unitless values

The `progress()` function outputs unitless values, therefore it can be used for the purpose of removing units from values in the same manner as the [`tan(atan2())` hack](https://dev.to/janeori/css-type-casting-to-numeric-tanatan2-scalars-582j). Note however that, due to the updates in behavior around [CSS typed arithmetic](Web-CSS-Guides-Values_and_units-Using_typed_arithmetic--d9d414adf6.md), this can also be achieved via simple division.

### Combining `progress()` with other functions and custom properties

Because `progress()` only ever returns a unitless value, it is common to combine it with another math function such as [calc()](Web-CSS-Reference-Values-calc--245cca13e0.md) to output the value and units you want. You can also use [CSS custom properties](Web-CSS-Reference-Properties--bc5a3da729.md) inside `progress()` functions — this makes sense, as you'll often want to set the same values in multiple places, and/or base them on custom properties set via JavaScript.

The following example calculates what percentage the viewport width is between a minimum width of `320px` and a maximum width of `1200px`. The `calc()` function is used to multiply the `progress()` return value by `600px` to convert it into a pixel value that will half of the viewport width's progress value between `320px` and `1200px`.

```css
width: calc(progress(100vw, 320px, 1200px) * 600px);
```

For example, if the viewport width is `700px`, the progress value will be calculated as `((700 - 320) / (1200 - 320))` = `0.431818`. The width will then be calculated as `0.431818 * 600px`, which equals `259.1px`.

The next example is an update of the previous one, in which we've used custom properties for the progress, progress start, and progress end values.

```css
width: calc(
  progress(
      var(--container-width),
      var(--custom-min-width),
      var(--custom-max-width)
    ) *
    var(--custom-max-width)
);
```

It is possible to use `progress()` functions to calculate individual values inside other functions and component values inside shorthand property values, provided your functions return valid types for those values.

This can result in some complex expressions. For example, here we are calculating the first two channels of an [`rgb()`](Web-CSS-Reference-Values-color_value-rgb--decfe8417b.md) color proportionate to the same width proportion as before:

```css
background-color: rgb(
  calc(
      255 *
        progress(
          var(--container-width),
          var(--custom-min-width),
          var(--custom-max-width)
        )
    )
    calc(
      255 *
        progress(
          var(--container-width),
          var(--custom-min-width),
          var(--custom-max-width)
        )
    )
    255 / 0.5
);
```

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/progress)

## Examples

### Basic `progress()` usage

In this example, we'll show basic usage of the `progress()` function to set a progress bar `width` as a percentage equal to the progress ratio of its parent's `width` between its `min-width` and `max-width`.

#### HTML

Our HTML features a [section](../web-html/Web-HTML-Reference-Elements-section--172d75b2e5.md) element representing our content, and a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element representing the width progress bar.

```html live-sample___basic
<section>
  <div class="progress"></div>
</section>
```

#### CSS

In our CSS, we first set some custom properties on our `<section>` element to represent its `min-width`, `max-width`, and `width`. We then set those properties to the appropriate custom property values, then give our `<section>` a solid [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) so it is visible.

```css hidden live-sample___basic
html {
  height: 100%;
  font-family: sans-serif;
}

body,
section {
  height: inherit;
}
```

```css live-sample___basic
section {
  --custom-min-width: 300px;
  --custom-max-width: 700px;
  --custom-width: 600px;

  min-width: var(--custom-min-width);
  max-width: var(--custom-max-width);
  width: var(--custom-width);

  background-color: cyan;
}
```

Now onto our `<div>` — we first give it a `height` and a dark `background-color` so it stands out against our `<section>` element. We then calculate its `width` by using a `progress()` function to calculate the progress ratio of the width between the minimum and maximum width, then using a `calc()` function to multiply the `progress()` return value by `100%` to return a percentage.

```css live-sample___basic
.progress {
  height: 4px;
  background-color: red;

  width: calc(
    progress(
        var(--custom-width),
        var(--custom-min-width),
        var(--custom-max-width)
      ) *
      100%
  );
}
```

#### Result

This demo will render as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/progress)

The width of the `<div>` is `75%` of the `<section>` width, as the `min-width` is `400px`, the `max-width` is `700px`, and the `width` is `600px`, which is `75%` of the distance between the previous two values.

### Resize effects on a container

This example shows off some more involved uses of the `progress()` function, resulting in some fun effects as the browser window is resized.

This example works much better when rendered full-size in a desktop browser tab. Therefore, we have not rendered it in an embedded live sample in this page. Instead, you can find it running live at [CSS `progress()` function demo](https://mdn.github.io/dom-examples/css-progress/) (also see the [source code](https://github.com/mdn/dom-examples/tree/main/css-progress)).

Open the live example in a separate tab, and try increasing and decreasing the browser window width to see the effect. Keep this open so you can refer back to it as you read the explanation below.

#### HTML

Our HTML features an [article](../web-html/Web-HTML-Reference-Elements-article--4ec738c942.md) element that contains the rest of our content, and two [section](../web-html/Web-HTML-Reference-Elements-section--172d75b2e5.md) elements — one to hang a background image off, and the other one to contain our content. The `<section class="content">` also contains a `<div class="progress">` representing a width progress bar, the same as the one in our previous demo. We have omitted the rest of the content for brevity.

```html
<article>
  <section class="background"></section>
  <section class="content">
    <div class="progress"></div>
    <!-- Content here -->
  </section>
</article>
```

#### JavaScript

In our script, we first grab a reference to our `<article>` element. We then define a function called `setContainerWidth()`, which grabs the `<article>`'s client width via [Element.getBoundingClientRect()](../web-api/Web-API-Element-getBoundingClientRect--9a9c63429b.md), and sets a custom property on it called `--container-width`, which is equal to the client width rounded down, with `px` appended to it.

We then set a [resize](../web-api/Web-API-Window-resize_event--6c708211e3.md) event listener on the `Window` object, which runs `setContainerWidth()` when the browser window is resized. We also run it once to set the `--container-width` custom property on the `<article>` element once the page loads.

```js
const articleElem = document.querySelector("article");

function setContainerWidth() {
  const clientWidth = articleElem.getBoundingClientRect().width;
  articleElem.style.setProperty(
    "--container-width",
    `${Math.floor(clientWidth)}px`,
  );
}

window.addEventListener("resize", setContainerWidth);

setContainerWidth();
```

With this set up, we can now set some property values based on the `--container-width`, so that parts of our design will dynamically change as the window resizes.

#### CSS

The following section explains just the CSS relevant to how we've used the `progress()` function in the demo. For the full CSS, see the [CSS source](https://github.com/mdn/dom-examples/blob/main/css-progress/index.css).

We first center the `<article>` inside the `<body>` using [flexbox](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md), then set some custom properties on it to represent the `min-width` and `max-width` values we will use elsewhere. We then target the `<article>` element, giving it [min-width](Web-CSS-Reference-Properties-min-width--d983542a20.md) and [max-width](Web-CSS-Reference-Properties-max-width--b49537626f.md) values equal to the custom properties we set earlier. We set its [position](Web-CSS-Reference-Properties-position--eb23718820.md) to `relative` so we can position its content relative to it, then give it a percentage [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md), fixed [height](Web-CSS-Reference-Properties-height--40f535d07f.md), and [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md).

```css
body {
  height: inherit;
  display: flex;
  justify-content: center;
  align-items: center;
  --custom-min-width: 320px;
  --custom-max-width: 1200px;
}

article {
  min-width: var(--custom-min-width);
  max-width: var(--custom-max-width);
  position: relative;
  width: 70%;
  height: 600px;
  border: 3px solid black;
}
```

Now on to our `progress` `<div>`. We set its `width` equal to a percentage based on the progress ratio of the `--container-width` custom property set on the `<article>` element via JavaScript between its `min-width` and `max-width` (we use the same custom properties here for the second and third `progress()` parameters as we did for the `<article>` `min-width` and `max-width`).

We also give it a `height` and [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md), then absolutely position it at the top and left corner of the `<article>`.

```css
.progress {
  width: calc(
    progress(
        var(--container-width),
        var(--custom-min-width),
        var(--custom-max-width)
      ) *
      100%
  );
  height: 4px;
  background-color: red;
  position: absolute;
  top: 0;
  left: 0;
}
```

Next, we'll look at our `background` `<section>`. We absolutely position it relative to our `<article>`, setting [inset: 0](Web-CSS-Reference-Values-basic-shape-inset--9318927819.md) on it so that it adopts the same size and sits over the top of it. We then set a rather wide [background-image](Web-CSS-Reference-Properties-background-image--c0ca0e4545.md) on it, and position the background image by giving the [background-position-x](Web-CSS-Reference-Properties-background-position-x--ecde65847d.md) property the same value as we gave the progress bar's `width` property. This has the effect that, when you increase the browser window width, the background image is moved over to the left, creating a nice image scrolling effect.

```css
.background {
  position: absolute;
  inset: 0;
  background-image: url("https://mdn.github.io/shared-assets/images/examples/wide-background.jpg");
  background-position-x: calc(
    progress(
        var(--container-width),
        var(--custom-min-width),
        var(--custom-max-width)
      ) *
      100%
  );
}
```

We position the `content` `<section>` absolutely so it sits over the top of the `background` `<section>`, then give it some [padding](Web-CSS-Reference-Properties-padding--304cfc6ba6.md). We then vary two property values as the browser window is resized, using the same progress ratio as before:

- We vary the R and G components of the `background-color`, multiplying the progress ratio by 255 in each case to get a proportionate channel value. As the window gets wider, the background color gets less blue and more white, making the scene look as it is going from night to day (the color value has an opacity of `0.5`, so it acts like a tint for the underlying image).
- We vary the [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity) so that the content fades in a bit when the window gets wider.

```css
.content {
  position: absolute;
  inset: 0;
  padding: 20px;
  background-color: rgb(
    calc(
        255 *
          progress(
            var(--container-width),
            var(--custom-min-width),
            var(--custom-max-width)
          )
      )
      calc(
        255 *
          progress(
            var(--container-width),
            var(--custom-min-width),
            var(--custom-max-width)
          )
      )
      255 / 0.5
  );
  opacity: calc(
    (
        progress(
            var(--container-width),
            var(--custom-min-width),
            var(--custom-max-width)
          ) /
          2
      ) +
      0.5
  );
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/progress)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/progress)

## See also

- [CSS values and units module](Web-CSS-Guides-Values_and_units--907911575e.md)
- [Container style queries](Web-CSS-Guides-Containment-Container_size_and_style_queries--6c0ebf8f25.md)
- [Media queries](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md)
- [Feature queries](Web-CSS-Guides-Conditional_rules-Using_feature_queries--71600474ed.md)
