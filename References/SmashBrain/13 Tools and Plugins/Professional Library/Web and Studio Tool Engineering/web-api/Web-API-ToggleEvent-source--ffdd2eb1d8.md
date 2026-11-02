---
title: 'MDN — ToggleEvent: source property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ToggleEvent/source
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 18b80fcad26dca27bb89cda718fba680ec9c91cf069693bafa3c437f8d65968e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 499
---

# MDN — ToggleEvent: source property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](Web-API-Element--269bf6482f.md) · [HTMLElement: togglePopover() method](Web-API-HTMLElement-togglePopover--636d3c3c92.md) · [HTMLElement: toggle event](Web-API-HTMLElement-toggle_event--dcf21abbcc.md) · [Popover API](Web-API-Popover_API--416c138a35.md) · [Using the Popover API](Web-API-Popover_API-Using--289f850fee.md) · [ToggleEvent](Web-API-ToggleEvent--67b61de916.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ToggleEvent/source) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/toggleevent/source/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/toggleevent/source/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ToggleEvent.source`

## Reference text

The **`source`** read-only property of the [ToggleEvent](Web-API-ToggleEvent--67b61de916.md) interface is an [Element](Web-API-Element--269bf6482f.md) object instance representing the HTML popover control element that initiated the toggle.

## Value

An [Element](Web-API-Element--269bf6482f.md) object instance, or `null` if the popover was not activated by a control element.

## Description

A [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) element can be set as a popover control by specifying the [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) of the popover element in its [`commandfor`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) or [`popovertarget`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) attribute (if the button is specified using `<input type="button">`, only the `popovertarget` attribute works).

When the [`toggle`](Web-API-HTMLElement-toggle_event--dcf21abbcc.md) event fires on the popover, the `ToggleEvent` event object's `source` property will then contain a reference to the popover control button that initiated the toggle. This is useful for running different code in response to the `toggle` event depending on which popover control initiated it (see an [example](#basic_source_usage)).

Before the `source` property existed, you had to manually reimplement the `command` attribute functionality in JavaScript to provide a similar identifier and then monitor it to identify which button invoked the popover.
In addition, there was a danger of such JavaScript tasks blocking the showing or hiding of the popover.
The `toggle` event is asynchronous, and therefore avoids this problem.

If the popover element is not activated by a control button — for example, if it's controlled using a JavaScript method such as [HTMLElement.togglePopover()](Web-API-HTMLElement-togglePopover--636d3c3c92.md) — the `source` property is `null`.

## Examples

### Basic `source` usage

This demo shows how to use the `source` property to perform different actions based on the control button that closes the popover element.

#### HTML

Our markup contains a `<button>`, a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md), and a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element. The `<div>` is designated as an [`auto` popover](Web-API-Popover_API-Using--289f850fee.md), and the button is designated as a control for showing the popover using the [`commandfor`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) and [`command`](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) attributes.
The popover contains a heading asking the user if they would like a cookie, and two buttons labeled **Yes** and **No** allowing them to select an answer. Each of these buttons is designated as a control for hiding the popover.

```html live-sample___toggleevent-source
<button commandfor="popover" command="show-popover">
  Select cookie preference
</button>
<p id="output"></p>
<div id="popover" popover="auto">
  <h3>Would you like a cookie?</h3>
  <button id="yes" commandfor="popover" command="hide-popover">Yes</button>
  <button id="no" commandfor="popover" command="hide-popover">No</button>
</div>
```

```css hidden live-sample___toggleevent-source
html {
  font-family: sans-serif;
}

[popover] {
  border: 1px solid grey;
  padding: 10px 20px;
  border-radius: 5px;
}

[popover] h3 {
  margin: 0 0 10px;
}
```

#### JavaScript

In our script, we start off by grabbing references to the `"yes"` and `"no"` buttons, the popover, and the output `<p>`.

```js live-sample___toggleevent-source
const yesBtn = document.getElementById("yes");
const noBtn = document.getElementById("no");
const popover = document.getElementById("popover");
const output = document.getElementById("output");
```

We've added feature detection for the HTML `command` attribute and the `source` property. If either is not supported in the browser, we print a message in the `<p>` element. If both are supported, we add a [`toggle`](Web-API-HTMLElement-toggle_event--dcf21abbcc.md) event listener to the popover element. When the event fires, the code checks if the `"yes"` or `"no"` button was used to toggle (hide) the popover element; an appropriate message is printed to the output `<p>` in each case.

```js live-sample___toggleevent-source
if (yesBtn.command === undefined) {
  output.textContent = "Popover control command attribute not supported.";
} else {
  popover.addEventListener("toggle", (event) => {
    if (event.source === undefined) {
      output.textContent = "ToggleEvent.source not supported.";
    } else if (event.source === yesBtn) {
      output.textContent = "Cookie set!";
    } else if (event.source === noBtn) {
      output.textContent = "No cookie set.";
    }
  });
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ToggleEvent/source)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ToggleEvent/source)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ToggleEvent/source)

## See also

- [Popover API](Web-API-Popover_API--416c138a35.md)
