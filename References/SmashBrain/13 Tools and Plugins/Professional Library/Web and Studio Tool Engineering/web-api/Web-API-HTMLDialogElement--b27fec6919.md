---
title: MDN — HTMLDialogElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0de0f56351d975ab516952b4e2999c59a80e034232ac1ef61a26513132ddf9ea
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 757
---

# MDN — HTMLDialogElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: click event](Web-API-Element-click_event--d744aafd10.md) · [Event: preventDefault() method](Web-API-Event-preventDefault--09dc14c50e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLDialogElement: cancel event](Web-API-HTMLDialogElement-cancel_event--2e81d4d981.md) · [HTMLDialogElement: closedBy property](Web-API-HTMLDialogElement-closedBy--bdc10f53b7.md) · [HTMLDialogElement: open property](Web-API-HTMLDialogElement-open--7084a1f874.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmldialogelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmldialogelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `['api.HTMLDialogElement', 'api.HTMLElement.beforetoggle_event.dialog_elements', 'api.HTMLElement.toggle_event.dialog_elements']`

## Reference text

The **`HTMLDialogElement`** interface provides methods to manipulate [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) elements. It inherits properties and methods from the [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) interface.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement)

## Instance properties

_Also inherits properties from its parent interface, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLDialogElement.closedBy](Web-API-HTMLDialogElement-closedBy--bdc10f53b7.md)
  - : A string that sets or returns the [`closedby`](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) HTML attribute, indicating the types of user actions that can be used to close the dialog.
- [HTMLDialogElement.open](Web-API-HTMLDialogElement-open--7084a1f874.md)
  - : A boolean value reflecting the [`open`](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) HTML attribute, indicating whether the dialog is available for interaction.
- [HTMLDialogElement.returnValue](Web-API-HTMLDialogElement-returnValue--254eabb8b0.md)
  - : A string that sets or returns the return value for the dialog.

## Instance methods

_Also inherits methods from its parent interface, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLDialogElement.close()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/close)
  - : Closes the dialog. An optional string may be passed as an argument, updating the [returnValue](Web-API-HTMLDialogElement-returnValue--254eabb8b0.md) of the dialog.
- [HTMLDialogElement.requestClose()](Web-API-HTMLDialogElement-requestClose--544ab169f2.md)
  - : Requests to close the dialog. An optional string may be passed as an argument, updating the [returnValue](Web-API-HTMLDialogElement-returnValue--254eabb8b0.md) of the dialog.
- [HTMLDialogElement.show()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/show)
  - : Displays the dialog modelessly, i.e., still allowing interaction with content outside of the dialog.
- [HTMLDialogElement.showModal()](Web-API-HTMLDialogElement-showModal--120b4d756c.md)
  - : Displays the dialog as a modal, over the top of any other dialogs that might be present. Everything outside the dialog is [inert](Web-API-HTMLElement-inert--3a4ac21d18.md) with interactions outside the dialog being blocked.

## Events

_Also inherits events from its parent interface, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

Listen to these events using [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the `oneventname` property of this interface.

- [cancel](Web-API-HTMLDialogElement-cancel_event--2e81d4d981.md)
  - : Fired when the dialog is requested to close, whether with the escape key, or via the [requestClose()](Web-API-HTMLDialogElement-requestClose--544ab169f2.md) method. If the event is canceled (via [Event.preventDefault()](Web-API-Event-preventDefault--09dc14c50e.md)), the dialog will remain open. If not canceled, the dialog will close and the [close](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/close_event) event will be fired.
- [close](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/close_event)
  - : Fired when the dialog is closed.

## Examples

### Open / close a modal dialog

The following example shows a button that, when clicked, uses the [showModal()](Web-API-HTMLDialogElement-showModal--120b4d756c.md) function to open a modal dialog containing a form.

While open, everything other than the modal dialog's contents is inert.
You can click the _Close_ button to close the dialog (via the [close()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/close) function), or submit the form via the _Confirm_ button.

The example demonstrates:

1. Closing a form with the [close()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/close) function
2. Closing a form on form submit and setting the dialog [returnValue](Web-API-HTMLDialogElement-returnValue--254eabb8b0.md)
3. Closing a form with the <kbd>Esc</kbd> key
4. "state change" events that can be fired on the dialog: [cancel](Web-API-HTMLDialogElement-cancel_event--2e81d4d981.md) and [close](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/close_event), and the inherited events [beforetoggle](Web-API-HTMLElement-beforetoggle_event--4c603a107e.md), and [toggle](Web-API-HTMLElement-toggle_event--dcf21abbcc.md).

#### HTML

```html
<dialog id="dialog">
  <button id="close" type="button">Close</button>
  <form method="dialog" id="form">
    <p>
      <label for="fav-animal">Favorite animal:</label>
      <select id="fav-animal" name="favAnimal" required>
        <option></option>
        <option>Brine shrimp</option>
        <option>Red panda</option>
        <option>Spider monkey</option>
      </select>
    </p>
    <div>
      <button id="submit" type="submit">Confirm</button>
    </div>
  </form>
</dialog>

<button id="open">Open dialog</button>
```

```html hidden
<pre id="log"></pre>
```

```css hidden
#log {
  height: 170px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

```js hidden
const logElement = document.getElementById("log");
function log(text) {
  logElement.innerText = `${logElement.innerText}${text}\n`;
  logElement.scrollTop = logElement.scrollHeight;
}
```

#### JavaScript

##### Open the dialog

The code first gets objects for the [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) element, the [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) elements, and the [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element.
It then adds a listener to call the [HTMLDialogElement.showModal()](Web-API-HTMLDialogElement-showModal--120b4d756c.md) function when the _Open Dialog_ button is clicked.

```js
const dialog = document.getElementById("dialog");
const openButton = document.getElementById("open");

// Open button opens a modal dialog
openButton.addEventListener("click", () => {
  log(`dialog: showModal()`);
  dialog.showModal();
});
```

##### Close the dialog when the _Close_ button is clicked

Next we add a listener to the _Close_ button [click](Web-API-Element-click_event--d744aafd10.md) event. The handler set the [returnValue](Web-API-HTMLDialogElement-returnValue--254eabb8b0.md) and calls the [close()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/close) function to close the dialog.

```js
// Close button closes the dialog box
const closeButton = document.getElementById("close");
closeButton.addEventListener("click", () => {
  dialog.returnValue = ""; // Reset return value
  log(`dialog: close()`);
  dialog.close();
  // Alternatively, we could use dialog.requestClose(""); with an empty return value.
});
```

##### Close the dialog when _Confirm_ button is clicked via form submission

Next we add a listener to the [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) [submit](Web-API-HTMLFormElement-submit_event--1aa3eeed06.md) event.
The form is submitted when the required [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element has a value and the _Confirm_ button is clicked. If the [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) element does not have a value the form will not submit and the dialog will remain open.

```js
// Confirm button closes dialog if there is a selection.
const form = document.getElementById("form");
const selectElement = document.getElementById("fav-animal");
form.addEventListener("submit", () => {
  log(`form: submit`);
  // Set the return value to the selected option value
  dialog.returnValue = selectElement.value;
  // We don't need to close the dialog here
  // submitting the form with method="dialog" will do that automatically.
  // dialog.close();
});
```

##### Get the `returnValue` on `close`

Calling [close()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/close) (or successfully submitting a form with `method="dialog"`) fires the [close](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/close_event) event, which we implement below by logging the return value of the dialog.

```js
dialog.addEventListener("close", (event) => {
  log(`close_event: (dialog.returnValue: "${dialog.returnValue}")`);
});
```

##### `cancel` event

The [cancel](Web-API-HTMLDialogElement-cancel_event--2e81d4d981.md) event is fired when "platform specific methods" are used to close the dialog, such as the <kbd>Esc</kbd> key.
It is also fired when the [requestClose()](Web-API-HTMLDialogElement-requestClose--544ab169f2.md) method is called.
The event is "cancelable" which means that we could use it to prevent the dialog from closing.
Here we just treat the cancel as a "close" operation, and reset the [returnValue](Web-API-HTMLDialogElement-returnValue--254eabb8b0.md) to `""` to clear any value that may have been set.

```js
dialog.addEventListener("cancel", (event) => {
  log(`cancel_event: (dialog.returnValue: "${dialog.returnValue}")`);
  dialog.returnValue = ""; // Reset value
});
```

##### `toggle` event

The [toggle](Web-API-HTMLElement-toggle_event--dcf21abbcc.md) event (inherited from [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)) is fired just after a dialog has opened or closed (but before the [close](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/close_event) event).

Here we add a listener to log when the dialog opens and closes.

> [!NOTE]
> The [toggle](Web-API-HTMLElement-toggle_event--dcf21abbcc.md) and [beforetoggle](Web-API-HTMLElement-beforetoggle_event--4c603a107e.md) events may not be fired at dialog elements on all browsers.
> On these browser versions you can instead check the [open](Web-API-HTMLDialogElement-open--7084a1f874.md) property after attempting to open/close the dialog.

```js
dialog.addEventListener("toggle", (event) => {
  log(`toggle event: newState: ${event.newState}`);
});
```

##### `beforetoggle` event

The [beforetoggle](Web-API-HTMLElement-beforetoggle_event--4c603a107e.md) event (inherited from [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)) is a cancellable event that is fired just before a dialog is opened or closed.
If needed, this can be used to prevent a dialog from showing, or to perform actions on other elements that are affected by the dialog open/close state, such as adding classes on them to trigger animations.

In this case we just log the old and new state.

```js
dialog.addEventListener("beforetoggle", (event) => {
  log(
    `beforetoggle event: oldState: ${event.oldState}, newState: ${event.newState}`,
  );

  // Call event.preventDefault() to prevent a dialog opening
  /*
    if (shouldCancel()) {
        event.preventDefault();
    }
  */
});
```

#### Result

Try out the example below.
Note that both `Confirm` and `Close` buttons result in the [close](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/close_event) event being fired, and that the result should reflect the selected dialog option.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement)

## See also

- HTML [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) element
