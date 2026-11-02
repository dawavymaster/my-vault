---
title: MDN — `::picker()` CSS pseudo-element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::picker
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 32587505d4af0be50f416f1178d1de6b0871cf7fcea3a964bb44851f1e636c81
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 604
---

# MDN — `::picker()` CSS pseudo-element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Customizable select elements](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md) · [Popover API](../web-api/Web-API-Popover_API--416c138a35.md) · [Using the Popover API](../web-api/Web-API-Popover_API-Using--289f850fee.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) · [Fallback options and conditional hiding for overflow](Web-CSS-Guides-Anchor_positioning-Try_options_hiding--b1c1b27caa.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::picker) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_picker/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_picker/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-element`
- browser-compat: `css.selectors.picker`

## Reference text

The **`::picker()`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-element](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) targets the picker part of an element, for example the drop-down picker of a [customizable select element](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md).

## Syntax

```css-nolint
::picker(<ident>) {
  /* ... */
}
```

### Parameters

- [ident](Web-CSS-Reference-Values-ident--c6a2a30b4d.md)
  - : A string representing the element whose picker you want to target. The following values are available:
    - `select`
      - : The drop-down picker of customizable select elements.

## Description

The `::picker()` pseudo-element targets the picker part of a form control, that is, the pop-up part that appears to allow you to make a selection when you press the control button. It is only available to target when the originating element has a picker and has base appearance set on it via the [appearance](Web-CSS-Reference-Properties-appearance--57c927fd1b.md) property `base-select` value.

The `::picker(select)` selector targets all descendants of customizable `<select>` element except for the first `<button>` child; these descendants are grouped together by the browser and rendered as the picker. The first `<button>` child represents the control button that opens the picker when pressed.

This allows you to target all of the picker contents as a single entity, for example if you want to customize its border, animate it when it appears and disappears, or position it somewhere different to the default position. Our [customizable select elements](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md) guide shows many examples of `::picker(select)` usage.

### Picker popover behavior

The `<select>` element and the picker have an implicit invoker/popover relationship assigned to them automatically, as specified by the [Popover API](../web-api/Web-API-Popover_API--416c138a35.md). See [Using the Popover API](../web-api/Web-API-Popover_API-Using--289f850fee.md) for more details of popover behavior, and see [Animating the picker drop-down using popover states](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md) for a typical use case allowed by the implicit popover association.

### Picker anchor positioning

A further side-effect of the implicit invoker/popover relationship mentioned above is that the `<select>` element and the picker also have an implicit anchor reference, meaning that the picker is automatically associated with the select via [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md). This has several advantages, most notably:

- The browser default styles position the picker relative to the button (the anchor) and you can customize this position as explained in [Positioning elements relative to their anchor](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md). For reference, the related default styles are as follows:

  ```css
  inset: auto;
  margin: 0;
  min-inline-size: anchor-size(self-inline);
  min-block-size: 1lh;
  /* Go to the edge of the viewport, and add scrollbars if needed. */
  max-block-size: stretch;
  overflow: auto;
  /* Below and span-right, by default. */
  position-area: block-end span-inline-end;
  ```

- The browser default styles also define some position-try fallbacks that reposition the picker if it is in danger of overflowing the viewport. Position-try fallbacks are explained in the [Fallback options and conditional hiding for overflow](Web-CSS-Guides-Anchor_positioning-Try_options_hiding--b1c1b27caa.md) guide. For reference, the related default fallback styles are as follows:

  ```css
  position-try-order: most-block-size;
  position-try-fallbacks:
    /* First try above and span-right, */
    /* then below but span-left, */
    /* then above and span-left. */
    block-start span-inline-end,
    block-end span-inline-start,
    block-start span-inline-start;
  ```

> [!NOTE]
> If you want to remove the implicit anchor reference to stop the picker from being anchored to the `<select>` element, you can do so by setting the `position-anchor` property of the picker to an anchor name that doesn't exist in the current document, such as `--not-an-anchor-name`. See also [removing an anchor association](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md).

## Examples

### Basic custom select usage

To opt-in to the custom select functionality and minimal browser base styles (and remove the OS-provided styling), the `<select>` element and its picker both need to have an [appearance](Web-CSS-Reference-Properties-appearance--57c927fd1b.md) value of `base-select` set on them:

```css
select,
::picker(select) {
  appearance: base-select;
}
```

You could then, for example, remove the picker's default black [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md):

```css
::picker(select) {
  border: none;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::picker)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::picker)

## See also

- [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md), [option](../web-html/Web-HTML-Reference-Elements-option--fc17878b99.md), [optgroup](../web-html/Web-HTML-Reference-Elements-optgroup--e7688841d8.md), [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md), [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md), [selectedcontent](../web-html/Web-HTML-Reference-Elements-selectedcontent--a2fcf6420d.md)
- [appearance](Web-CSS-Reference-Properties-appearance--57c927fd1b.md)
- [::picker-icon](Web-CSS-Reference-Selectors--picker-icon--64747071f7.md), [::checkmark](Web-CSS-Reference-Selectors--checkmark--484255a519.md)
- [:open](Web-CSS-Reference-Selectors--open--2f985f79c4.md), [:checked](Web-CSS-Reference-Selectors--checked--8db3775ace.md)
- [Customizable select elements](../learn_web_development/Learn_web_development-Extensions-Forms-Customizable_select--cafaef2033.md)
