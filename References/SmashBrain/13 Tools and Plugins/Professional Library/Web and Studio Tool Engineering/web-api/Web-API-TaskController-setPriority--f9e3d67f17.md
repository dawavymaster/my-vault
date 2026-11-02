---
title: 'MDN — TaskController: setPriority() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TaskController/setPriority
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 717c3f9329d8a64770e73233703eff92a6c2e17901ab875599fa133c740b938c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 280
---

# MDN — TaskController: setPriority() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Prioritized Task Scheduling API](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) · [Scheduler: postTask() method](Web-API-Scheduler-postTask--de0df981b5.md) · [TaskController](Web-API-TaskController--80a8fbaab8.md) · [TaskSignal: prioritychange event](Web-API-TaskSignal-prioritychange_event--d8ab24cfea.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TaskController/setPriority) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/taskcontroller/setpriority/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/taskcontroller/setpriority/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.TaskController.setPriority`

## Reference text

*[worker availability: see upstream page]*

The **`setPriority()`** method of the [TaskController](Web-API-TaskController--80a8fbaab8.md) interface can be called to set a new [priority](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) for this controller's [`signal`](Web-API-TaskController--80a8fbaab8.md).
If a prioritized task is [configured](Web-API-Scheduler-postTask--de0df981b5.md) to use the signal, this will also change the task priority.

Observers are notified of priority changes by dispatching a [`prioritychange`](Web-API-TaskSignal-prioritychange_event--d8ab24cfea.md) event.
The method will only notify if the priority actually changes (the event is not fired if the priority would not be changed by the call).

Note that task priority can only be changed for [tasks with mutable priorities](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md).
If the task is immutable, the function call is ignored.

## Syntax

```js-nolint
setPriority(priority)
```

### Parameters

- `priority`
  - : The [priority](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) of the task.
    One of: [`"user-blocking"`](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md), [`"user-visible"`](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md), [`"background"`](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md).

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : A priority change has been started when one is already running.

## Examples

First we create a task controller.
In this case we don't specify a priority, so it will default to `user-visible`.

```js
// Create a TaskController with default priority: 'user-visible'
const controller = new TaskController();
```

Then we pass the controller's signal to the [`Scheduler.postTask()`](Web-API-Scheduler-postTask--de0df981b5.md) method.

```js
// Post task passing the controller's signal.
// The signal priority sets the initial priority of the task
scheduler
  .postTask(() => "Task execute", { signal: controller.signal })
  .then((taskResult) => {
    console.log(`${taskResult}`);
  }) // Run on success)
  .catch((error) => {
    console.log(`Catch error: ${error}`);
  }); // Run on fail
```

The controller can then be used to change the priority

```js
// Change the priority to 'background' using the controller
controller.setPriority("background");
```

Additional examples, including showing how to handle the event that results from changing the priority, can be found in: [Prioritized Task Scheduling API > Examples](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TaskController/setPriority)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TaskController/setPriority)
