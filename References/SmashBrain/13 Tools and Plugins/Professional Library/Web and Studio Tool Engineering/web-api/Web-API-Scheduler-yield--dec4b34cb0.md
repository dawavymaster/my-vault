---
title: 'MDN — Scheduler: yield() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Scheduler/yield
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f4d80502b6f00163f3710eadbbe3ce45c026e483a4aa61b5666e1be9160fd423
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1034
---

# MDN — Scheduler: yield() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Main thread](../glossary/Glossary-Main_thread--d6b258ba70.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [Element: click event](Web-API-Element-click_event--d744aafd10.md) · [HTMLElement: change event](Web-API-HTMLElement-change_event--3e16bb6ca6.md) · [Prioritized Task Scheduling API](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) · [Scheduler](Web-API-Scheduler--579ef306b1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Scheduler/yield) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/scheduler/yield/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/scheduler/yield/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Scheduler.yield`

## Reference text

*[worker availability: see upstream page]*

The **`yield()`** method of the [Scheduler](Web-API-Scheduler--579ef306b1.md) interface is used for yielding to the [main thread](../glossary/Glossary-Main_thread--d6b258ba70.md) during a task and continuing execution later, with the continuation scheduled as a prioritized task (see the [Prioritized Task Scheduling API](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) for more information). This allows long-running work to be broken up so the browser stays responsive.

The task can continue when the promise returned by the method is resolved. The priority for when the promise is resolved defaults to [`"user-visible"`](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md), but can inherit a different priority if the `yield()` call occurs within a [Scheduler.postTask()](Web-API-Scheduler-postTask--de0df981b5.md) callback.

In addition, the continuation of work after the `yield()` call can be canceled if it occurs within a `postTask()` callback and the [task is aborted](Web-API-Scheduler-postTask--de0df981b5.md).

## Syntax

```js-nolint
yield()
```

### Parameters

None.

### Return value

Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that is fulfilled with [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md), or rejected with an [AbortSignal.reason](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/reason).

## Examples

### Feature checking

Check whether prioritized task scheduling is supported by testing for `scheduler.yield` on [globalThis](../web-javascript/Web-JavaScript-Reference-Global_Objects-globalThis--54ab41be58.md), either in a window or worker scope.

For example, the code below logs `"scheduler.yield: Supported"` if the API is supported in the current browser.

```js
// Check for support before using.
if (globalThis.scheduler?.yield) {
  console.log("scheduler.yield: Supported");
} else {
  console.error("scheduler.yield: NOT Supported");
}
```

### Basic usage

Long tasks can be broken up by awaiting `scheduler.yield()`. The function returns a promise, yielding to the main thread to allow the browser to execute other pending work—like responding to user input—if needed. The browser schedules a follow-up task that resolves the promise, at which point execution of the code can continue where it left off.

For instance, if a [`click`](Web-API-Element-click_event--d744aafd10.md) event listener on a button results in significant work to load and display new page content, there will be no visual feedback to the user that their button click was even registered by the page until that work is complete. A `scheduler.yield()` can be inserted into the event listener so that quick feedback can be shown (like a spinner), and then the remainder of the work can be done when execution continues after the yield.

```js
button.addEventListener("click", async () => {
  // Provide immediate feedback so the user knows their click was received.
  showSpinner();
  await scheduler.yield();
  // Do longer processing
  doSlowContentSwap();
});
```

It may also be sufficient to provide quick interaction feedback with the default UI. For instance, if a [`change`](Web-API-HTMLElement-change_event--3e16bb6ca6.md) event listener on a checkbox triggers slow filtering of page content, a `scheduler.yield()` call can be inserted to show the check state change immediately before continuing to the remainder of the event response.

```js
checkbox.addEventListener("change", async () => {
  await scheduler.yield();
  doSlowContentFiltering();
});
```

In situations where there is lengthy work that needs to be done on the main thread that can be chunked into a series of tasks, `scheduler.yield()` can be called repeatedly to keep the page responsive throughout.

```js
function doWork(value) {
  console.log(`work chunk ${value}`);
}

const workList = [0, 1, 2, 3, 4];

for (const work of workList) {
  doWork(work);
  await scheduler.yield();
}
```

### Yield priority

The order in which the promise returned by `scheduler.yield()` is resolved relative to other tasks is based on an implicit [task priority](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md).

By default, `scheduler.yield()` is run with a [`"user-visible"`](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) priority. However, continuation after a `scheduler.yield()` call has a slightly different behavior than `scheduler.postTask()` tasks of the same `priority`.

`scheduler.yield()` enqueues its task in a boosted task queue compared to a `scheduler.postTask()` of the same priority level. So, for instance, a `scheduler.yield()` continuation with `"user-visible"` priority will be prioritized after `scheduler.postTask()` tasks of the higher `"user-blocking"` priority level, but before `scheduler.postTask()` tasks of the same `"user-visible"` priority (in the spec, this is defined by a task queue's [effective priority](https://wicg.github.io/scheduling-apis/#scheduler-task-queue-effective-priority)).

This is sometimes described as `scheduler.yield()` enqueuing its task at the front of a priority level's queue, while `scheduler.postTask()` tasks go at the end. This can be a useful mental model. In situations with just a few tasks, this means that with the same priority, the `scheduler.yield()` continuation will come first, allowing additional flexibility in how tasks can be scheduled. For example:

```js
scheduler.postTask(() => console.log("user-visible postTask"));
scheduler.postTask(() => console.log("user-blocking postTask"), {
  priority: "user-blocking",
});
await scheduler.yield();
console.log("user-visible yield");
```

will log the following:

```plain
user-blocking postTask
user-visible yield
user-visible postTask
```

However, in cases where there are multiple `scheduler.yield()` calls, the distinction that the `scheduler.yield()` continuation tasks go into a boosted-priority _queue_ becomes important because a second `scheduler.yield()` task won't be run before one that's already in the queue.

If one function yields its work before a second function does, the first function to yield will continue first. For example:

```js
async function first() {
  console.log("starting first function");
  await scheduler.yield();
  console.log("ending first function");
}

async function second() {
  console.log("starting second function");
  await scheduler.yield();
  console.log("ending second function");
}

first();
second();
```

will log the following:

```plain
starting first function
starting second function
ending first function
ending second function
```

### Inheriting task priorities

A `scheduler.yield()` call within a `scheduler.postTask()` task will inherit the task's priority. For example, work after a `scheduler.yield()` within a low-priority [`"background"`](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) task will also be scheduled as `"background"` by default (but, again, inserted in the boosted `"background"` priority queue so running before any `"background"` `postTask()` tasks).

For example:

```js
async function backgroundWork() {
  scheduler.postTask(() => console.log("background postTask"), {
    priority: "background",
  });
  scheduler.postTask(() => console.log("user-visible postTask"), {
    priority: "user-visible",
  });
  // yield() inherits "background" priority from surrounding task.
  await scheduler.yield();
  console.log("default-background yield");
}

await scheduler.postTask(backgroundWork, { priority: "background" });
```

will log the following:

```plain
user-visible postTask
default-background yield
background postTask
```

`scheduler.yield()` continuations will inherit whatever priority the containing `scheduler.postTask()` task has, including whether the task's priority was [changed dynamically](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md).

### Aborting a yield

Similar to setting priority, a `scheduler.yield()` call can't be aborted directly, but it will inherit the abort signal from a surrounding `scheduler.postTask()` task. Aborting the task will also abort any pending yields within it.

This example uses a [TaskController](Web-API-TaskController--80a8fbaab8.md) to [abort a task](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) with a `scheduler.yield()` within it.

```js
const taskController = new TaskController();

function firstHalfOfWork() {
  console.log("first half of work");
  taskController.abort("cancel work");
}

function secondHalfOfWork() {
  // Never runs.
  console.log("second half of work");
}

scheduler.postTask(
  async () => {
    firstHalfOfWork();
    await scheduler.yield();
    secondHalfOfWork();
  },
  { signal: taskController.signal },
);
```

The example is somewhat contrived in that it always triggers the `taskController.abort()` call within the task itself, but the `abort()` call could come from anywhere. For example, it could be triggered by the user pressing a 'Cancel' button.

In this case, the `abort()` occurs after the `scheduler.postTask()` task has already started (`"first half of work"` is logged), but the yield call inherits the [abort signal](Web-API-AbortSignal--c81bb27051.md) therefore the `await scheduler.yield()` call will throw with an abort reason of `"cancel work"`.

### Using `yield()` within `requestIdleCallback()`

`scheduler.yield()` calls also inherit their priority from [Window.requestIdleCallback()](Web-API-Window-requestIdleCallback--b055af3f32.md), when called from inside the callback function. In this case, the [`"background"`](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) priority value is inherited. Note however that `scheduler.yield()` calls inside `requestIdleCallback()` callbacks are not abortable.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Scheduler/yield)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Scheduler/yield)

## See also

- [Prioritized Task Scheduling API](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md)
- [Scheduler](Web-API-Scheduler--579ef306b1.md)
- [Scheduler.postTask()](Web-API-Scheduler-postTask--de0df981b5.md)
