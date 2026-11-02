---
title: MDN — EventTarget
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/EventTarget
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: af12ae3875f5eedff12f39478e373d57d642fc0377c71dc44eb8a51b82052e0e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 162
---

# MDN — EventTarget

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Introduction to events](../learn_web_development/Learn_web_development-Core-Scripting-Events--1d17d0248d.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [Document](Web-API-Document--50ea3a2869.md) · [DOM events](Web-API-Document_Object_Model-Events--0f770d0111.md) · [Element](Web-API-Element--269bf6482f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/eventtarget/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/eventtarget/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.EventTarget`

## Reference text

*[worker availability: see upstream page]*

The **`EventTarget`** interface is implemented by objects that can receive events and may have listeners for them.
In other words, any target of events implements the methods associated with this interface.

[Element](Web-API-Element--269bf6482f.md), and its children, as well as [Document](Web-API-Document--50ea3a2869.md) and [Window](Web-API-Window--0813be973f.md), are the most common event targets,
but other objects can be event targets, too.
For example [IDBRequest](Web-API-IDBRequest--2c47892e56.md), [AudioNode](Web-API-AudioNode--a6e726fdda.md), and [AudioContext](Web-API-AudioContext--93abcf6983.md) are also event targets.

Many event targets (including elements, documents, and windows) also support [registering event handlers](Web-API-Document_Object_Model-Events--0f770d0111.md) via `onevent` properties and attributes.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget)

## Constructor

- [EventTarget()](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/EventTarget)
  - : Creates a new `EventTarget` object instance.

## Instance methods

- [EventTarget.addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md)
  - : Registers an event handler of a specific event type on the `EventTarget`.
- [EventTarget.removeEventListener()](Web-API-EventTarget-removeEventListener--92c435a228.md)
  - : Removes an event listener from the `EventTarget`.
- [EventTarget.dispatchEvent()](Web-API-EventTarget-dispatchEvent--82a8fc5a77.md)
  - : Dispatches an event to this `EventTarget`.
- [EventTarget.when()](Web-API-EventTarget-when--8b7630b71d.md) *[experimental]*
  - : Returns an [Observable](Web-API-Observable--ff7cdb98e5.md) object representing a stream of events fired on the event target it is called on.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EventTarget)

## See also

- [Event index](Web-API-Document_Object_Model-Events--0f770d0111.md)
- [Introduction to events](../learn_web_development/Learn_web_development-Core-Scripting-Events--1d17d0248d.md)
- [Event](Web-API-Event--dafe6b375e.md) interface
