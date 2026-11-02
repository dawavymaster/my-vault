---
title: 'MDN — TaskPriorityChangeEvent: previousPriority property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TaskPriorityChangeEvent/previousPriority
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ff90b8ed4e6b6d402e203147b9de93a849bafff98235b7398efbe5f6d4b60f84
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 150
---

# MDN — TaskPriorityChangeEvent: previousPriority property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Prioritized Task Scheduling API](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) · [TaskSignal](Web-API-TaskSignal--1a633fc95e.md) · [TaskSignal: prioritychange event](Web-API-TaskSignal-prioritychange_event--d8ab24cfea.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TaskPriorityChangeEvent/previousPriority) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/taskprioritychangeevent/previouspriority/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/taskprioritychangeevent/previouspriority/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.TaskPriorityChangeEvent.previousPriority`

## Reference text

*[worker availability: see upstream page]*

The **`previousPriority`** read-only property of the [TaskPriorityChangeEvent](https://developer.mozilla.org/en-US/docs/Web/API/TaskPriorityChangeEvent) interface returns the priority of the corresponding [TaskSignal](Web-API-TaskSignal--1a633fc95e.md) before it was changed and this [`prioritychange`](Web-API-TaskSignal-prioritychange_event--d8ab24cfea.md) event was emitted.

This is the value that was set in the [`TaskPriorityChangeEvent` constructor](https://developer.mozilla.org/en-US/docs/Web/API/TaskPriorityChangeEvent/TaskPriorityChangeEvent) argument `options.previous`. <!-- link? -->

The new priority of the task can be read from `event.target.priority`.

## Value

A string, indicating the associated task's priority before it was changed.
This will be one of: [`"user-blocking"`](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md), [`"user-visible"`](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md), [`"background"`](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md).

## Examples

The code below shows the `previousPriority` being obtained in a handler for a `prioritychange` event.

```js
// Listen for 'prioritychange' events on the controller's signal.
controller.signal.addEventListener("prioritychange", (event) => {
  const previousPriority = event.previousPriority;
  const newPriority = event.target.priority;
  console.log(
    `The priority changed from ${previousPriority} to ${newPriority}.`,
  );
});
```

A more complete live example can be found in [`prioritychange` event > Examples](Web-API-TaskSignal-prioritychange_event--d8ab24cfea.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TaskPriorityChangeEvent/previousPriority)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TaskPriorityChangeEvent/previousPriority)
