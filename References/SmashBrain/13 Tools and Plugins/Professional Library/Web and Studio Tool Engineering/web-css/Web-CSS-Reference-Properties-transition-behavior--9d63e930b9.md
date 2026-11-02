---
title: MDN — `transition-behavior` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transition-behavior
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 985e33f87a4b8db767813e77cc730cefc9c4926bf2911a4f2c12a54b7e09895d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 839
---

# MDN — `transition-behavior` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Top layer](../glossary/Glossary-Top_layer--ad70cac781.md) · [Popover API](../web-api/Web-API-Popover_API--416c138a35.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Animatable CSS properties](Web-CSS-Guides-Animations-Animatable_properties--f5d2a1b98f.md) · [CSS transitions](Web-CSS-Guides-Transitions--20447be368.md) · [`@starting-style` CSS at-rule](Web-CSS-Reference-At-rules--starting-style--09664ab03a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transition-behavior) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/transition-behavior/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/transition-behavior/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.transition-behavior`

## Reference text

The **`transition-behavior`** [CSS](Web-CSS--2f6ea8623d.md) property specifies whether transitions will be started for properties whose animation behavior is [discrete](Web-CSS-Guides-Animations-Animatable_properties--f5d2a1b98f.md).

## Syntax

```css
/* Keyword values */
transition-behavior: allow-discrete;
transition-behavior: normal;

/* Global values */
transition-behavior: inherit;
transition-behavior: initial;
transition-behavior: revert;
transition-behavior: revert-layer;
transition-behavior: unset;
```

### Values

- `allow-discrete`
  - : Transitions will be started on the element for discrete animated properties.
- `normal`
  - : Transitions will _not_ be started on the element for discrete animated properties.

## Description

The `transition-behavior` property is only relevant when used in conjunction with other transition properties, notably [transition-property](https://developer.mozilla.org/en-US/docs/Web/CSS/transition-property) and [transition-duration](Web-CSS-Reference-Properties-transition-duration--b84ad2dc91.md), as no transition occurs if no properties are animated over a non-zero duration of time.

```css
.card {
  transition-property: opacity, display;
  transition-duration: 0.25s;
  transition-behavior: allow-discrete;
}

.card.fade-out {
  opacity: 0;
  display: none;
}
```

The `transition-behavior` value can be included as part of a shorthand [transition](Web-CSS-Reference-Properties-transition--5d723926a0.md) declaration. When included in the shorthand, when using or defaulting to all properties, the `allow-discrete` value has no impact on regular animatable properties. The following CSS is equivalent to the longhand declarations above:

```css
.card {
  transition: all 0.25s;
  transition: all 0.25s allow-discrete;
}

.card.fade-out {
  opacity: 0;
  display: none;
}
```

In the above snippet we include the `transition` property twice. The first instance does not include the `allow-discrete` value — this provides cross-browser support, ensuring the card's other properties still transition in browsers that don't support `transition-behavior`.

### Discrete animation behavior

Discrete-animated properties generally flip between two values 50% through animating between the two.

There is an exception, however, which is when animating to or from `display: none` or `content-visibility: hidden`. In this case, the browser will flip between the two values so that the transitioned content is shown for the entire animation duration.

So for example:

- When animating `display` from `none` to `block` (or another visible `display` value), the value will flip to `block` at `0%` of the animation duration so it is visible throughout.
- When animating `display` from `block` (or another visible `display` value) to `none`, the value will flip to `none` at `100%` of the animation duration so it is visible throughout.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transition-behavior)

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transition-behavior)

## Examples

### Transitioning a popover

In this example, a [popover](../web-api/Web-API-Popover_API--416c138a35.md) is animated as it [transitions](Web-CSS-Guides-Transitions--20447be368.md) from hidden to shown and back again.

#### HTML

The HTML contains a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element declared as a popover using the [popover](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) attribute, and a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) element designated as the popover's display control using its [popovertarget](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) attribute.

```html
<button popovertarget="mypopover">Show the popover</button>
<div popover="auto" id="mypopover">I'm a Popover! I should animate.</div>
```

#### CSS

```css hidden
html {
  font-family: "Helvetica", "Arial", sans-serif;
}

[popover] {
  font-size: 1.2rem;
  padding: 10px;
}
```

```css
[popover]:popover-open {
  opacity: 1;
  transform: scaleX(1);
}

[popover] {
  /* Final state of the exit animation */
  opacity: 0;
  transform: scaleX(0);

  transition-property: opacity, transform, overlay, display;
  transition-duration: 0.7s;
  transition-behavior: allow-discrete;
  /* Using the shorthand transition property, we could write:
    transition: 
      opacity 0.7s,
      transform 0.7s,
      overlay 0.7s allow-discrete,
      display 0.7s allow-discrete;

    or even:
    transition: all 0.7s allow-discrete;
  */
}

/* Needs to be included after the previous [popover]:popover-open 
   rule to take effect, as the specificity is the same */
@starting-style {
  [popover]:popover-open {
    opacity: 0;
    transform: scaleX(0);
  }
}
```

The two properties we want to animate are [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity) and [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md): we want the popover to fade in and out while growing and shrinking in the horizontal direction. We set a starting state for these properties on the default hidden state of the popover element (selected via `[popover]`), and an end state on the open state of the popover (selected via the [:popover-open](https://developer.mozilla.org/en-US/docs/Web/CSS/:popover-open) pseudo-class). We then set a [transition](Web-CSS-Reference-Properties-transition--5d723926a0.md) property to animate between the two.

Because the animated element is being promoted to the [top layer](../glossary/Glossary-Top_layer--ad70cac781.md) when shown and removed from the top layer when hidden — which also means that its hidden state has [`display: none`](Web-CSS-Reference-Properties-display--50b77cc262.md) set on it — the following properties are added to the list of transitioned elements to get the animation working in both directions. In both cases, `transition-behavior: allow-discrete` is set in the shorthand to enable discrete animation.

- `display`: Required so that the animated element is visible (set to `display: block`) throughout both the entry and exit animation. Without this, the exit animation would not be visible; in effect, the popover would just disappear.
- [overlay](Web-CSS-Reference-Properties-overlay--fddcab66ec.md): Required to make sure that the removal of the element from the top layer is deferred until the animation has been completed. This doesn't make a huge difference for basic animations such as this one, but in more complex cases not doing this can result in the element being removed from the overlay too quickly, meaning the animation is not smooth or effective.

In addition, a starting state for the animation is set inside the [@starting-style](Web-CSS-Reference-At-rules--starting-style--09664ab03a.md) at-rule. This is needed to avoid unexpected behavior. By default transitions are not triggered on elements' first style updates, or when the `display` type changes from `none` to another type. `@starting-style` allows you to override that default in a specific controlled fashion. Without this, the entry animation would not occur and the popover would just appear.

#### Result

The code renders as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transition-behavior)

> [!NOTE]
> Because popovers change from `display: none` to `display: block` each time they are shown, the popover transitions from its `@starting-style` styles to its `[popover]:popover-open` styles every time the entry transition occurs. When the popover closes, it transitions from its `[popover]:popover-open` state to the default `[popover]` state.
>
> It is possible for the style transition on entry and exit to be different in such cases. See our [Demonstration of when starting styles are used](Web-CSS-Reference-At-rules--starting-style--09664ab03a.md) example for a proof of this.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transition-behavior)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transition-behavior)

## See also

- [overlay](Web-CSS-Reference-Properties-overlay--fddcab66ec.md)
- [@starting-style](Web-CSS-Reference-At-rules--starting-style--09664ab03a.md)
- [CSS transitions](Web-CSS-Guides-Transitions--20447be368.md) module
- [Four new CSS features for smooth entry and exit animations](https://developer.chrome.com/blog/entry-exit-animations/) on developer.chrome.com (2023)
