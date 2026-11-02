---
title: MDN — `:user-valid` CSS pseudo-class
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:user-valid
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8b9a146082f084fb5aa245e4a7fa8e39e83a3d18651137e7babff1a48806cb93
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 294
---

# MDN — `:user-valid` CSS pseudo-class

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`:invalid` CSS pseudo-class](Web-CSS-Reference-Selectors--invalid--297d200ea7.md) · [`:optional` CSS pseudo-class](Web-CSS-Reference-Selectors--optional--ff5fa96fbc.md) · [`:required` CSS pseudo-class](Web-CSS-Reference-Selectors--required--e7e4df0149.md) · [`:valid` CSS pseudo-class](Web-CSS-Reference-Selectors--valid--fad9a971d3.md) · [Pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:user-valid) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_user-valid/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_user-valid/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-class`
- browser-compat: `css.selectors.user-valid`

## Reference text

The **`:user-valid`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-class](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) represents any validated form element whose value validates correctly based on its [validation constraints](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md). However, unlike [:valid](Web-CSS-Reference-Selectors--valid--fad9a971d3.md) it only matches once the user has interacted with it.

This pseudo-class is applied if the form control is valid and any of the following has occurred:

- The user made a change to the form control and committed the change such as by moving focus elsewhere.
- The user has attempted to submit the form, even if no change was made to the control.
- The value was invalid when it gained focus, and the user made a change making it valid, even if focus is still in the control.

Once this pseudo-class has been applied, the user-agent re-validates whether the control is valid at every keystroke when the control has focus.

- If the control has focus, and the value was invalid when it gained focus, re-validate on every keystroke.

The result is that if the control was valid when the user started interacting with it, the validity styling is changed only when the user shifts focus to another control. However, if the user is trying to correct a previously-flagged value, the control shows immediately when the value becomes valid. Required items are flagged as invalid only if the user changes them or attempts to submit an unchanged invalid value.

## Syntax

```css
:user-valid {
  /* ... */
}
```

## Examples

### Setting a color and symbol on :user-valid

In the following example, the green border and ✅ only display once the user has interacted with the field.
Try changing the email address to another valid email to see it in action.

```html
<label for="email">Email *: </label>
<input id="email" name="email" type="email" value="test@example.com" required />
<span></span>
```

```css
input:user-valid {
  border: 2px solid green;
}

input:user-valid + span::before {
  content: "✓";
  color: green;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:user-valid)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:user-valid)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:user-valid)

## See also

- [:valid](Web-CSS-Reference-Selectors--valid--fad9a971d3.md)
- [:invalid](Web-CSS-Reference-Selectors--invalid--297d200ea7.md)
- [:required](Web-CSS-Reference-Selectors--required--e7e4df0149.md)
- [:optional](Web-CSS-Reference-Selectors--optional--ff5fa96fbc.md)
- [:user-invalid](https://developer.mozilla.org/en-US/docs/Web/CSS/:user-invalid)
