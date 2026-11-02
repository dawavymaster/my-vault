---
title: MDN — TaskController
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TaskController
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: aeabbd76a4373e3c6df05673256aeb10cfe0ef9b16e05d26005fbf8f0633134d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 533
---

# MDN — TaskController

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Prioritized Task Scheduling API](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) · [Scheduler: postTask() method](Web-API-Scheduler-postTask--de0df981b5.md) · [TaskController: setPriority() method](Web-API-TaskController-setPriority--f9e3d67f17.md) · [TaskPriorityChangeEvent: previousPriority property](Web-API-TaskPriorityChangeEvent-previousPriority--1d8da249c2.md) · [TaskSignal](Web-API-TaskSignal--1a633fc95e.md) · [TaskSignal: priority property](Web-API-TaskSignal-priority--f40ce8a0ae.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TaskController) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/taskcontroller/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/taskcontroller/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.TaskController`

## Reference text

*[worker availability: see upstream page]*

The **`TaskController`** interface of the [Prioritized Task Scheduling API](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) represents a controller object that can be used to both abort and change the [priority](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) of one or more prioritized tasks.
If there is no need to change task priorities, then [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController) can be used instead.

A new `TaskController` instance is created using the [TaskController()](https://developer.mozilla.org/en-US/docs/Web/API/TaskController/TaskController) constructor, optionally specifying a [priority](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) for its associated signal (a [TaskSignal](Web-API-TaskSignal--1a633fc95e.md)).
If not specified, the signal will have a priority of [`"user-visible"`](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) by default.

The controller's signal can be passed as an argument to the [Scheduler.postTask()](Web-API-Scheduler-postTask--de0df981b5.md) method for one or more tasks.
For [mutable tasks](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) (only) the task is initialized with the signal priority, and can later be changed by calling [TaskController.setPriority()](Web-API-TaskController-setPriority--f9e3d67f17.md).
For immutable tasks, any priority initialized or set by the controller is ignored.

Tasks can be aborted by calling [abort()](https://developer.mozilla.org/en-US/docs/Web/API/AbortController/abort) on the controller.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TaskController)

## Constructor

- [TaskController()](https://developer.mozilla.org/en-US/docs/Web/API/TaskController/TaskController)
  - : Creates a new `TaskController` object, optionally specifying the priority of its associated [`signal`](#taskcontroller.signal).

## Instance methods

_This interface also inherits the methods of its parent, [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController)._

- [TaskController.setPriority()](Web-API-TaskController-setPriority--f9e3d67f17.md)
  - : Sets the priority of the controller's [`signal`](#taskcontroller.signal), and hence the priority of any tasks with which it is associated.
    This notifies observers of the priority change by dispatching a [`prioritychange`](Web-API-TaskSignal-prioritychange_event--d8ab24cfea.md) event.

## Instance properties

_This interface also inherits the properties of its parent, [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController)._

- `TaskController.signal` *[read-only]*
  - : Returns a [TaskSignal](Web-API-TaskSignal--1a633fc95e.md) object instance.
    The signal is passed to tasks so that they can be aborted or re-prioritized by the controller.
    The property is inherited from [`AbortController`](https://developer.mozilla.org/en-US/docs/Web/API/AbortController/signal).

## Examples

> [!NOTE]
> Additional "live" examples can be found in: [Prioritized Task Scheduling API Examples](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md).

First we create a task controller, setting the priority of its associated signal to `user-blocking`.

```js
// Create a TaskController, setting its signal priority to 'user-blocking'
const controller = new TaskController({ priority: "user-blocking" });
```

We then add an event listener for [`prioritychange`](Web-API-TaskSignal-prioritychange_event--d8ab24cfea.md) events (here `addEventListener()` is called, but we could instead assign a handler to `TaskSignal.onprioritychange`).
The handler uses [previousPolicy](Web-API-TaskPriorityChangeEvent-previousPriority--1d8da249c2.md) on the event to get the original priority and [TaskSignal.priority](Web-API-TaskSignal-priority--f40ce8a0ae.md) on the event target to get the new priority.

```js
// Listen for 'prioritychange' events on the controller's signal.
controller.signal.addEventListener("prioritychange", (event) => {
  const previousPriority = event.previousPriority;
  const newPriority = event.target.priority;
  console.log(`Priority changed from ${previousPriority} to ${newPriority}.`);
});
```

We can also listen for [`abort`](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/abort_event) events as shown below.
This same approach would be used if the controller was an `AbortController`.

```js
controller.signal.addEventListener(
  "abort",
  (event) => {
    console.log("Task aborted");
  },
  { once: true },
);
```

Next we post the task, passing the controller signal in the optional argument.
In this case the task is just an arrow function that resolves the promise by returning some text.
We use `then` and `catch` to handle when the task resolves or is rejected, logging the return text or the error in each case.
Note that in a later code block we abort the task, so only the `catch()` block will actually be run!

```js
// Post task using the controller's signal.
// The signal priority sets the initial priority of the task
scheduler
  .postTask(() => "Task execute", { signal: controller.signal })
  .then((taskResult) => {
    console.log(`${taskResult}`);
  }) // Aborted (won't run)
  .catch((error) => {
    console.log(`Catch error: ${error}`);
  }); // Log error
```

We can use the controller to manage the task.
Here we can change the priority using [TaskController.setPriority()](Web-API-TaskController-setPriority--f9e3d67f17.md).
This will trigger the associated `prioritychange` event.

```js
// Change the priority to 'background' using the controller
controller.setPriority("background");
```

Finally, the task can be aborted by calling [abort()](https://developer.mozilla.org/en-US/docs/Web/API/AbortController/abort) on the controller.

```js
// Abort the task
controller.abort();
```

The console output of this example would be:

```plain
The priority changed from user-blocking to background.
Task aborted
Catch error: AbortError
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TaskController)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TaskController)
