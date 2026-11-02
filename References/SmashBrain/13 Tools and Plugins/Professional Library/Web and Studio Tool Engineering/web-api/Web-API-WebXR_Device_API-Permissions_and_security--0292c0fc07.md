---
title: MDN — WebXR permissions and security
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebXR_Device_API/Permissions_and_security
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 98473b651807528b6632c6e61a7b3f7ba3f8184a0f2a6d9512f6ec2ba20df0d7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 696
---

# MDN — WebXR permissions and security

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: click event](Web-API-Element-click_event--d744aafd10.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [XRSession](Web-API-XRSession--dbffcc4638.md) · [XRSystem: requestSession() method](Web-API-XRSystem-requestSession--c25747df65.md) · [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) · [Progressive web apps](../web-progressive_web_apps/Web-Progressive_web_apps--84dda2bff7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebXR_Device_API/Permissions_and_security) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webxr_device_api/permissions_and_security/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webxr_device_api/permissions_and_security/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — WebXR Device API](https://developer.mozilla.org/en-US/docs/Web/API/WebXR_Device_API/Permissions_and_security)

The [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) has several areas of security to contend with, from establishing [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md) to ensuring the user intends to use the mixed reality presentation before activating it. Among other things, you need to confirm access to device features such as the microphone and/or camera, get permission to use immersive VR mode (if applicable), and so forth. The variety of hardware and software involved in XR brings multiple APIs and technologies into play. In this guide, we'll cover how to ensure your app has the permissions it needs to provide a secure and private XR experience.

The WebXR Device API is subject to a number of permission and security controls. While not onerous, they are worth being aware of. These mostly revolve around the fully-immersive `immersive-vr` session mode, but there are things to be aware of when setting up an AR session, as well.

## Immersive presentation of VR

First, any requests to activate the `immersive-vr` mode are rejected if the domain issuing the request does not have permission to enable an immersive session. This permission comes from the `xr-spatial-tracking` [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md).

Once that check is passed, the request to enter `immersive-vr` mode is allowed if all of the following are true:

- The `requestSession()` call was issued by code executing within the handler for a user event, or the from the startup code for a user-launched [web application](../web-progressive_web_apps/Web-Progressive_web_apps--84dda2bff7.md).
- The document is considered trustworthy, in that it is responsible and is both currently active and has focus.
- The user's intent to enter immersive VR mode is well understood; see [User intent](#user_intent) below for details.

If all of that is true, the promise returned by `requestSession()` is resolved, and the new [XRSession](Web-API-XRSession--dbffcc4638.md) object is passed into the fulfillment handler. Otherwise, an appropriate exception is thrown, such as `SecurityError` if the document doesn't have permission to enter immersive mode.

## Inline presentation

When you request an [XRSession](Web-API-XRSession--dbffcc4638.md) with the mode set to `inline`, and any features are required or requested, the browser will only allow the session to be created if the call to [requestSession()](Web-API-XRSystem-requestSession--c25747df65.md) was made by code which is executing expressly due to **user intent**.

Specifically:

- If the `requestSession()` call isn't coming from within the handler executed in response to a user event, and is not being issued while launching a web application, the request is denied and `false` is delivered to the promise's fulfillment handler.
- If the document making the request isn't the one which is responsible for the script, the request is denied.
- If the document making the request isn't trustworthy, the request is denied and `false` is returned through the promise's fulfillment routine. A trustworthy document is one which is both responsible and active, and which currently has focus.
- If the user's intent to open an inline XR presentation is not well understood, the request is denied. Understanding of the [user's intent](#user_intent) may be either implicit or explicit.

> [!NOTE]
> Additional requirements may be put into effect due to the specific features requested by the options object when calling `requestSession()`.

## User intent

**User intent** is the concept of whether or not an action being performed by code is being performed because of something the user intends to do or not. There are two kinds of user intent: **implicit** and **explicit**.

**Explicit user intent** (explicit user consent) is granted when the user has specifically and expressly been asked for permission to perform an action.

**Implicit user intent** (implicit user consent) is assumed if either of the following scenarios is the case:

- The user has interacted with the document in some way which has in turn caused your request to occur. For example, if you have an "Enter XR mode" button, and the user clicks it, calling `requestSession()` from the button's [click](Web-API-Element-click_event--d744aafd10.md) event handler will be permitted.
- If your code is executing during the launch of a web application, the runtime may consider the act of launching your web application to qualify as user intent.
