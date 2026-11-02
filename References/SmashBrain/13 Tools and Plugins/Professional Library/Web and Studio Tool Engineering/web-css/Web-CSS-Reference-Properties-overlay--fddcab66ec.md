---
title: MDN — `overlay` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overlay
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 73169b15ba1b0f57e149c0b27aee8b038e0c89d1f094029b0ab66227537f6f47
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 869
upstream_status:
- experimental
---

# MDN — `overlay` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Top layer](../glossary/Glossary-Top_layer--ad70cac781.md) · [Popover API](../web-api/Web-API-Popover_API--416c138a35.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Animatable CSS properties](Web-CSS-Guides-Animations-Animatable_properties--f5d2a1b98f.md) · [CSS transitions](Web-CSS-Guides-Transitions--20447be368.md) · [`@starting-style` CSS at-rule](Web-CSS-Reference-At-rules--starting-style--09664ab03a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overlay) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/overlay/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/overlay/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.overlay`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overlay)

The **`overlay`** [CSS](Web-CSS--2f6ea8623d.md) property specifies whether an element appearing in the [top layer](../glossary/Glossary-Top_layer--ad70cac781.md) (for example, a shown [popover](../web-api/Web-API-Popover_API--416c138a35.md) or modal [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) element) is actually rendered in the top layer. This property is only relevant within a list of [transition-property](https://developer.mozilla.org/en-US/docs/Web/CSS/transition-property) values, and only if `allow-discrete` is set as the [transition-behavior](Web-CSS-Reference-Properties-transition-behavior--9d63e930b9.md).

It is important to note that `overlay` can _only_ be set by the browser — author styles cannot change the `overlay` value of any element. You can, however, add `overlay` to the [list of transition properties](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/transition-property) set on an element. This causes its removal from the top layer to be deferred so it can be animated instead of disappearing immediately.

> [!NOTE]
> When transitioning `overlay`, you need to set [`transition-behavior: allow-discrete`](Web-CSS-Reference-Properties-transition-behavior--9d63e930b9.md) on the transition so that it will animate. `overlay` animations differ from normal [discrete animations](Web-CSS-Guides-Animations-Animatable_properties--f5d2a1b98f.md) in that the visible (i.e., `auto`) state will always be shown for the full duration of the transition, regardless of whether it is the start or end state.

## Syntax

```css
/* Keyword values */
overlay: auto;
overlay: none;

/* Global values */
overlay: inherit;
overlay: initial;
overlay: revert;
overlay: revert-layer;
overlay: unset;
```

### Values

This property is specified as one of the following keyword values:

- `auto`
  - : The element is rendered in the top layer if it is promoted to the top layer.
- `none`
  - : The element is not rendered in the top layer.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overlay)

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overlay)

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

The `overlay` property is only present in the list of transitioned properties. As `overlay` is a user-agent controlled property, it is not declared in the pre-transition or post-transition states.

```css
html {
  font-family: "Helvetica", "Arial", sans-serif;
}

[popover]:popover-open {
  opacity: 1;
  transform: scaleX(1);
}

[popover] {
  font-size: 1.2rem;
  padding: 10px;

  /* Final state of the exit animation */
  opacity: 0;
  transform: scaleX(0);

  transition:
    opacity 0.7s,
    transform 0.7s,
    overlay 0.7s allow-discrete,
    display 0.7s allow-discrete;
  /* Equivalent to
  transition: all 0.7s allow-discrete; */
}

/* Needs to be included after the previous [popover]:popover-open
   rule to take effect, as the specificity is the same */
@starting-style {
  [popover]:popover-open {
    opacity: 0;
    transform: scaleX(0);
  }
}

/* Transition for the popover's backdrop */

[popover]::backdrop {
  background-color: transparent;
  transition:
    display 0.7s allow-discrete,
    overlay 0.7s allow-discrete,
    background-color 0.7s;
  /* Equivalent to
  transition: all 0.7s allow-discrete; */
}

[popover]:popover-open::backdrop {
  background-color: rgb(0 0 0 / 25%);
}

/* Nesting selectors (&) cannot represent pseudo-elements, so this 
   starting-style rule cannot be nested. */

@starting-style {
  [popover]:popover-open::backdrop {
    background-color: transparent;
  }
}
```

The two properties we want to animate are [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity) and [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md): we want the popover to fade in and out while growing and shrinking in the horizontal direction. We set a starting state for these properties on the default hidden state of the popover element (selected via `[popover]`), and an end state on the open state of the popover (selected via the [:popover-open](https://developer.mozilla.org/en-US/docs/Web/CSS/:popover-open) pseudo-class). We then set a [transition](Web-CSS-Reference-Properties-transition--5d723926a0.md) property to animate between the two.

Because the animated element is being promoted to the [top layer](../glossary/Glossary-Top_layer--ad70cac781.md) when shown and removed from the top layer when hidden, `overlay` is added to the list of transitioned elements. This ensures that the removal of the element from the top layer is deferred until the animation has ended. This doesn't make a huge difference for basic animations such as this one, but in more complex cases not doing this can result in the element being removed from the overlay too quickly, meaning the animation is not smooth or effective. Note that the [`transition-behavior: allow-discrete`](Web-CSS-Reference-Properties-transition-behavior--9d63e930b9.md) value is also set in the shorthand to enable discrete transitions.

The following steps are also required to get the animation working in both directions:

- A starting state for the animation is set inside the [@starting-style](Web-CSS-Reference-At-rules--starting-style--09664ab03a.md) at-rule. This is needed to avoid unexpected behavior. By default transitions are not triggered on elements' first style updates, or when the `display` type changes from `none` to another type. `@starting-style` allows you to override that default in a specific controlled fashion. Without this, the entry animation would not occur and the popover would just appear.
- `display` is also added to the list of transitioned elements so that the animated element is visible (set to `display: block`) throughout both the entry and exit animation. Without this, the exit animation would not be visible; in effect, the popover would just disappear. Again, `transition-behavior: allow-discrete` is required in this case for the animation to occur.

You'll note that we've also included a transition on the [::backdrop](Web-CSS-Reference-Selectors--backdrop--aedba70b25.md) that appears behind the popover when it opens, to provide a nice darkening animation. `[popover]:popover-open::backdrop` is needed to select the backdrop when the popover is open.

#### Result

The code renders as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overlay)

> [!NOTE]
> Because popovers change from `display: none` to `display: block` each time they are shown, the popover transitions from its `@starting-style` styles to its `[popover]:popover-open` styles every time the entry transition occurs. When the popover closes, it transitions from its `[popover]:popover-open` state to the default `[popover]` state.
>
> It is possible for the style transition on entry and exit to be different in such cases. See our [Demonstration of when starting styles are used](Web-CSS-Reference-At-rules--starting-style--09664ab03a.md) example for a proof of this.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overlay)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/overlay)

## See also

- [CSS transitions](Web-CSS-Guides-Transitions--20447be368.md) module
- [@starting-style](Web-CSS-Reference-At-rules--starting-style--09664ab03a.md)
- [transition-behavior](Web-CSS-Reference-Properties-transition-behavior--9d63e930b9.md)
- [Four new CSS features for smooth entry and exit animations](https://developer.chrome.com/blog/entry-exit-animations/) on developer.chrome.com (2023)
