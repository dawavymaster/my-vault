---
title: MDN — SVGSVGElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 45f4395020469c11f988d9d9bde02f2276ffc92bd8ba9b43fd49124f709ec3f4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1774
---

# MDN — SVGSVGElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) · [DOMPoint](Web-API-DOMPoint--d32220380e.md) · [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md) · [Navigator: onLine property](Web-API-Navigator-onLine--f81220a58e.md) · [NodeList](Web-API-NodeList--2c2c092e66.md) · [SVGAngle](Web-API-SVGAngle--ab90b157ba.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgsvgelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgsvgelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SVGSVGElement`

## Reference text

The **`SVGSVGElement`** interface provides access to the properties of [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) elements, as well as methods to manipulate them. This interface contains also various miscellaneous commonly-used utility methods, such as matrix operations and the ability to control the time of redraw on visual rendering devices.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement)

## Instance properties

_This interface also inherits properties from its parent, [SVGGraphicsElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGGraphicsElement)._

- [SVGSVGElement.x](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/x) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [x](../web-svg/Web-SVG-Reference-Attribute-x--a348685381.md) attribute of the given [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) element.
- [SVGSVGElement.y](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/y) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [y](../web-svg/Web-SVG-Reference-Attribute-y--3af3269b37.md) attribute of the given [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) element.
- [SVGSVGElement.width](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/width) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [width](../web-svg/Web-SVG-Reference-Attribute-width--839b83089b.md) attribute of the given [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) element.
- [SVGSVGElement.height](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/height) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [height](../web-svg/Web-SVG-Reference-Attribute-height--6ea23a439b.md) attribute of the given [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) element.
- [SVGSVGElement.viewBox](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/viewBox) *[read-only]*
  - : An [SVGAnimatedRect](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedRect) corresponding to the [viewBox](../web-svg/Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) attribute of the given [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) element.
- [SVGSVGElement.preserveAspectRatio](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/preserveAspectRatio) *[read-only]*
  - : An [SVGAnimatedPreserveAspectRatio](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedPreserveAspectRatio) corresponding to the [preserveAspectRatio](../web-svg/Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md) attribute of the given [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) element.
- [SVGSVGElement.pixelUnitToMillimeterX](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/pixelUnitToMillimeterX) *[read-only]* *[deprecated]*
  - : A float representing the size of the pixel unit (as defined by CSS2) along the x-axis of the viewport, which represents a unit somewhere in the range of 70dpi to 120dpi, and, on systems that support this, might actually match the characteristics of the target medium. On systems where it is impossible to know the size of a pixel, a suitable default pixel size is provided.
- [SVGSVGElement.pixelUnitToMillimeterY](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/pixelUnitToMillimeterY) *[read-only]* *[deprecated]*
  - : A float representing the size of a pixel unit along the y-axis of the viewport.
- [SVGSVGElement.screenPixelToMillimeterX](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/screenPixelToMillimeterX) *[read-only]* *[deprecated]*
  - : User interface (UI) events in DOM Level 2 indicate the screen positions at which the given UI event occurred. When the browser actually knows the physical size of a "screen unit", this float attribute will express that information; otherwise, user agents will provide a suitable default value (such as `.28mm`).
- [SVGSVGElement.screenPixelToMillimeterY](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/screenPixelToMillimeterY) *[read-only]* *[deprecated]*
  - : Corresponding size of a screen pixel along the y-axis of the viewport.
- [SVGSVGElement.useCurrentView](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/useCurrentView) *[read-only]* *[deprecated]* [Upstream template: Non-standard_Inline]
  - : The initial view (i.e., before magnification and panning) of the current innermost SVG document fragment can be either the "standard" view, i.e., based on attributes on the [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) element such as [viewBox](../web-svg/Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) or on a "custom" view (i.e., a hyperlink into a particular [view](../web-svg/Web-SVG-Reference-Element-view--f948f2ea23.md) or other element). If the initial view is the "standard" view, then this attribute is `false`. If the initial view is a "custom" view, then this attribute is `true`.
- [SVGSVGElement.currentView](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/currentView) *[read-only]* *[deprecated]* [Upstream template: Non-standard_Inline]
  - : An [SVGViewSpec](https://developer.mozilla.org/en-US/docs/Web/API/SVGViewSpec) defining the initial view (i.e., before magnification and panning) of the current innermost SVG document fragment. The meaning depends on the situation: If the initial view was a "standard" view, then:
    - the values for `viewBox`, `preserveAspectRatio`, and `zoomAndPan` within `currentView` will match the values for the corresponding DOM attributes that are on `SVGSVGElement` directly
    - the value for `transform` within `currentView` will be `null`

    If the initial view was a link into a [view](../web-svg/Web-SVG-Reference-Element-view--f948f2ea23.md) element, then:
    - the values for `viewBox`, `preserveAspectRatio`, and `zoomAndPan` within `currentView` will correspond to the corresponding attributes for the given [view](../web-svg/Web-SVG-Reference-Element-view--f948f2ea23.md) element
    - the value for `transform` within `currentView` will be `null`

    If the initial view was a link into another element (i.e., other than a [view](../web-svg/Web-SVG-Reference-Element-view--f948f2ea23.md)), then:
    - the values for `viewBox`, `preserveAspectRatio`, and `zoomAndPan` within `currentView` will match the values for the corresponding DOM attributes that are on `SVGSVGElement` directly for the closest ancestor [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) element
    - the values for `transform` within `currentView` will be `null`

    If the initial view was a link into the SVG document fragment using an SVG view specification fragment identifier (i.e., `#svgView(…)`), then:
    - the values for `viewBox`, `preserveAspectRatio`, `zoomAndPan`, and `transform` within `currentView` will correspond to the values from the SVG view specification fragment identifier

- [SVGSVGElement.currentScale](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/currentScale)
  - : On an outermost [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) element, this float attribute indicates the current scale factor relative to the initial view to take into account user magnification and panning operations. DOM attributes `currentScale` and `currentTranslate` are equivalent to the 2×3 matrix `[a b c d e f] = [currentScale 0 0 currentScale currentTranslate.x currentTranslate.y]`. If "magnification" is enabled (i.e., `zoomAndPan="magnify"`), then the effect is as if an extra transformation were placed at the outermost level on the SVG document fragment (i.e., outside the outermost [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) element).
- [SVGSVGElement.currentTranslate](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/currentTranslate) *[read-only]*
  - : A [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md) representing the translation factor that takes into account user "magnification" corresponding to an outermost [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) element. The behavior is undefined for `<svg>` elements that are not at the outermost level.

## Instance methods

_This interface also inherits methods from its parent, [SVGGraphicsElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGGraphicsElement)._

- [SVGSVGElement.suspendRedraw()](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/suspendRedraw) *[deprecated]*
  - : Takes a time-out value which indicates that redraw shall not occur until:

    the corresponding `unsuspendRedraw()` call has been made, an `unsuspendRedrawAll()` call has been made, or its timer has timed out.

    In environments that do not support interactivity (e.g., print media), then redraw shall not be suspended. Calls to `suspendRedraw()` and `unsuspendRedraw()` should, but need not be, made in balanced pairs.

    To suspend redraw actions as a collection of SVG DOM changes occur, precede the changes to the SVG DOM with a method call similar to:

    ```js
    const suspendHandleID = suspendRedraw(maxWaitMilliseconds);
    ```

    and follow the changes with a method call similar to:

    ```js
    unsuspendRedraw(suspendHandleID);
    ```

    Note that multiple `suspendRedraw()` calls can be used at once, and that each such method call is treated independently of the other `suspendRedraw()` method calls.

- [SVGSVGElement.unsuspendRedraw()](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/unsuspendRedraw) *[deprecated]*
  - : Cancels a specified `suspendRedraw()` by providing a unique suspend handle ID that was returned by a previous `suspendRedraw()` call.
- [SVGSVGElement.unsuspendRedrawAll()](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/unsuspendRedrawAll) *[deprecated]*
  - : Cancels all currently active `suspendRedraw()` method calls. This method is most useful at the very end of a set of SVG DOM calls to ensure that all pending `suspendRedraw()` method calls have been canceled.
- [SVGSVGElement.forceRedraw()](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/forceRedraw) *[deprecated]*
  - : In rendering environments supporting interactivity, forces the user agent to immediately redraw all regions of the viewport that require updating.
- [SVGSVGElement.pauseAnimations()](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/pauseAnimations)
  - : Suspends (i.e., pauses) all currently running animations that are defined within the SVG document fragment corresponding to this [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) element, causing the animation clock corresponding to this document fragment to stand still until it is unpaused.
- [SVGSVGElement.unpauseAnimations()](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/unpauseAnimations)
  - : Resumes (i.e., unpauses) currently running animations that are defined within the SVG document fragment, causing the animation clock to continue from the time at which it was suspended.
- [SVGSVGElement.animationsPaused()](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/animationsPaused)
  - : Returns `true` if this SVG document fragment is in a paused state.
- [SVGSVGElement.getCurrentTime()](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/getCurrentTime)
  - : Returns the current time in seconds relative to the start time for the current SVG document fragment. If `getCurrentTime()` is called before the document timeline has begun (for example, by script running in a [script](../web-svg/Web-SVG-Reference-Element-script--eeef1447ab.md) element before the document's `SVGLoad` event is dispatched), then `0` is returned.
- [SVGSVGElement.setCurrentTime()](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/setCurrentTime)
  - : Adjusts the clock for this SVG document fragment, establishing a new current time. If `setCurrentTime()` is called before the document timeline has begun (for example, by script running in a [script](../web-svg/Web-SVG-Reference-Element-script--eeef1447ab.md) element before the document's `SVGLoad` event is dispatched), then the value of seconds in the last invocation of the method gives the time that the document will seek to once the document timeline has begun.
- [SVGSVGElement.getIntersectionList()](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/getIntersectionList)
  - : Returns a [NodeList](Web-API-NodeList--2c2c092e66.md) of graphics elements whose rendered content intersects the supplied rectangle. Each candidate graphics element is to be considered a match only if the same graphics element can be a target of pointer events as defined in [pointer-events](../web-svg/Web-SVG-Reference-Attribute-pointer-events--b0bac7181a.md) processing.
- [SVGSVGElement.getEnclosureList()](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/getEnclosureList)
  - : Returns a [NodeList](Web-API-NodeList--2c2c092e66.md) of graphics elements whose rendered content is entirely contained within the supplied rectangle. Each candidate graphics element is to be considered a match only if the same graphics element can be a target of pointer events as defined in [pointer-events](../web-svg/Web-SVG-Reference-Attribute-pointer-events--b0bac7181a.md) processing.
- [SVGSVGElement.checkIntersection()](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/checkIntersection)
  - : Returns `true` if the rendered content of the given element intersects the supplied rectangle. Each candidate graphics element is to be considered a match only if the same graphics element can be a target of pointer events as defined in [pointer-events](../web-svg/Web-SVG-Reference-Attribute-pointer-events--b0bac7181a.md) processing.
- [SVGSVGElement.checkEnclosure()](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/checkEnclosure)
  - : Returns `true` if the rendered content of the given element is entirely contained within the supplied rectangle. Each candidate graphics element is to be considered a match only if the same graphics element can be a target of pointer events as defined in [pointer-events](../web-svg/Web-SVG-Reference-Attribute-pointer-events--b0bac7181a.md) processing.
- [SVGSVGElement.deselectAll()](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/deselectAll)
  - : Unselects any selected objects, including any selections of text strings and type-in bars.
- [SVGSVGElement.createSVGNumber()](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/createSVGNumber)
  - : Creates an [SVGNumber](https://developer.mozilla.org/en-US/docs/Web/API/SVGNumber) object outside of any document trees. The object is initialized to `0`.
- [SVGSVGElement.createSVGLength()](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/createSVGLength)
  - : Creates an [SVGLength](Web-API-SVGLength--2a10c9d440.md) object outside of any document trees. The object is initialized to `0` user units.
- [SVGSVGElement.createSVGAngle()](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/createSVGAngle)
  - : Creates an [SVGAngle](Web-API-SVGAngle--ab90b157ba.md) object outside of any document trees. The object is initialized to a value of `0` degrees (unitless).
- [SVGSVGElement.createSVGPoint()](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/createSVGPoint)
  - : Creates a [DOMPoint](Web-API-DOMPoint--d32220380e.md) object outside of any document trees. The object is initialized to the point `(0,0)` in the user coordinate system.
- [SVGSVGElement.createSVGMatrix()](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/createSVGMatrix)
  - : Creates a [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) object outside of any document trees. The object is initialized to the identity matrix.
- [SVGSVGElement.createSVGRect()](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/createSVGRect)
  - : Creates an [SVGRect](Web-API-SVGRect--859a360f57.md) object outside of any document trees. The object is initialized such that all values are set to `0` user units.
- [SVGSVGElement.createSVGTransform()](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/createSVGTransform)
  - : Creates an [SVGTransform](Web-API-SVGTransform--7494702328.md) object outside of any document trees. The object is initialized to an identity matrix transform (`SVG_TRANSFORM_MATRIX`).
- [SVGSVGElement.createSVGTransformFromMatrix()](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/createSVGTransformFromMatrix)
  - : Creates an [SVGTransform](Web-API-SVGTransform--7494702328.md) object outside of any document trees. The object is initialized to the given matrix transform (i.e., `SVG_TRANSFORM_MATRIX`). The values from the parameter matrix are copied, the matrix parameter is not adopted as `SVGTransform::matrix`.
- [SVGSVGElement.getElementById()](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement/getElementById)
  - : Searches this SVG document fragment (i.e., the search is restricted to a subset of the document tree) for an Element whose `id` is given by `elementId`. If an Element is found, that Element is returned. If no such element exists, returns `null`. Behavior is not defined if more than one element has this id.

## Event handlers

The following [Window](Web-API-Window--0813be973f.md) `onXYZ` event handler properties are also available as aliases targeting the `window` object. However, it is advised to listen to them on the `window` object directly rather than on `SVGSVGElement`.

> [!NOTE]
> Using `addEventListener()` on `SVGSVGElement` will not work for the `onXYZ` event handlers listed below. Listen to the events on the [window](Web-API-Window--0813be973f.md) object instead.

- [SVGSVGElement.onafterprint](https://developer.mozilla.org/en-US/docs/Web/API/window/afterprint_event)
  - : Fired after the associated document has started printing or the print preview has been closed.
- [SVGSVGElement.onbeforeprint](https://developer.mozilla.org/en-US/docs/Web/API/window/beforeprint_event)
  - : Fired when the associated document is about to be printed or previewed for printing.
- [SVGSVGElement.onbeforeunload](Web-API-Window-beforeunload_event--10b47428bf.md)
  - : Fired when the window, the document and its resources are about to be unloaded.
- [SVGSVGElement.ongamepadconnected](https://developer.mozilla.org/en-US/docs/Web/API/window/gamepadconnected_event)
  - : Fired when the browser detects that a gamepad has been connected or the first time a button/axis of the gamepad is used.
- [SVGSVGElement.ongamepaddisconnected](https://developer.mozilla.org/en-US/docs/Web/API/window/gamepaddisconnected_event)
  - : Fired when the browser detects that a gamepad has been disconnected.
- [SVGSVGElement.onhashchange](https://developer.mozilla.org/en-US/docs/Web/API/window/hashchange_event)
  - : Fired when the fragment identifier of the URL has changed (the part of the URL beginning with and following the `#` symbol).
- [SVGSVGElement.onlanguagechange](https://developer.mozilla.org/en-US/docs/Web/API/window/languagechange_event)
  - : Fired when the user's preferred language changes.
- [SVGSVGElement.onmessage](https://developer.mozilla.org/en-US/docs/Web/API/window/message_event)
  - : Fired when the window receives a message, for example from a call to [`Window.postMessage()`](Web-API-Window-postMessage--9e3b12bb0e.md) from another browsing context.
- [SVGSVGElement.onmessageerror](https://developer.mozilla.org/en-US/docs/Web/API/window/messageerror_event)
  - : Fired when the window receives a message that can't be deserialized.
- [SVGSVGElement.onoffline](https://developer.mozilla.org/en-US/docs/Web/API/window/offline_event)
  - : Fired when the browser has lost access to the network and the value of [Navigator.onLine](Web-API-Navigator-onLine--f81220a58e.md) switches to `false`.
- [SVGSVGElement.ononline](https://developer.mozilla.org/en-US/docs/Web/API/window/online_event)
  - : Fired when the browser has gained access to the network and the value of [Navigator.onLine](Web-API-Navigator-onLine--f81220a58e.md) switches to `true`.
- [SVGSVGElement.onpagehide](Web-API-Window-pagehide_event--1f4c21f66a.md)
  - : Fired when the browser hides the current page in the process of presenting a different page from the session's history.
- [SVGSVGElement.onpageshow](Web-API-Window-pageshow_event--99eb0c8d97.md)
  - : Fired when the browser displays the window's document due to navigation.
- [SVGSVGElement.onpopstate](Web-API-Window-popstate_event--bf56a5c094.md)
  - : Fired when the active history entry changes while the user navigates the session history.
- [SVGSVGElement.onrejectionhandled](Web-API-Window-rejectionhandled_event--fa40acfe81.md)
  - : Fired whenever a JavaScript [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) is rejected and the rejection has been handled.
- [SVGSVGElement.onstorage](Web-API-Window-storage_event--fba021f5d4.md)
  - : Fired when a storage area (`localStorage`) has been modified in the context of another document.
- [SVGSVGElement.onunhandledrejection](Web-API-Window-unhandledrejection_event--c6344442b7.md)
  - : Fired whenever a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) is rejected but the rejection was not handled.
- [SVGSVGElement.onunload](Web-API-Window-unload_event--c3a1465529.md)
  - : Fired when the document is being unloaded.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGSVGElement)

## See also

- [circle](../web-svg/Web-SVG-Reference-Element-circle--f7e216ea62.md)
