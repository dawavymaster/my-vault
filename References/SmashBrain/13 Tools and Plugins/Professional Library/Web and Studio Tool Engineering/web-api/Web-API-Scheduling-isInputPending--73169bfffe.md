---
title: 'MDN — Scheduling: isInputPending() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Scheduling/isInputPending
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e6cb1c57d29d3e71d20f1f48e946c45c68c854b9874cd7094cde2e6edb8629df
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 342
upstream_status:
- experimental
---

# MDN — Scheduling: isInputPending() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: mousemove event](Web-API-Element-mousemove_event--91b7a9afc4.md) · [Element: pointermove event](Web-API-Element-pointermove_event--ffd02d57ee.md) · [Element: pointerrawupdate event](Web-API-Element-pointerrawupdate_event--8e84f868f8.md) · [Element: wheel event](Web-API-Element-wheel_event--4e1097ed75.md) · [HTMLElement: drag event](Web-API-HTMLElement-drag_event--8f8d16b85d.md) · [Prioritized Task Scheduling API](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Scheduling/isInputPending) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/scheduling/isinputpending/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/scheduling/isinputpending/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Scheduling.isInputPending`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Scheduling/isInputPending)

The **`isInputPending()`** method of the [Scheduling](https://developer.mozilla.org/en-US/docs/Web/API/Scheduling) interface allows you to check whether there are pending input events in the event queue, indicating that the user is attempting to interact with the page.

This feature can be useful in situations where you have a queue of tasks to run, and you want to yield to the main thread regularly to allow user interaction to occur so that the app is kept as responsive and performant as possible. `isInputPending()` allows you to yield only when there is input pending, rather than having to do it at arbitrary intervals.

> [!WARNING]
> The `isInputPending()` method has been superseded by features available on the [Scheduler](Web-API-Scheduler--579ef306b1.md) interface such as [yield()](Web-API-Scheduler-yield--dec4b34cb0.md), which are better designed for addressing scheduling tasks. See [Don't use `isInputPending()`](https://web.dev/articles/optimize-long-tasks#isinputpending) for more details.

`isInputPending()` is called using `navigator.scheduling.isInputPending()`.

## Syntax

```js-nolint
isInputPending()
isInputPending(options)
```

### Parameters

- `options` *[optional]*
  - : An object providing options. Currently, the only option is:
    - `includeContinuous` *[optional]*
      - : A boolean, which is `false` by default. If set to `true`, it indicates that continuous events should be considered when checking for pending input. Continuous events are trusted events (events dispatched by the browser) that are fired successively, such as [mousemove](Web-API-Element-mousemove_event--91b7a9afc4.md), [wheel](Web-API-Element-wheel_event--4e1097ed75.md), [touchmove](https://developer.mozilla.org/en-US/docs/Web/API/Element/touchmove_event), [drag](Web-API-HTMLElement-drag_event--8f8d16b85d.md), [pointermove](Web-API-Element-pointermove_event--ffd02d57ee.md), and [pointerrawupdate](Web-API-Element-pointerrawupdate_event--8e84f868f8.md).

### Return value

A boolean that indicates whether there are pending input events in the event queue (`true`) or not (`false`).

## Examples

We can use `isInputPending()` inside a task runner structure to run the `yield()` function only when the user is attempting to interact with the page:

```js
function yield() {
  return new Promise((resolve) => {
    setTimeout(resolve, 0);
  });
}

async function main() {
  // Create an array of functions to run
  const tasks = [a, b, c, d, e];

  while (tasks.length > 0) {
    // Yield to a pending user input
    if (navigator.scheduling.isInputPending()) {
      await yield();
    } else {
      // Shift the first task off the tasks array
      const task = tasks.shift();

      // Run the task
      task();
    }
  }
}
```

This allows you to avoid blocking the main thread when the user is actively interacting with the page, potentially providing a smoother user experience. However, by only yielding when necessary, we can continue running the current task when there are no user inputs to process. This also avoids tasks being placed at the back of the queue behind other non-essential browser-initiated tasks that were scheduled after the current one.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Scheduling/isInputPending)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Scheduling/isInputPending)

## See also

- [Scheduler](Web-API-Scheduler--579ef306b1.md) interface
- [Prioritized Task Scheduling API](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md)
- [Faster input events with Facebook's first browser API contribution](https://engineering.fb.com/2019/04/22/developer-tools/isinputpending-api/) on engineering.fb.com (2019)
- [Better JS scheduling with isInputPending()](https://developer.chrome.com/docs/capabilities/web-apis/isinputpending) on developer.chrome.com (2020)
- [Optimizing long tasks](https://web.dev/articles/optimize-long-tasks#yield_only_when_necessary) on web.dev (2022)
