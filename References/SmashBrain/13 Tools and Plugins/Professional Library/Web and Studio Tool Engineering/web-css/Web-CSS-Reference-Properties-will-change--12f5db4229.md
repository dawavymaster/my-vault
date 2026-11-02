---
title: MDN — `will-change` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/will-change
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 80326732ac9e4f777577ae1a65a1f902eb31c1f8ff5e86999606ff2cd43de3b9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 999
---

# MDN — `will-change` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: mouseenter event](../web-api/Web-API-Element-mouseenter_event--810d951d8f.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Stacking context](Web-CSS-Guides-Positioned_layout-Stacking_context--16209137e3.md) · [`@keyframes` CSS at-rule](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) · [`animation` CSS property](Web-CSS-Reference-Properties-animation--7e44d06d6b.md) · [`box-shadow` CSS property](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/will-change) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/will-change/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/will-change/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.will-change`

## Reference text

The **`will-change`** [CSS](Web-CSS--2f6ea8623d.md) property enables optimizing animations by providing a rendering hint to a browser about how an element is expected to change.

## Syntax

```css
/* Keyword values */
will-change: auto;
will-change: scroll-position;
will-change: contents;

/* <custom-ident> values */
will-change: transform;
will-change: opacity;

/* multiple values */
will-change: left, top;

/* Global values */
will-change: inherit;
will-change: initial;
will-change: revert;
will-change: revert-layer;
will-change: unset;
```

### Values

The value is either `auto` or one or more comma separated `<animatable-feature>` values:

- `auto`
  - : Indicates that the browser applies whatever heuristics and optimizations it normally does. This is the default value.

- `<animatable-feature>`
  - : Represents one of the following:
    - `scroll-position`
      - : Specifies that the scroll position of the element is expected to change in the near future, indicating the browser can optimize the rendering of overflowing content.

    - `contents`
      - : Specifies that the element's contents, including all the elements in its subtree, are expected to change in the near future, indicating the browser can cache the element less aggressively.

    - [&lt;custom-ident&gt;](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md)
      - : Specifies the name of a CSS property, as an [ident](Web-CSS-Reference-Values-ident--c6a2a30b4d.md), whose value is animated or otherwise expected to change in the near future. If the specified `<ident>` represents a property shorthand, all of its longhand components are applied. The value cannot be `will-change`, `none`, `all`, `auto`, `scroll-position`, or `contents`.

## Description

The `will-change` property provides a rendering hint to the browser indicating which properties are expected to be animated or otherwise changed. This enables browsers to create the necessary rendering optimizations to enable smoother changes and avoid [jank](https://developer.mozilla.org/en-US/docs/Glossary/jank).

The `will-change` property is aimed at improving rendering performance. This property can improve performance for elements with frequent repaints and reflows or for those that use properties such as [box-shadow](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md) and [clip-path](Web-CSS-Reference-Properties-clip-path--9a10446fa0.md) to create complex visual effects.

Applying the property to an element applies the value to the element's entire subtree, indicating that any of the descendants can change. For this reason, applying a non-`auto` value on a large section, such as the [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md), can actually be bad for a page's performance. Instead, limit the use of this property to deeply nested elements, containing as little of the document as possible.

> [!WARNING]
> Use the `will-change` property as a last resort to try to deal with existing performance problems. Don't use it to anticipate performance problems.

Proper usage of this property can be a bit tricky. Keep the following guidelines in mind:

- **Don't apply `will-change` to too many elements**: The browser already tries as hard as it can to optimize everything. Some of the stronger optimizations that are likely to be tied to `will-change` end up using a lot of a machine's resources. Overusing the property can cause the page to slow down instead of improving its performance.
- **Use sparingly**: The browser's normal behavior for optimizations is to remove the optimizations as soon as it can and revert to normal state. But adding `will-change` directly to a stylesheet implies that the targeted elements are always a few moments away from changing and the browser will keep the optimizations for a much longer time than it would have otherwise. So it is a good practice to switch `will-change` on and off using script code before and after the change occurs.
- **Don't apply will-change to elements to perform premature optimization**: If your page is performing well, don't add the `will-change` property to elements just to wring out a little more speed. `will-change` is intended to be used as a last resort to try to deal with existing performance problems. It should not be used to anticipate performance problems. Excessive use of `will-change` will result in excessive memory use and will cause more complex rendering to occur as the browser attempts to prepare for the possible change. This will lead to worse performance.
- **Give it sufficient time to work**: This property enables you to signal to the browser about properties that are likely to change, so the browser can choose to apply any ahead-of-time optimizations before the property change occurs. For this reason, you should give the browser some time to do the optimizations. Predict slightly ahead of time that something will change, and then set `will-change`.
- **Be aware that `will-change` may influence the visual appearance of elements**: When used with property values that create a [stacking context](Web-CSS-Guides-Positioned_layout-Stacking_context--16209137e3.md) (e.g., `will-change: opacity`), the stacking context is created up front.

### Animations

If applying `will-change` to improve animations, add the property before the animation starts, not within the [@keyframes](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) animation definitions. Animated properties are treated as if they're already included in a `will-change`, so there's no reason to add them there.

### Via stylesheet

It may be appropriate to include `will-change` in your style sheet for an application that does page flips on key presses like an album or a slide deck presentation where the pages are large and complex. This will let browser prepare the transition ahead of time and allow for snappy transitions between the pages as soon as the key is pressed. But use caution with the `will-change` property directly in stylesheets. It may cause the browser to keep the optimization in memory for much longer than it is needed.

```css
.slide {
  will-change: transform;
}
```

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/will-change)

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/will-change)

## Examples

### Basic usage

This example demonstrates the basic CSS application of the `will-change` property.

#### CSS

We use CSS to apply the `will-change` property to the `#element`, providing a hint to the browser that the [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md) and [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity) property values will be animated or otherwise change in the near future.

```css
#element {
  will-change: transform, opacity;
}
```

### Via script

This example shows how to apply the `will-change` property when needed and remove optimizations when done using JavaScript, which is generally how `will-change` should be applied.

#### JavaScript

We use JavaScript to add the `will-change` property to `#element` when the element is hovered over by using the [mouseenter](../web-api/Web-API-Element-mouseenter_event--810d951d8f.md) event. Setting `will-change` to `transform, opacity` tells the browser to optimize for changes to the [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md) and [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity) properties. When the [animationend](https://developer.mozilla.org/en-US/docs/Web/API/Element/animationend_event) event occurs, our script sets the value to `auto`.

```js
const el = document.getElementById("element");

el.addEventListener("mouseenter", hintBrowser);
el.addEventListener("animationEnd", removeHint);

function hintBrowser() {
  this.style.willChange = "transform, opacity";
}

function removeHint() {
  this.style.willChange = "auto";
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/will-change)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/will-change)

## See also

- [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md)
- Individual transform properties: [translate](https://developer.mozilla.org/en-US/docs/Web/CSS/translate), [scale](https://developer.mozilla.org/en-US/docs/Web/CSS/scale), [rotate](https://developer.mozilla.org/en-US/docs/Web/CSS/rotate)
- [animation](Web-CSS-Reference-Properties-animation--7e44d06d6b.md)
- [CSS will change](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Will_change) module
