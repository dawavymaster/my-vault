---
title: MDN — Scheduler
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Scheduler
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dd843f218ff0fb9b5c80e1d0db1c6f7a0813486ea1c0a8b0032292dd85c92f0c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 174
---

# MDN — Scheduler

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Prioritized Task Scheduling API](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) · [Scheduler: postTask() method](Web-API-Scheduler-postTask--de0df981b5.md) · [Scheduler: yield() method](Web-API-Scheduler-yield--dec4b34cb0.md) · [globalThis](../web-javascript/Web-JavaScript-Reference-Global_Objects-globalThis--54ab41be58.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Scheduler) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/scheduler/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/scheduler/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Scheduler`

## Reference text

*[worker availability: see upstream page]*

The **`Scheduler`** interface of the [Prioritized Task Scheduling API](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) provides methods for scheduling prioritized tasks.

A `Scheduler` can be accessed from the global object using [Window.scheduler](https://developer.mozilla.org/en-US/docs/Web/API/Window/scheduler) or [WorkerGlobalScope.scheduler](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/scheduler) within a worker.

## Instance properties

None.

## Instance methods

- [Scheduler.postTask()](Web-API-Scheduler-postTask--de0df981b5.md)
  - : Adds a task to the scheduler as a callback, optionally specifying a priority, delay, and/or a signal for aborting the task.
- [Scheduler.yield()](Web-API-Scheduler-yield--dec4b34cb0.md)
  - : Yields control of the main thread back to the browser, returning a promise that resolves to continue execution where it left off.

## Examples

If the feature is defined, an instance of this object is returned by the [globalThis](../web-javascript/Web-JavaScript-Reference-Global_Objects-globalThis--54ab41be58.md) property in both workers and the main thread.

The code below shows a simple task that resolves with the text 'Task executing'.
This text is logged on success.
The code also shows a `catch` block, which would be required in more complex code to handle when a task is aborted or throws an error.

```js
if ("scheduler" in this) {
  // Post task with default priority: 'user-visible' (no other options)
  // When the task resolves, Promise.then() logs the result.
  scheduler
    .postTask(() => "Task executing")
    .then((taskResult) => console.log(`${taskResult}`)) // Log result
    .catch((error) => console.error(`Error: ${error}`)); // Log errors
}
```

For more comprehensive example code see [Prioritized Task Scheduling API > Examples](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Scheduler)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Scheduler)
