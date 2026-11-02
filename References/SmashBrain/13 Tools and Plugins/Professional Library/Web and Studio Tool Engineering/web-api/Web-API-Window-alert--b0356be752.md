---
title: 'MDN — Window: alert() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/alert
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a0667ceae6c19b80a02e66af98449c0c61c39f25b4da7d9e44a25eccb5994b6d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 218
---

# MDN — Window: alert() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window: confirm() method](Web-API-Window-confirm--1dc5ec746e.md) · [Window: prompt() method](Web-API-Window-prompt--d3501707b2.md) · [`<dialog>` HTML dialog element](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/alert) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/alert/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/alert/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Window.alert`

## Reference text

`window.alert()` instructs the browser to display a dialog with an optional message, and to wait until the user dismisses the dialog.

Under some conditions — for example, when the user switches tabs — the browser may not actually display a dialog, or may not wait for the user to dismiss the dialog.

## Syntax

```js-nolint
alert()
alert(message)
```

### Parameters

- `message` *[optional]*
  - : A string you want to display in the alert dialog, or, alternatively, an object that
    is converted into a string and displayed.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

```js
window.alert("Hello world!");
alert("Hello world!");
```

Both produce:

[Source image: Black alert dialog box. At the top left small circle icon follow by white open and close square brackets containing this white text: JavaScript application. Below on the left, a Hello world! white text. And on the bottom right a small blue button. The button's text is: ok in black.](https://developer.mozilla.org/en-US/docs/Web/API/Window/alert/alerthelloworld.png)

## Notes

The alert dialog should be used for messages which do not require any response on the
part of the user, other than the acknowledgement of the message.

Dialog boxes are modal windows - they
prevent the user from accessing the rest of the program's interface until the dialog box
is closed. For this reason, you should not overuse any function that creates a dialog
box (or modal window).

Alternatively [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) element can be used to display alerts.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/alert)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/alert)

## See also

- [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) element
- [confirm](Web-API-Window-confirm--1dc5ec746e.md)
- [prompt](Web-API-Window-prompt--d3501707b2.md)
