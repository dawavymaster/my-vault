---
title: MDN — User activation
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/User_activation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 99d7d73aeba92fa5a8983f37b92462d502a152a149bc00af864f7eb15713ffd2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 557
---

# MDN — User activation

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioContext](../web-api/Web-API-AudioContext--93abcf6983.md) · [Clients: openWindow() method](../web-api/Web-API-Clients-openWindow--d44e79efe9.md) · [Clipboard: clipboardchange event](../web-api/Web-API-Clipboard-clipboardchange_event--7fde174ea8.md) · [Clipboard: read() method](../web-api/Web-API-Clipboard-read--ccc6b05809.md) · [Clipboard: readText() method](../web-api/Web-API-Clipboard-readText--9610ab128f.md) · [Clipboard: write() method](../web-api/Web-API-Clipboard-write--e170f25d91.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/User_activation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/defenses/user_activation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/security/defenses/user_activation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

To ensure applications are unable to abuse APIs that can create a bad user experience when the behavior is not desired, some APIs can only be used when the user is in an "active interaction" state, meaning the user is currently interacting with the web page, or has interacted with the page at least once.
Browsers limit access to sensitive APIs like popups, fullscreen, or vibration APIs to active user interactions to prevent malicious scripts from abusing these features.
This page lists web platform features available only after user activation.

A user activation either implies that the user is currently interacting with the page, or has completed an interaction since page load.
Typically, this is a click on a button or some other interaction with the UI.

More precisely, an _activation triggering input event_ is an event which:

- has the [`isTrusted`](https://developer.mozilla.org/en-US/docs/Web/API/Event/isTrusted) attribute set to `true`, and
- is one of the following types:
  - [`keydown`](../web-api/Web-API-Element-keydown_event--7523c4fd47.md) (except for the <kbd>Esc</kbd> key, browser-reserved shortcuts, and certain keys that do not produce user activation, which vary by keyboard, such as <kbd>Caps Lock</kbd>, <kbd>Num Lock</kbd>, and <kbd>Print Screen</kbd>. The behavior may vary by browser.)

  - [`mousedown`](../web-api/Web-API-Element-mousedown_event--83f9e3e2e2.md)
  - [`pointerdown`](../web-api/Web-API-Element-pointerdown_event--c56a6068bc.md) (if `pointerType` is "mouse")
  - [`pointerup`](https://developer.mozilla.org/en-US/docs/Web/API/Element/pointerup_event) (if `pointerType` is not "mouse")
  - [`touchend`](https://developer.mozilla.org/en-US/docs/Web/API/Element/touchend_event)

If an activation has been triggered, the user agent differentiates between two types of user activation window states: sticky and transient.

## Comparison between transient and sticky activation

The difference between transient and sticky activation is that transient activation only lasts for a short while, and may in some cases be consumed (deactivated) when a protected feature is used, while sticky activation persists until the end of the session.

Gating features on transient activation ensures that they are only available if directly triggered by a user.
Sticky activation, by contrast, is primarily used to restrict features that should not automatically trigger on page load, such as popups.

## Transient activation

[Transient activation](https://developer.mozilla.org/en-US/docs/Glossary/Transient%20activation) is a window state that indicates a user has recently pressed a button or performed some other user interaction.
Transient activation expires after a timeout (if not renewed by further interaction) and may also be consumed by some APIs (like [Window.open()](../web-api/Web-API-Window-open--d2ca9b46c1.md)).

APIs that require transient activation (list is not exhaustive):

- [Clients.openWindow()](../web-api/Web-API-Clients-openWindow--d44e79efe9.md)
- [Clipboard.read()](../web-api/Web-API-Clipboard-read--ccc6b05809.md)
- [Clipboard.readText()](../web-api/Web-API-Clipboard-readText--9610ab128f.md)
- [Clipboard.write()](../web-api/Web-API-Clipboard-write--e170f25d91.md)
- [Clipboard.writeText()](https://developer.mozilla.org/en-US/docs/Web/API/Clipboard/writeText)
- [ContactsManager.select()](../web-api/Web-API-ContactsManager-select--921dd3bb24.md)
- [Document.requestStorageAccess()](../web-api/Web-API-Document-requestStorageAccess--6d3e6d7b2d.md)
- [DocumentPictureInPicture.requestWindow()](../web-api/Web-API-DocumentPictureInPicture-requestWindow--3488034885.md)
- [Element.requestFullScreen()](../web-api/Web-API-Element-requestFullscreen--3504e4d927.md)
- [Element.requestPointerLock()](../web-api/Web-API-Element-requestPointerLock--eb39ecafa2.md)
- [EyeDropper.open()](../web-api/Web-API-EyeDropper-open--de0d864d71.md)
- [HID.requestDevice()](../web-api/Web-API-HID-requestDevice--535ed629a9.md)
- [HTMLInputElement.showPicker()](../web-api/Web-API-HTMLInputElement-showPicker--c00152fc72.md)
- [HTMLSelectElement.showPicker()](../web-api/Web-API-HTMLSelectElement-showPicker--3c520de46a.md)
- [HTMLVideoElement.requestPictureInPicture()](../web-api/Web-API-HTMLVideoElement-requestPictureInPicture--d0856d6b85.md)
- [IdleDetector.requestPermission()](https://developer.mozilla.org/en-US/docs/Web/API/IdleDetector/requestPermission_static)
- [Keyboard.lock()](../web-api/Web-API-Keyboard-lock--35191a452c.md)
- [LanguageModel.create()](../web-api/Web-API-LanguageModel-create_static--bb7f346fde.md)
- [MediaDevices.getDisplayMedia()](../web-api/Web-API-MediaDevices-getDisplayMedia--a364fca208.md)
- `MediaDevices.getViewportMedia()`
- [MediaDevices.selectAudioOutput()](../web-api/Web-API-MediaDevices-selectAudioOutput--15fb9a7ca2.md)
- `MediaStreamTrack.sendCaptureAction()`
- [Navigator.share()](../web-api/Web-API-Navigator-share--613cd9b4ac.md)
- [PaymentRequest.show()](../web-api/Web-API-PaymentRequest-show--10288ff0d5.md)
- [PresentationRequest.start()](https://developer.mozilla.org/en-US/docs/Web/API/PresentationRequest/start)
- [RemotePlayback.prompt()](../web-api/Web-API-RemotePlayback-prompt--096115b0fe.md)
- [Serial.requestPort()](../web-api/Web-API-Serial-requestPort--f82969eee9.md)
- [USB.requestDevice()](../web-api/Web-API-USB-requestDevice--cc962cd475.md)
- [Window.getScreenDetails()](../web-api/Web-API-Window-getScreenDetails--7beb471ca5.md)
- [Window.open()](../web-api/Web-API-Window-open--d2ca9b46c1.md)
- [Window.queryLocalFonts()](../web-api/Web-API-Window-queryLocalFonts--87f939c3d2.md)
- [Window.showDirectoryPicker()](../web-api/Web-API-Window-showDirectoryPicker--9cd5438ce0.md)
- [Window.showOpenFilePicker()](../web-api/Web-API-Window-showOpenFilePicker--aee5f28d69.md)
- [Window.showSaveFilePicker()](../web-api/Web-API-Window-showSaveFilePicker--13d41b3719.md)
- [WindowClient.focus()](https://developer.mozilla.org/en-US/docs/Web/API/WindowClient/focus)
- [XRSystem.requestSession()](../web-api/Web-API-XRSystem-requestSession--c25747df65.md)

## Sticky activation

[Sticky activation](https://developer.mozilla.org/en-US/docs/Glossary/Sticky%20activation) is a window state that indicates a user has at some time in the session pressed a button, used a menu, or performed some other user interaction.
It is not reset after it has been set initially (unlike transient activation).

APIs that require sticky activation (not exhaustive):

- [beforeunload](../web-api/Web-API-Window-beforeunload_event--10b47428bf.md) event
- [Navigator.vibrate()](../web-api/Web-API-Navigator-vibrate--4b7230260b.md)
- [VirtualKeyboard.show()](../web-api/Web-API-VirtualKeyboard-show--926f203f76.md)
- Autoplay of [Media and Web Audio APIs](../web-media/Web-Media-Guides-Autoplay--d16546448c.md) (in particular for [`AudioContexts`](../web-api/Web-API-AudioContext--93abcf6983.md)).
- [clipboardchange](../web-api/Web-API-Clipboard-clipboardchange_event--7fde174ea8.md) events (these can also be enabled by the user granting the `clipboard-read` permission).

## UserActivation API

To programmatically determine if a window has either sticky or transient user activation, the [UserActivation](../web-api/Web-API-UserActivation--e482c029df.md) API provides two properties which are available using [navigator.userActivation](https://developer.mozilla.org/en-US/docs/Web/API/navigator/userActivation):

- [UserActivation.hasBeenActive](https://developer.mozilla.org/en-US/docs/Web/API/UserActivation/hasBeenActive) indicates whether the window has sticky user activation.
- [UserActivation.isActive](https://developer.mozilla.org/en-US/docs/Web/API/UserActivation/isActive) indicates whether the window has transient user activation.

## See also

- [Transient activation](https://developer.mozilla.org/en-US/docs/Glossary/Transient%20activation)
- [Sticky activation](https://developer.mozilla.org/en-US/docs/Glossary/Sticky%20activation)
- [UserActivation](../web-api/Web-API-UserActivation--e482c029df.md) API
- [Features restricted to secure contexts](Web-Security-Defenses-Secure_Contexts-features_restricted_to_secu--6e5a415986.md)
