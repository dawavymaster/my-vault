---
title: 'MDN — Scheduler: postTask() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Scheduler/postTask
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 06decb5779a1ca4ef7620f15e91c42c90b18ef52a8c47932ed46b16a9681db5e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1247
---

# MDN — Scheduler: postTask() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [Prioritized Task Scheduling API](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) · [Scheduler](Web-API-Scheduler--579ef306b1.md) · [TaskController](Web-API-TaskController--80a8fbaab8.md) · [TaskController: setPriority() method](Web-API-TaskController-setPriority--f9e3d67f17.md) · [TaskPriorityChangeEvent: previousPriority property](Web-API-TaskPriorityChangeEvent-previousPriority--1d8da249c2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Scheduler/postTask) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/scheduler/posttask/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/scheduler/posttask/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Scheduler.postTask`

## Reference text

*[worker availability: see upstream page]*

The **`postTask()`** method of the [Scheduler](Web-API-Scheduler--579ef306b1.md) interface is used for adding tasks to be [scheduled](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) according to their [priority](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md).

The method allows users to optionally specify a minimum delay before the task will run, a priority for the task, and a signal that can be used to modify the task priority and/or abort the task.
It returns a promise that is resolved with the result of the task callback function, or rejected with the abort reason or an error thrown in the task.

Task priority can be [mutable or immutable](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md).
If the task priority will never need to change then it should be set using the `options.priority` parameter (any priority set through a signal will then be ignored).
You can still pass an [AbortSignal](Web-API-AbortSignal--c81bb27051.md) (which has no priority) or [TaskSignal](Web-API-TaskSignal--1a633fc95e.md) to the `options.signal` parameter for aborting the task.

If the task priority might need to be changed the `options.priority` parameter must not be set.
Instead a [TaskController](Web-API-TaskController--80a8fbaab8.md) should be created and its [TaskSignal](Web-API-TaskSignal--1a633fc95e.md) should be passed to `options.signal`.
The task priority will be initialized from the signal priority, and can later be modified using the signal's associated [TaskController](Web-API-TaskController--80a8fbaab8.md).

If no priority is set then the task priority defaults to [`"user-visible"`](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md).

If a delay is specified and greater than 0, then the execution of the task will be delayed for at least that many milliseconds.
Otherwise the task is immediately scheduled for prioritization.

## Syntax

```js-nolint
postTask(callback)
postTask(callback, options)
```

### Parameters

- `callback`
  - : A callback function that implements the task.
    The return value of the callback is used to resolve the promise returned by this function.

- `options` *[optional]*
  - : Task options, including:
    - `priority` *[optional]*
      - : The immutable [priority](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) of the task.
        One of: [`"user-blocking"`](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md), [`"user-visible"`](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md), [`"background"`](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md).
        If set, this priority is used for the lifetime of the task and priority set on the `signal` is ignored.

    - `signal` *[optional]*
      - : A [TaskSignal](Web-API-TaskSignal--1a633fc95e.md) or [AbortSignal](Web-API-AbortSignal--c81bb27051.md) that can be used to abort the task (from its associated controller).

        If the `options.priority` parameter is set then the task priority cannot be changed, and any priority on the signal is ignored.
        Otherwise, if the signal is a [TaskSignal](Web-API-TaskSignal--1a633fc95e.md) its priority is used to set the initial task priority, and the signal's controller may later use it to change the task priority.

    - `delay` *[optional]*
      - : The minimum amount of time after which the task will be added to the scheduler queue, in whole milliseconds.
        The actual delay may be higher than specified, but will not be less.
        The default delay is 0.

### Return value

Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that is resolved with the return value of the `callback` function, or which may be rejected with the `signal`'s abort reason ([AbortSignal.reason](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/reason)).
The promise may also be rejected with an error thrown by the callback during execution.

## Examples

The following examples are slightly simplified versions of the live examples provided in [Prioritized Task Scheduling API > Examples](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md).

### Feature checking

Check whether prioritized task scheduling is supported by testing for the `scheduler` property in the global scope (such as [Window.scheduler](https://developer.mozilla.org/en-US/docs/Web/API/Window/scheduler) in window's scope or [WorkerGlobalScope.scheduler](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/scheduler) in worker's scope).

For example, the code below logs "Feature: Supported" if the API is supported on this browser.

```js
// Check that feature is supported
if ("scheduler" in globalThis) {
  console.log("Feature: Supported");
} else {
  console.error("Feature: NOT Supported");
}
```

### Basic usage

Tasks are posted specifying a callback function (task) in the first argument, and an optional second argument that can be used to specify a task priority, signal, and/or delay.
The method returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with the return value of the callback function, or rejects with either an abort error or an error thrown in the function.

Because it returns a promise, `postTask()` can be [chained with other promises](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md).
Below we show how to wait on the promise to resolve using [`then`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise-then--98a4b0ed2d.md) or reject using [`catch`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise-catch--bbb1d04e41.md).
The priority is not specified, so the default priority of `user-visible` will be used.

```js
// A function that defines a task
function myTask() {
  return "Task 1: user-visible";
}

// Post task with default priority: 'user-visible' (no other options)
// When the task resolves, Promise.then() logs the result.
scheduler
  .postTask(myTask, { signal: abortTaskController.signal })
  .then((taskResult) => console.log(`${taskResult}`)) // Log resolved value
  .catch((error) => console.error("Error:", error)); // Log error or abort
```

The method can also be used with [`await`](../web-javascript/Web-JavaScript-Reference-Operators-await--a592a78f72.md) inside an [async function](../web-javascript/Web-JavaScript-Reference-Statements-async_function--c0a47bd834.md).
The code below shows how you might use this approach to wait on a `user-blocking` task.

```js
function myTask2() {
  return "Task 2: user-blocking";
}

async function runTask2() {
  const result = await scheduler.postTask(myTask2, {
    priority: "user-blocking",
  });
  console.log(result); // 'Task 2: user-blocking'.
}
runTask2();
```

### Permanent priorities

[Task priorities](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) may be set using `priority` parameter in the optional second argument.
Priorities that are set in this way cannot be changed (are [immutable](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md)).

Below we post two groups of three tasks, each member in reverse order of priority.
The final task has the default priority.
When run, each task simply logs its expected order (we're not waiting on the result because we don't need to in order to show execution order).

```js
// three tasks, in reverse order of priority
scheduler.postTask(() => console.log("bkg 1"), { priority: "background" });
scheduler.postTask(() => console.log("usr-vis 1"), {
  priority: "user-visible",
});
scheduler.postTask(() => console.log("usr-blk 1"), {
  priority: "user-blocking",
});

// three more tasks, in reverse order of priority
scheduler.postTask(() => console.log("bkg 2"), { priority: "background" });
scheduler.postTask(() => console.log("usr-vis 2"), {
  priority: "user-visible",
});
scheduler.postTask(() => console.log("usr-blk 2"), {
  priority: "user-blocking",
});

// Task with default priority: user-visible
scheduler.postTask(() => {
  console.log("usr-vis 3 (default)");
});
```

The expected output is shown below: tasks are executed in priority order, and then declaration order.

```plain
usr-blk 1
usr-blk 2
usr-vis 1
usr-vis 2
usr-vis 3 (default)
bkg 1
bkg 2
```

### Changing task priorities

[Task priorities](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) can also take their initial value from a [TaskSignal](Web-API-TaskSignal--1a633fc95e.md) passed to `postTask()` in the optional second argument.
If set in this way, the priority of the task [can then be changed](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) using the controller associated with the signal.

> [!NOTE]
> Setting and changing task priorities using a signal only works when the `options.priority` argument to `postTask()` is not set, and when the `options.signal` is a [TaskSignal](Web-API-TaskSignal--1a633fc95e.md) (and not an [AbortSignal](Web-API-AbortSignal--c81bb27051.md)).

The code below first shows how to create a [TaskController](Web-API-TaskController--80a8fbaab8.md), setting the initial priority of its signal to `user-blocking` in the [`TaskController()` constructor](https://developer.mozilla.org/en-US/docs/Web/API/TaskController/TaskController).

We then use `addEventListener()` to add an event listener to the controller's signal (we could alternatively use the `TaskSignal.onprioritychange` property to add an event handler).
The event handler uses [previousPriority](Web-API-TaskPriorityChangeEvent-previousPriority--1d8da249c2.md) on the event to get the original priority and [TaskSignal.priority](Web-API-TaskSignal-priority--f40ce8a0ae.md) on the event target to get the new/current priority.

```js
// Create a TaskController, setting its signal priority to 'user-blocking'
const controller = new TaskController({ priority: "user-blocking" });

// Listen for 'prioritychange' events on the controller's signal.
controller.signal.addEventListener("prioritychange", (event) => {
  const previousPriority = event.previousPriority;
  const newPriority = event.target.priority;
  console.log(`Priority changed from ${previousPriority} to ${newPriority}.`);
});
```

Finally, the task is posted, passing in the signal, and then we immediately change the priority to `background` by calling [TaskController.setPriority()](Web-API-TaskController-setPriority--f9e3d67f17.md) on the controller.

```js
// Post task using the controller's signal.
// The signal priority sets the initial priority of the task
scheduler.postTask(() => console.log("Task 1"), { signal: controller.signal });

// Change the priority to 'background' using the controller
controller.setPriority("background");
```

The expected output is shown below.
Note that in this case the priority is changed before the task is executed, but it could equally have been changed while the task was running.

```js
// Expected output
// Priority changed from user-blocking to background.
// Task 1
```

### Aborting tasks

Tasks can be aborted using either [TaskController](Web-API-TaskController--80a8fbaab8.md) and [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController), in exactly the same way.
The only difference is that you must use [TaskController](Web-API-TaskController--80a8fbaab8.md) if you also want to set the task priority.

The code below creates a controller and passes its signal to the task.
The task is then immediately aborted.
This causes the promise to be rejected with an `AbortError`, which is caught in the `catch` block and logged.
Note that we could also have listened for the [`abort` event](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/abort_event) fired on the [TaskSignal](Web-API-TaskSignal--1a633fc95e.md) or [AbortSignal](Web-API-AbortSignal--c81bb27051.md) and logged the abort there.

```js
// Declare a TaskController with default priority
const abortTaskController = new TaskController();
// Post task passing the controller's signal
scheduler
  .postTask(() => console.log("Task executing"), {
    signal: abortTaskController.signal,
  })
  .then((taskResult) => console.log(`${taskResult}`)) // This won't run!
  .catch((error) => console.error("Error:", error)); // Log the error

// Abort the task
abortTaskController.abort();
```

### Delaying tasks

Tasks can be delayed by specifying an integer number of milliseconds in the `options.delay` parameter to `postTask()`.
This effectively adds the task to the prioritized queue on a timeout, as might be created using [setTimeout()](Web-API-Window-setTimeout--cb825d9220.md).
The `delay` is the minimum amount of time before the task is added to the scheduler; it may be longer.

The code below shows two tasks added (as arrow functions) with a delay.

```js
// Post task as arrow function with delay of 2 seconds
scheduler
  .postTask(() => "Task delayed by 2000ms", { delay: 2000 })
  .then((taskResult) => console.log(`${taskResult}`));
scheduler
  .postTask(() => "Next task should complete in about 2000ms", { delay: 1 })
  .then((taskResult) => console.log(`${taskResult}`));
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Scheduler/postTask)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Scheduler/postTask)
