---
title: MDN — User input methods and controls
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/User_input_methods
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d33cf5f12f1ae159a10a0c38a1125c991f4d493d6d9bfc9e48546a13033683ae
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1891
---

# MDN — User input methods and controls

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Media query fundamentals](Learn_web_development-Core-CSS_layout-Media_queries--e5ae2dec11.md) · [Client-side form validation](Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) · [How to build custom form controls](Learn_web_development-Extensions-Forms-How_to_build_custom_form_c--a240e4c175.md) · [Sending form data](Learn_web_development-Extensions-Forms-Sending_and_retrieving_for--f8e2ab5b61.md) · [Sending forms through JavaScript](Learn_web_development-Extensions-Forms-Sending_forms_through_Java--5a18be903d.md) · [Styling web forms](Learn_web_development-Extensions-Forms-Styling_web_forms--8ecc4ebd0f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/User_input_methods) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/forms/user_input_methods/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/extensions/forms/user_input_methods/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

Web forms require user input. When designing web forms, or really any web content, it's important to consider how users interact with their devices and browsers. Web user input goes beyond simple mouse and keyboard: think of touchscreens for example.

In this article, we take a look at the different ways users interact with forms and other web content and provide recommendations for managing user input, real-world examples, and links to further information.

As you develop more complex and interactive forms or other UI features, there are many HTML elements and JavaScript APIs you may want to investigate. For example, you may want to create custom form controls that require non-semantic elements to be content editable. You might want to support touch events, determine or control the screen's orientation, make a form take up the full screen, or enable drag and drop features. This guide introduces all these features, and directs you to more information on each topic.

To provide a good experience to the greatest number of users, you need to support multiple input methods, including mouse, keyboard, finger touch, and so on. Available input mechanisms depend on the capabilities of the device running the application.

You should always be mindful of keyboard accessibility — many web users only use the keyboard to navigate websites and apps, and locking them out of your functionality is a bad idea.

## Topics covered

- To support touch screen displays, [touch events](../web-api/Web-API-Touch_events--71ec322369.md) interpret finger activity on touch-based user interfaces from mobile devices, to refrigerator panels, to museum kiosk displays.
- The [Fullscreen API](../web-api/Web-API-Fullscreen_API--d7f5a06dc0.md) allows you to display your content in fullscreen mode, which is needed if your form is being served on a refrigerator or museum kiosk.
- When you need to create a custom form control, like a rich-text editor, the [`contentEditable`](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) attribute enables creating editable controls from normally non-editable HTML elements.
- The [Drag and Drop API](../web-api/Web-API-HTML_Drag_and_Drop_API--71be6696d2.md) allows users to drag elements around a page and drop them in different locations. This can help improve the user experience when it comes to selecting files for upload or reordering content modules within a page.
- When screen orientation matters for your layout, you can use [CSS media queries](../web-css/Web-CSS-Reference-At-rules--media-orientation--ef8f98c5d3.md) to style your forms based on the browser orientation, or even use the [Screen Orientation API](../web-api/Web-API-CSS_Object_Model-Managing_screen_orientation--a7f0cdb9f0.md) to read the screen orientation state and perform other actions.

The following sections provide a set of recommendations and best practices for enabling the widest possible set of users to use your websites and applications.

## Supporting common input mechanisms

### Keyboard

Most users will use a keyboard to enter data into your form controls. Some will also use the keyboard to navigate to those form controls. To be accessible, and for better user experience, it's important to properly [label all form controls](Learn_web_development-Extensions-Forms-Your_first_form--9e46b7c0ea.md). When each form control has a correctly associated [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md), your form will be fully accessible to all, most notably anyone navigating your form with a keyboard, a screen reader, and possibly no screen at all.

If you want to add additional keyboard support, such as validating a form control when a specific key is hit, you can use event listeners to capture and react to keyboard events. For example, if you want to add controls when any key gets pressed, you need to add an event listener on the window object:

```js
window.addEventListener("keydown", handleKeyDown);
window.addEventListener("keyup", handleKeyUp);
```

`handleKeyDown` and `handleKeyUp` are functions defining the control logic to be executed when the `keydown` and `keyup` events are fired.

> [!NOTE]
> See the [DOM events](../web-api/Web-API-Document_Object_Model-Events--0f770d0111.md) guide and the [KeyboardEvent](../web-api/Web-API-KeyboardEvent--9dc542522d.md) reference to find out more about keyboard events.

### Mouse

You can also capture mouse and other pointer events. The events occurring when the user interacts with a pointing device such as a mouse are represented by the [MouseEvent](../web-api/Web-API-MouseEvent--5b838f2f0a.md) DOM Interface. Common mouse events include [`click`](../web-api/Web-API-Element-click_event--d744aafd10.md), [`dblclick`](https://developer.mozilla.org/en-US/docs/Web/API/Element/dblclick_event), [`mouseup`](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseup_event), and [`mousedown`](../web-api/Web-API-Element-mousedown_event--83f9e3e2e2.md). The list of all events using the Mouse Event Interface is provided in the [DOM events](../web-api/Web-API-Document_Object_Model-Events--0f770d0111.md) guide.

When the input device is a mouse, you can also control user input through the Pointer Lock API and implement Drag & Drop (see below). You can also [use CSS to test for pointer device](Learn_web_development-Core-CSS_layout-Media_queries--e5ae2dec11.md) support.

### Finger touch

To provide additional support for touchscreen devices, it's a good practice to take into consideration the different capabilities in terms of screen resolution and user input. [Touch events](../web-api/Web-API-Touch_events--71ec322369.md) can help you implement interactive elements and common interaction gestures on touchscreen devices.

If you want to use touch events, you need to add event listeners and specify handler functions, which will be called when the event gets fired:

```js
element.addEventListener("touchstart", handleStart);
element.addEventListener("touchcancel", handleCancel);
element.addEventListener("touchend", handleEnd);
element.addEventListener("touchmove", handleMove);
```

where `element` is the DOM element you want to register the touch events on.

> [!NOTE]
> For further information about what you can do with touch events, please read our [touch events guide](../web-api/Web-API-Touch_events--71ec322369.md).

### Pointer Events

Mice aren't the only pointing devices. Your user's devices may incorporate multiple forms of input, like mouse, finger touch, and pen input. Each of these pointers has a different size. The [Pointer Events API](../web-api/Web-API-Pointer_events--0fa76f2be1.md) may come in handy if you need to manage events across devices by normalizing the handling of each one. A pointer can be any point of contact on the screen made by a mouse cursor, pen, touch (including multi-touch), or other pointing input device.

The events for handling generic pointer input look a lot like those for mouse: `pointerdown`, `pointermove`, `pointerup`, `pointerover`, `pointerout`, etc. The [`PointerEvent` interface](../web-api/Web-API-PointerEvent--df12ce172a.md) provides all the details you may want to capture about the pointer device, including its size, pressure, and angle.

## Implement controls

### Screen Orientation

If you need slightly different layouts depending on whether the user is in portrait or landscape mode, you can use [CSS media queries](Learn_web_development-Core-CSS_layout-Media_queries--e5ae2dec11.md) to define CSS for different layouts or form control widths based on the size or orientation of the screen when [styling web forms](Learn_web_development-Extensions-Forms-Styling_web_forms--8ecc4ebd0f.md).

When screen orientation matters for your form, you can read the screen orientation state, be informed when this state changes, and able to lock the screen orientation to a specific state (usually portrait or landscape) through the [Screen Orientation API](../web-api/Web-API-CSS_Object_Model-Managing_screen_orientation--a7f0cdb9f0.md).

- Orientation data can be retrieved through [screenOrientation.type](https://developer.mozilla.org/en-US/docs/Web/API/screenOrientation/type) or with CSS through the [`orientation`](../web-css/Web-CSS-Reference-At-rules--media-orientation--ef8f98c5d3.md) media feature.
- When the screen orientation changes, the [change](https://developer.mozilla.org/en-US/docs/Web/API/ScreenOrientation/change_event) event is fired on the screen object.
- Locking the screen orientation is made possible by invoking the [ScreenOrientation.lock()](../web-api/Web-API-ScreenOrientation-lock--5fce3c1bec.md) method.
- The [ScreenOrientation.unlock()](https://developer.mozilla.org/en-US/docs/Web/API/ScreenOrientation/unlock) method removes all the previous screen locks that have been set.

> [!NOTE]
> More information about the Screen Orientation API can be found in [Managing screen orientation](../web-api/Web-API-CSS_Object_Model-Managing_screen_orientation--a7f0cdb9f0.md).

### Fullscreen

If you need to present your form in fullscreen mode, such as when your form is displayed on a museum kiosk, toll booth, or really any publicly displayed user interface, it is possible to do so by calling [Element.requestFullscreen()](../web-api/Web-API-Element-requestFullscreen--3504e4d927.md) on that element:

```js
const elem = document.getElementById("myForm");
if (elem.requestFullscreen) {
  elem.requestFullscreen();
}
```

> [!NOTE]
> To find out more about adding fullscreen functionality to your application, read our documentation about [using fullscreen mode](../web-api/Web-API-Fullscreen_API--d7f5a06dc0.md).

### Drag & Drop

A common user interaction is the physical dragging of elements to be dropped elsewhere on the screen. Drag and drop can help improve the user experience when it comes to selecting files for upload or reordering content modules within a page. There's an API for that!

The [Drag & Drop](../web-api/Web-API-HTML_Drag_and_Drop_API--71be6696d2.md) API enables users to click and hold the mouse button down over an element, drag it to another location, and release the mouse button to drop the element there.

Here is an example that allows a section of content to be dragged.

```html
<div draggable="true">This text <strong>may</strong> be dragged.</div>
```

```js
document.querySelector("div").addEventListener("dragstart", (event) => {
  event.dataTransfer.setData("text/plain", "This text may be dragged.");
});
```

in which we:

- Set the [`draggable`](../web-html/Web-HTML-Reference-Global_attributes-draggable--3a9c3fe2f7.md) attribute to `true` on the element that you wish to make draggable.
- Add a listener for the [`dragstart`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/dragstart_event) event and set the drag data within this listener.

> [!NOTE]
> You can find more information in the [MDN Drag & Drop documentation](../web-api/Web-API-HTML_Drag_and_Drop_API--71be6696d2.md).

### contentEditable

Generally, you should use a [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) or an appropriate [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) type within a [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) to collect data from users, along with a descriptive [label](../web-html/Web-HTML-Reference-Elements-label--70bed8b2b6.md). But these elements may not meet your needs. For example, rich text editors capture italic, bold, and normal text, but no native form control captures rich text. This use case requires you to create a custom control that is stylable _and_ editable. There's an attribute for that!

Any DOM element can be made directly editable using the [`contenteditable`](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) attribute.

```css hidden
div {
  width: 300px;
  height: 130px;
  border: 1px solid gray;
}
```

```html
<div contenteditable="true">This text can be edited by the user.</div>
```

The `contenteditable` attribute automatically adds the element to the document's default tabbing order, meaning the [`tabindex`](../web-html/Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md) attribute does not need to be added. However, when using non-semantic elements for data entry when [creating your own form controls](Learn_web_development-Extensions-Forms-How_to_build_custom_form_c--a240e4c175.md), you will need to add JavaScript and [ARIA](../web-accessibility/Web-Accessibility-ARIA--70c33c22de.md) to retrofit the element with form control functionality for everything else.

To provide a good user experience, any custom form control you create must be accessible and function like native form controls:

- The element's [`role`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md), [label](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-labelledby--cc13d9396c.md), and [description](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-describedby--20de86174b.md) need to be added with ARIA.
- All user input methods needs to be supported, including [keyboard](#keyboard), [mouse](#mouse), [touch](#finger_touch), and [pointer](#pointer_events) events, all described above.
- JavaScript is required to handle functionality such as [validation](Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md), [submission](Learn_web_development-Extensions-Forms-Sending_and_retrieving_for--f8e2ab5b61.md), and [saving](Learn_web_development-Extensions-Forms-Sending_forms_through_Java--5a18be903d.md) of user-updated content.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/User_input_methods)

> [!NOTE]
> Examples and other resources can be found in the [Content Editable guide](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md).

## Tutorials

- [Touch events Guide](../web-api/Web-API-Touch_events--71ec322369.md)
- [Managing screen orientation](../web-api/Web-API-CSS_Object_Model-Managing_screen_orientation--a7f0cdb9f0.md)
- [Using fullscreen mode](../web-api/Web-API-Fullscreen_API--d7f5a06dc0.md)
- [Drag Operations Guide](../web-api/Web-API-HTML_Drag_and_Drop_API-Drag_operations--fff4e2a15f.md)
- [Form validation](Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md)
- [Sending forms through JavaScript](Learn_web_development-Extensions-Forms-Sending_forms_through_Java--5a18be903d.md)

## Reference

- [MouseEvent](../web-api/Web-API-MouseEvent--5b838f2f0a.md) interface
- [KeyboardEvent](../web-api/Web-API-KeyboardEvent--9dc542522d.md) interface
- [Touch events](../web-api/Web-API-Touch_events--71ec322369.md) API
- [Pointer Lock](../web-api/Web-API-Pointer_Lock_API--79ab3e5907.md) API
- [Screen Orientation](../web-api/Web-API-CSS_Object_Model-Managing_screen_orientation--a7f0cdb9f0.md) API
- [Fullscreen](../web-api/Web-API-Fullscreen_API--d7f5a06dc0.md) API
- [Drag & Drop](../web-api/Web-API-HTML_Drag_and_Drop_API--71be6696d2.md) API
- HTML [`contenteditable`](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) attribute
