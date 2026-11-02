---
title: 'MDN — TaskSignal: prioritychange event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TaskSignal/prioritychange_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ca9c78cd865e3fb986433f2347d6597d7bda2f4c79e9837a224e6229b55df07b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 176
---

# MDN — TaskSignal: prioritychange event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [Prioritized Task Scheduling API](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) · [TaskPriorityChangeEvent: previousPriority property](Web-API-TaskPriorityChangeEvent-previousPriority--1d8da249c2.md) · [TaskSignal](Web-API-TaskSignal--1a633fc95e.md) · [TaskSignal: priority property](Web-API-TaskSignal-priority--f40ce8a0ae.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TaskSignal/prioritychange_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/tasksignal/prioritychange_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/tasksignal/prioritychange_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.TaskSignal.prioritychange_event`

## Reference text

*[worker availability: see upstream page]*

The **`prioritychange`** event is sent to a [TaskSignal](Web-API-TaskSignal--1a633fc95e.md) if its [priority](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) is changed.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("prioritychange", (event) => { })

onprioritychange = (event) => { }
```

## Event type

A [TaskPriorityChangeEvent](https://developer.mozilla.org/en-US/docs/Web/API/TaskPriorityChangeEvent). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TaskSignal/prioritychange_event)

## Examples

The example below shows how to listen for the `prioritychange` event on a [TaskSignal](Web-API-TaskSignal--1a633fc95e.md).

```html hidden
<textarea id="log"></textarea>
```

```css hidden
#log {
  min-height: 70px;
  width: 95%;
}
```

```js hidden
let log = document.getElementById("log");
function myLog(text) {
  log.textContent += `${text}\n`;
}
```

First we create a controller, and add an event listener to its signal.
When handling the event we use [previousPriority](Web-API-TaskPriorityChangeEvent-previousPriority--1d8da249c2.md) on the event to get the original priority and [TaskSignal.priority](Web-API-TaskSignal-priority--f40ce8a0ae.md) on the event target to get the new/current priority.

The task is then posted, passing in the signal, and then we immediately change the priority.

```js
if ("scheduler" in this) {
  // Declare a TaskController, setting its signal priority to 'user-blocking'
  const controller = new TaskController({ priority: "user-blocking" });

  // Listen for 'prioritychange' events on the controller's signal.
  controller.signal.addEventListener("prioritychange", (event) => {
    const previousPriority = event.previousPriority;
    const newPriority = event.target.priority;
    myLog(`Priority changed from ${previousPriority} to ${newPriority}.`);
  });

  // Post task using the controller's signal.
  // The signal priority sets the initial priority of the task
  scheduler.postTask(
    () => {
      myLog("Task 1");
    },
    { signal: controller.signal },
  );

  // Change the priority to 'background' using the controller
  controller.setPriority("background");
}
```

> [!NOTE]
> The code above uses a custom logging function `myLog()` to log to the text area below.
> This is hidden as it isn't relevant to the example.

The output below demonstrates shows that the [task's priority](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) changed from `user-blocking` to `background`.
This happens before the task is executed, but could also happen when the task is running.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TaskSignal/prioritychange_event)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TaskSignal/prioritychange_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TaskSignal/prioritychange_event)
