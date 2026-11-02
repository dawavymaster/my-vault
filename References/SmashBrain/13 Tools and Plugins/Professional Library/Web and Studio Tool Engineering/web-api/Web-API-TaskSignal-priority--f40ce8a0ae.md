---
title: 'MDN — TaskSignal: priority property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TaskSignal/priority
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6530eb3cc4e5922b9a75f83063d1f53da167af3e59a698da6abe1a768e122073
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 168
---

# MDN — TaskSignal: priority property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Prioritized Task Scheduling API](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) · [TaskController](Web-API-TaskController--80a8fbaab8.md) · [TaskController: setPriority() method](Web-API-TaskController-setPriority--f9e3d67f17.md) · [TaskSignal](Web-API-TaskSignal--1a633fc95e.md) · [TaskSignal: prioritychange event](Web-API-TaskSignal-prioritychange_event--d8ab24cfea.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TaskSignal/priority) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/tasksignal/priority/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/tasksignal/priority/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.TaskSignal.priority`

## Reference text

*[worker availability: see upstream page]*

The read-only **`priority`** property of the [TaskSignal](Web-API-TaskSignal--1a633fc95e.md) interface indicates the signal [priority](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md).

The initial value is set in the associated [TaskController](Web-API-TaskController--80a8fbaab8.md) by specifying it as an argument to the [`TaskController` constructor](https://developer.mozilla.org/en-US/docs/Web/API/TaskController/TaskController) (by default it is `"user-visible"`).
The priority of the signal can be changed by calling [TaskController.setPriority()](Web-API-TaskController-setPriority--f9e3d67f17.md) on the associated controller.

For [tasks with a mutable priority](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md), this value is used to set the initial task priority and later to change it.
Tasks with an immutable priority will ignore the value.

## Value

A string indicating the signal [priority](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md).
This will be one of: `"user-blocking"`, `"user-visible"`, `"background"`.

## Examples

The `priority` is most commonly used by developers to determine the new priority following [`prioritychange`](Web-API-TaskSignal-prioritychange_event--d8ab24cfea.md) events.
See [TaskSignal: prioritychange event](Web-API-TaskSignal-prioritychange_event--d8ab24cfea.md) for a live example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TaskSignal/priority)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TaskSignal/priority)
