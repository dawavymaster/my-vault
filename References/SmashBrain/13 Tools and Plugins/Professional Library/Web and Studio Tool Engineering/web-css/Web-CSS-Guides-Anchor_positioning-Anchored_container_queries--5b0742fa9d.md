---
title: MDN — Using anchored container queries
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Anchor_positioning/Anchored_container_queries
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0f06780ffddb0a637a7b281209d6fdde943ca19e1c6f60af7a19ca43ee33e43f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1928
---

# MDN — Using anchored container queries

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Positioning](../learn_web_development/Learn_web_development-Core-CSS_layout-Positioning--51167f76bb.md) · [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) · [Fallback options and conditional hiding for overflow](Web-CSS-Guides-Anchor_positioning-Try_options_hiding--b1c1b27caa.md) · [Using CSS anchor positioning](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) · [Using container scroll-state queries](Web-CSS-Guides-Conditional_rules-Container_scroll-state_queries--e7e62f5d54.md) · [CSS container queries](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Anchor_positioning/Anchored_container_queries) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/anchor_positioning/anchored_container_queries/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/anchor_positioning/anchored_container_queries/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) includes mechanisms for providing [fallback options](Web-CSS-Guides-Anchor_positioning-Try_options_hiding--b1c1b27caa.md). These are alternative positions that the browser can try placing an anchor-positioned element in, relative to its anchor, to put it back on-screen if the positioned element starts to overflow the viewport.

**Anchored container queries** further increase the usefulness of anchor positioning fallback options by enabling different styling of the anchor-positioned element depending on which fallback position it is placed in. This guide shows how to use anchored container queries and provides a couple of examples.

> [!NOTE]
> For information on the basic fundamentals of CSS anchor positioning, see [Using CSS anchor positioning](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md).

## Feature summary

When positioning a tooltip relative to a UI element using anchor positioning, it is useful to provide `position-try` fallback options, via the [position-try-fallbacks](Web-CSS-Reference-Properties-position-try-fallbacks--82a7eb6445.md) property. These can be used to ensure that the tooltip is displayed on-screen for as long as possible.

For example, if the tooltip is placed above the UI element it is anchored to by default, if the user scrolls upward you can use fallbacks to move the tooltip below the element just before the tooltip goes off-screen.

One problem this doesn't solve on its own is updating the styling of the anchor-positioned element to suit the different fallback options. For example, it is common to include a small arrow on the tooltip that points to the anchor element it is associated with, improving UX by making the visual association clearer. When the tooltip moves to a different position, the position and orientation of the arrow must also change, otherwise it will look wrong.

To solve this problem, you can use anchored container queries. These extend the functionality of [CSS container queries](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md) to enable you to detect when a specific fallback option is applied to an anchor-positioned element, and apply CSS to its descendants as a result. Specifically, anchored container queries rely on two features:

- The [container-type](Web-CSS-Reference-Properties-container-type--5900aa71a5.md) property `anchored` value: Apply this to the anchor-positioned element to start detecting when different fallback options are applied to it.
- The [@container](Web-CSS-Reference-At-rules--container--a7e66e5148.md) at-rule `anchored()` function: This is given a [`fallback` descriptor](Web-CSS-Reference-At-rules--container--a7e66e5148.md) as an argument. The descriptor's value is a `position-try-fallbacks` value.

For example, let's say we have a tooltip element that is positioned above its anchor by default via a [position-area](Web-CSS-Reference-Properties-position-area--7fb5a4269b.md) value of `top`, but has a [position-try-fallbacks](Web-CSS-Reference-Properties-position-try-fallbacks--82a7eb6445.md) value of `flip-block` specified. This will cause the tooltip to flip in the block direction to the bottom of its anchor when it starts to overflow the top of the viewport. If we want to detect when the fallback is applied to the tooltip, we first need to set `container-type: anchored` on it to turn it into an anchored query container.

```css
.tooltip {
  position: absolute;
  position-anchor: --my-anchor;
  position-area: top;
  position-try-fallbacks: flip-block;
  container-type: anchored;
}
```

With this in place, we can now write a container query like so:

```css
@container anchored(fallback: flip-block) {
  /* Descendant styles here */
}
```

The query test — `anchored(fallback: flip-block)` — will return true when the `flip-block` fallback option is applied to the tooltip, in which case the styles specified within the `@container` block will be applied. You might for example want to change the position and orientation of an arrow so that it points upwards rather than downwards, or change the direction of a gradient.

> [!NOTE]
> Bear in mind that, as with all container queries, the applied styles can only affect descendants of the container, not the container itself. This might require you to apply some of your positioned element styles to a wrapper element inside it, rather than to the element itself, as demonstrated in [Multiple fallbacks example](#multiple_fallbacks_example).

## Basic usage example

This example includes an anchor element that has an infobox positioned relative to it.
Initially, the infobox is positioned above the anchor and includes an arrow pointing down towards the anchor. We include a position try fallback so that the infobox moves below the anchor when the content scrolls up enough that the infobox starts to scroll off the top of the viewport. In addition, we use an anchored container query to change styles once the fallback kicks in, moving the arrow and pointing it upwards instead.

The anchor and infobox are represented by two [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements, as shown below. They are surrounded by text content in the final rendering to cause the page to scroll, but we've hidden it for brevity:

```html
<div class="anchor">⚓︎</div>

<div class="infobox">Infobox</div>
```

```html hidden live-sample___basic-example
<p>Lorem ipsum dolor sit amet, consectetur adipiscing elit.</p>

<p>
  Malesuada nunc vel risus commodo viverra maecenas accumsan lacus. Vel elit
  scelerisque mauris pellentesque pulvinar pellentesque habitant morbi
  tristique. Porta lorem mollis aliquam ut porttitor. Turpis cursus in hac
  habitasse platea dictumst quisque. Dolor sit amet consectetur adipiscing elit.
  Ornare lectus sit amet est placerat. Nulla aliquet porttitor lacus luctus
  accumsan.
</p>

<p>
  Nisi quis eleifend quam adipiscing vitae proin sagittis nisl rhoncus. In arcu
  cursus euismod quis viverra nibh cras pulvinar. Vulputate ut pharetra sit amet
  aliquam.
</p>

<div class="anchor">⚓︎</div>

<div class="infobox">Infobox</div>

<p>
  Malesuada nunc vel risus commodo viverra maecenas accumsan lacus. Vel elit
  scelerisque mauris pellentesque pulvinar pellentesque habitant morbi
  tristique. Porta lorem mollis aliquam ut porttitor. Turpis cursus in hac
  habitasse platea dictumst quisque. Dolor sit amet consectetur adipiscing elit.
  Ornare lectus sit amet est placerat. Nulla aliquet porttitor lacus luctus
  accumsan.
</p>

<p>
  Malesuada nunc vel risus commodo viverra maecenas accumsan lacus. Vel elit
  scelerisque mauris pellentesque pulvinar pellentesque habitant morbi
  tristique. Porta lorem mollis aliquam ut porttitor. Turpis cursus in hac
  habitasse platea dictumst quisque. Dolor sit amet consectetur adipiscing elit.
  Ornare lectus sit amet est placerat. Nulla aliquet porttitor lacus luctus
  accumsan.
</p>

<p>
  Malesuada nunc vel risus commodo viverra maecenas accumsan lacus. Vel elit
  scelerisque mauris pellentesque pulvinar pellentesque habitant morbi
  tristique. Porta lorem mollis aliquam ut porttitor. Turpis cursus in hac
  habitasse platea dictumst quisque. Dolor sit amet consectetur adipiscing elit.
  Ornare lectus sit amet est placerat. Nulla aliquet porttitor lacus luctus
  accumsan.
</p>
```

In our CSS, we start by specifying the `anchor` `<div>` as an anchor element by giving it an [anchor-name](Web-CSS-Reference-Properties-anchor-name--195dfaa3b3.md) of `--my-anchor`.

```css hidden live-sample___basic-example
* {
  box-sizing: border-box;
}

html {
  font-family: sans-serif;
}

body {
  width: 80%;
  max-width: 600px;
  margin: 0 auto;
}

p {
  font-size: 1.4em;
  line-height: 1.5;
}

.anchor {
  font-size: 2em;
  color: white;
  text-shadow: 1px 1px 1px black;
  background-color: blue;
  width: fit-content;
  padding: 5px 10px;
}

.infobox {
  color: white;
  background-color: black;
  font-size: 1.4em;
  padding: 10px;
  margin: 1rem;
  border-radius: 10px;
}

.infobox::before {
  color: black;
  font-size: 1rem;
  margin: 0;
  line-height: 0.5;
  left: 0;
  width: 100%;
  text-align: center;
}

@supports not (container-type: anchored) {
  body::before {
    content: "Your browser does not support anchored container queries.";
    background-color: wheat;
    display: block;
    text-align: center;
    padding: 1rem 0;
  }
}
```

```css live-sample___basic-example
.anchor {
  anchor-name: --my-anchor;
}
```

Next, we give the `infobox` `<div>` a [position](Web-CSS-Reference-Properties-position--eb23718820.md) value of `fixed` and a [position-anchor](Web-CSS-Reference-Properties-position-anchor--89b7aaeb70.md) value of `--my-anchor` to associate it with the anchor element. We then give the infobox a [position-area](Web-CSS-Reference-Properties-position-area--7fb5a4269b.md) value of `top` to position it above the anchor element and a [position-try-fallbacks](Web-CSS-Reference-Properties-position-try-fallbacks--82a7eb6445.md) value of `bottom` so that the infobox will be moved below the anchor when it starts to overflow the top of the viewport as the content is scrolled upwards.

Finally, we set a [container-type](Web-CSS-Reference-Properties-container-type--5900aa71a5.md) value of `anchored` on the infobox to designate it as an anchored query container, meaning that we can now detect when different `position-try-fallbacks` are active on the infobox via [@container](Web-CSS-Reference-At-rules--container--a7e66e5148.md) at-rules, and update styles on its descendants as a result.

```css live-sample___basic-example
.infobox {
  position: fixed;
  position-anchor: --my-anchor;
  position-area: top;
  position-try-fallbacks: bottom;
  container-type: anchored;
}
```

Now we'll add the arrow to the infobox using generated content on its [::before](Web-CSS-Reference-Selectors--before--6ca277e890.md) pseudo-element. We set the pseudo-element's [content](Web-CSS-Reference-Properties-content--d4510d39ad.md) property to a suitable down arrow icon, position it absolutely, and set its [top](Web-CSS-Reference-Properties-top--7c0d87a01f.md) property to `105%` to position it at the bottom of the infobox (we set it to more than `100%` so that it visually matches up with the position of the corresponding up arrow).

```css live-sample___basic-example
.infobox::before {
  content: "▼";
  position: absolute;
  top: 105%;
}
```

Next we add the anchored container query. We include a `@container` at-rule with its test defined as `anchored(fallback: bottom)`. This means that when the `bottom` position-try fallback is applied to the infobox, the CSS inside the at-rule is applied to the document. Inside, we define alternative styling for the infobox `::before` pseudo-element that swaps out the down arrow icon for an up arrow and positions it at the top of the infobox.

```css live-sample___basic-example
@container anchored(fallback: bottom) {
  .infobox::before {
    content: "▲";
    bottom: 100%;
    top: auto;
  }
}
```

> [!NOTE]
> There is more CSS included in this example to handle the basic styling of all the elements, but we've only shown you the parts relevant to anchored container queries. To see the full code, open the example in the MDN Playground by pressing the "Play" button on one of the code blocks or the live rendering.

This example renders like so:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Anchor_positioning/Anchored_container_queries)

Try scrolling the demo so that the anchor moves near to the top of the viewport and note how, not only does the infobox move below the anchor to remain on the screen, but the styling also updates so that the arrow icon still works for the new infobox position.

If you scroll the anchor back down towards the bottom of the viewport, the infobox will move back up above it again. We don't need to specify an additional `position-try-fallbacks` value of `top` to achieve this because `position-area: top` is the infobox's default provided position. If the provided fallbacks don't stop the anchor-positioned element from overflowing, the browser will revert to its default position.

## Multiple fallbacks example

This example shows multiple position-try fallbacks and anchored container queries in action, and also addresses the problem of what to do if you want to use anchored container queries to set styles on the anchor-positioned element itself, rather than its descendants, using an extra wrapper element. The example also includes some JavaScript that allows you to move the anchor element around the screen using the mouse or the keyboard to check out the different fallbacks.

The HTML for this example includes two [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements to represent the anchor and infobox. The `anchor` `<div>` includes a [`tabindex`](../web-html/Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md) attribute to make it keyboard-focusable, while the `infobox` `<div>` includes an extra wrapper `<div>` to apply the infobox styles to, so we can style it via `@container` at-rules.

```html live-sample___multiple-fallbacks
<div class="anchor" tabindex="0">⚓︎</div>

<div class="infobox">
  <div>Infobox</div>
</div>
```

We start off our styles by specifying the `anchor` `<div>` as an anchor element, again by giving it an `anchor-name` of `--my-anchor`. We also absolutely position it so that we can move it around by setting different [inset property](https://developer.mozilla.org/en-US/docs/Glossary/inset%20properties) values on it via JavaScript.

```css hidden live-sample___multiple-fallbacks
* {
  box-sizing: border-box;
}

html {
  font-family: sans-serif;
  height: 100%;
}

body {
  height: inherit;
}

p {
  font-size: 1.4em;
  line-height: 1.5;
}

.anchor {
  font-size: 2em;
  color: white;
  text-shadow: 1px 1px 1px black;
  background-color: blue;
  width: fit-content;
  padding: 5px 10px;
}

@supports not (container-type: anchored) {
  body::before {
    content: "Your browser does not support anchored container queries.";
    background-color: wheat;
    display: block;
    text-align: center;
    padding: 1rem 0;
  }
}
```

```css live-sample___multiple-fallbacks
.anchor {
  anchor-name: --my-anchor;
  position: absolute;
}
```

Next, we position our infobox relative to our anchor by absolutely positioning it and giving it a `position-anchor` value of `--my-anchor`. This time we position it at the top-left of the anchor with a `position-area` value of `top left`. We then set three `position-try-fallbacks` — `flip-block`, `flip-inline`, and `flip-block flip-inline` — this causes the infobox to flip its position along its block axis, inline axis, or both, to stay on-screen when the anchor gets near to the different edges of the viewport.

Finally, we turn the infobox into an anchored query container by setting `container-type: anchored`.

```css live-sample___multiple-fallbacks
.infobox {
  position: absolute;
  position-anchor: --my-anchor;
  position-area: top left;
  position-try-fallbacks:
    flip-block,
    flip-inline,
    flip-block flip-inline;
  container-type: anchored;
}
```

At this point, we will show you the basic visual styles set on the infobox, to illustrate the fact that, in this case, we are setting these styles on the wrapper `<div>` inside the infobox rather than the infobox itself. As mentioned earlier, we are doing this so we can manipulate these styles via anchored container queries. This wouldn't be possible if they were set directly on the infobox, as it is the anchored query container.

Most notably, here we are setting a [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) value that creates a rounded corner on every corner of the infobox except for the bottom-right corner. Since the infobox is positioned to the top-left of the anchor, this corner acts as an arrow, pointing at the anchor.

```css live-sample___multiple-fallbacks
.infobox div {
  color: white;
  background-color: black;
  font-size: 1.4em;
  padding: 10px;
  margin: 1px;

  border-radius: 10px 10px 0 10px;
}
```

Finally, we define an anchored container query for each position-try fallback that may be applied to the infobox using `@container` at-rules. In each case, we alter the rounded corners applied to the infobox wrapper `<div>` so that the nearest corner to the anchor is always not rounded.

```css live-sample___multiple-fallbacks
@container anchored(fallback: flip-block) {
  .infobox div {
    border-radius: 10px 0 10px 10px;
  }
}

@container anchored(fallback: flip-inline) {
  .infobox div {
    border-radius: 10px 10px 10px 0;
  }
}

@container anchored(fallback: flip-block flip-inline) {
  .infobox div {
    border-radius: 0 10px 10px 10px;
  }
}
```

> [!NOTE]
> Again, we've hidden most of the basic styling for brevity, as well as the JavaScript that provides the movement controls (this isn't relevant to what we are trying to demonstrate here). To see the full code, open the example in the MDN Playground by pressing the "Play" button on one of the code blocks or the live rendering.

```js hidden live-sample___multiple-fallbacks
const anchorDiv = document.querySelector(".anchor");

let xPos = 250;
let yPos = 120;

function setPos() {
  const maxX = document.body.clientWidth - anchorDiv.clientWidth - 25;
  const maxY = document.body.clientHeight - anchorDiv.clientHeight - 25;

  if (xPos < 25) {
    xPos = 25;
  }

  if (xPos > maxX) {
    xPos = maxX;
  }

  if (yPos < 25) {
    yPos = 25;
  }

  if (yPos > maxY) {
    yPos = maxY;
  }

  anchorDiv.style.left = `${xPos}px`;
  anchorDiv.style.top = `${yPos}px`;
}

setPos();

document.body.addEventListener("keydown", (e) => {
  if (e.key === "w") {
    yPos -= 25;
  } else if (e.key === "d") {
    xPos += 25;
  } else if (e.key === "s") {
    yPos += 25;
  } else if (e.key === "a") {
    xPos -= 25;
  }

  setPos();
});

document.body.addEventListener("click", (e) => {
  xPos = e.clientX;
  yPos = e.clientY;

  setPos();
});
```

This example renders like so:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Anchor_positioning/Anchored_container_queries)

Try moving the anchor element around the viewport by:

- Clicking the mouse (or tapping the screen if you're on a touchscreen device) in the position you want to move the anchor to.
- Using the <kbd>W</kbd>, <kbd>A</kbd>, <kbd>S</kbd>, and <kbd>D</kbd> keys to move the anchor up, left, down, and right, respectively.

When you move the anchor element near the edges of the screen, note how the infobox moves to different positions around it to stay on-screen, and also how the `border-radius` set on the infobox changes so that the non-rounded corner is always pointing at the anchor. Moving the anchor into the different corners is guaranteed to show you the different effects.

## See also

- [CSS container queries](Web-CSS-Guides-Containment-Container_queries--5b4eada970.md)
- [Using container size and style queries](Web-CSS-Guides-Containment-Container_size_and_style_queries--6c0ebf8f25.md)
- [Using container scroll-state queries](Web-CSS-Guides-Conditional_rules-Container_scroll-state_queries--e7e62f5d54.md)
- [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) module
- [Learn: CSS positioning](../learn_web_development/Learn_web_development-Core-CSS_layout-Positioning--51167f76bb.md)
