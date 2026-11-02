---
title: MDN — TaskSignal
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TaskSignal
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f14c31ba99afa05dc61816c70a8aecf5a7c015b2141528c51a2a9062861868b8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 304
---

# MDN — TaskSignal

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [Prioritized Task Scheduling API](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) · [Scheduler: postTask() method](Web-API-Scheduler-postTask--de0df981b5.md) · [TaskController](Web-API-TaskController--80a8fbaab8.md) · [TaskController: setPriority() method](Web-API-TaskController-setPriority--f9e3d67f17.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TaskSignal) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/tasksignal/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/tasksignal/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.TaskSignal`

## Reference text

*[worker availability: see upstream page]*

The **`TaskSignal`** interface of the [Prioritized Task Scheduling API](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) represents a signal object that allows you to communicate with a prioritized task, and abort it or change the [priority](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) (if required) via a [TaskController](Web-API-TaskController--80a8fbaab8.md) object.

An object of this type is created, and associated with, a [TaskController](Web-API-TaskController--80a8fbaab8.md).
The initial priority of the signal may be set by specifying it as an argument to the [TaskController()](https://developer.mozilla.org/en-US/docs/Web/API/TaskController/TaskController) constructor (by default it is `"user-visible"`).
The priority can be changed by calling [TaskController.setPriority()](Web-API-TaskController-setPriority--f9e3d67f17.md) on the controller.

The signal may be passed as the `options.signal` argument in [Scheduler.postTask()](Web-API-Scheduler-postTask--de0df981b5.md), after which its associated controller can be used to abort the task.
If the [task priority is mutable](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md), the controller can also be used to change the task's priority.
Abortable tasks that do not need the priority to change may instead specify an [AbortSignal](Web-API-AbortSignal--c81bb27051.md) as the `options.signal` argument.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TaskSignal)

## Instance properties

_The `TaskSignal` interface also inherits properties from its parent interface, [AbortSignal](Web-API-AbortSignal--c81bb27051.md)._

- [TaskSignal.priority](Web-API-TaskSignal-priority--f40ce8a0ae.md) *[read-only]*
  - : Returns the priority of the signal.

## Static methods

_The `TaskSignal` interface inherits methods from its parent interface, [AbortSignal](Web-API-AbortSignal--c81bb27051.md)._

- [TaskSignal.any()](Web-API-TaskSignal-any_static--a9a8d85021.md)
  - : Returns a **`TaskSignal`** that aborts when any of the given abort signals abort.

## Instance methods

_The `TaskSignal` interface inherits methods from its parent interface, [AbortSignal](Web-API-AbortSignal--c81bb27051.md)._

## Events

Listen to these events using [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the `oneventname` property of this interface.

- [prioritychange](Web-API-TaskSignal-prioritychange_event--d8ab24cfea.md)
  - : Fired when the priority is changed.
    This is triggered by calling [TaskController.setPriority()](Web-API-TaskController-setPriority--f9e3d67f17.md) on the associated controller.

## Examples

Examples for how the `TaskSignal` is created and used for prioritizing and aborting tasks can be found here:

- [Prioritized Task Scheduling API > Examples](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md)
- [`TaskController` > Examples](Web-API-TaskController--80a8fbaab8.md)
- [`TaskSignal: prioritychange` event > Examples](Web-API-TaskSignal-prioritychange_event--d8ab24cfea.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TaskSignal)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TaskSignal)
