---
title: MDN — Using the Summarizer API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Summarizer_API/Using
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 131377c75070d237f28ab82e8931c7b8c2539d4452f563296c62454146072269
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1305
---

# MDN — Using the Summarizer API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [FormData](Web-API-FormData--8065b9d797.md) · [Node: textContent property](Web-API-Node-textContent--bc984df7ef.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer_API/Using) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/summarizer_api/using/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/summarizer_api/using/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — Summarizer API](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer_API/Using)

The [Summarizer API](Web-API-Summarizer_API--03f98073c2.md) provides an asynchronous ([Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)-based) mechanism for a website to feed a body of text into the browser's own internal AI model and request that it returns a summary of the text based on specified options. This article explains how to use the fundamentals of the Summarizer API.

## Creating a summarizer

All of the Summarizer API's functionality is accessed through a single interface — [Summarizer](Web-API-Summarizer--e07a34e819.md).

The first step in getting the browser AI model to output a summary is to create a `Summarizer` object instance. This is done using the [Summarizer.create()](Web-API-Summarizer-create_static--d8c2f3baea.md) static method, which takes an options object as an argument specifying options for what kind of summary you want written:

```js
const summarizer = await Summarizer.create({
  sharedContext:
    "A general summary to help a user decide if the text is worth reading",
  type: "tldr",
  length: "short",
  format: "markdown",
  expectedInputLanguages: ["en-US"],
  outputLanguage: "en-US",
});
```

The [sharedContext](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer/sharedContext) option provides a string that helps the AI model write a more suitable summary for the context the text is being used in, while the [type](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer/type) specifies what kind of summary you want to provide, like key bullet points or a "tldr" summary.

We also specify the desired [length](Web-API-Summarizer-length--e9197a643b.md), output [format](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer/format), [expectedInputLanguages](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer/expectedInputLanguages), and desired [outputLanguage](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer/outputLanguage). If the input and output languages are not specified, the language of the input text is auto-detected, and the output language will match the input language.

If the browser's AI model does not support the specified input or output languages, an error is thrown.

> [!NOTE]
> See the [create()](Web-API-Summarizer-create_static--d8c2f3baea.md) reference page for the full list of available options.

## Checking configuration support

Before creating a `Summarizer`, you can check whether your desired configuration is supported by the current browser using the [Summarizer.availability()](Web-API-Summarizer-availability_static--e305998f1a.md) static method. For example:

```js
const availability = await Summarizer.availability({
  type: "tldr",
  length: "short",
  format: "markdown",
  expectedInputLanguages: ["en-US"],
  outputLanguage: "en-US",
});
```

This method returns an enumerated value indicating whether support is, or will be available for the specified set of options:

- `downloadable` means that the browser supports the requested options, but it first needs to download an AI model, or some fine-tuning data for the model.
- `downloading` means that the browser supports the requested options, but needs to finish an ongoing download before it can proceed.
- `available` means that the browser supports the given configuration without requiring any new downloads.
- `unavailable` means that the browser does not support the given configuration.

If a download is required, it will be started automatically by the browser once a `Summarizer` instance is created using the `create()` method. You can track download progress automatically using a [monitor](#monitoring_download_progress).

## Generating a summary

When you've determined that your desired configuration works and you've created a `Summarizer` instance, you can use it to generate a summary by calling the [Summarizer.summarize()](Web-API-Summarizer-summarize--7f8579b81b.md) instance method on it, passing it the text to summarize as an argument.

```js
const summary = await summarizer.summarize(myTextString);
console.log(summary);
```

It also optionally accepts an options object as a second argument that can accept a `context` string specific to this summary, and an abort [signal](Web-API-AbortSignal--c81bb27051.md) allowing the summary request to be aborted (see next section).

There is a streaming version of the `summarize()` method available — [Summarizer.summarizeStreaming()](Web-API-Summarizer-summarizeStreaming--b0e6bd76fc.md) — that allows you to return the summary as a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md):

```js
const stream = summarizer.summarizeStreaming(myTextString);
let summary = "";

for await (const chunk of stream) {
  summary += chunk;
}

console.log("Stream complete");
summaryOutput.textContent = summary;
```

## Canceling operations and destroying instances

You can cancel a pending `create()`, `summarize()`, or `summarizeStreaming()` operation using an [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController), with the associated [AbortSignal](Web-API-AbortSignal--c81bb27051.md) being included inside the method options object as a `signal` property value. For example, aborting a `Summarizer.create()` operation would look like this:

```js
const controller = new AbortController();
const summary = await summarizer.summarize(myTextString, {
  signal: controller.signal,
});

// ...

controller.abort();
```

After a `Summarizer` instance has been created, you can release its assigned resources and stop any further activity by calling its [Summarizer.destroy()](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer/destroy) method. You are encouraged to do this after you've finished with the `Summarizer` object as it can consume a lot of resources.

```js
summarizer.destroy();
```

If a `create()` call has an associated [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController), and you call its [AbortController.abort()](https://developer.mozilla.org/en-US/docs/Web/API/AbortController/abort) method after the `create()` call has succeeded, it will have the same effect as calling `destroy()` on the resulting `Summarizer` object.

## Monitoring download progress

If the AI model for a particular summarizer is downloading (`availability()` returns `downloadable` and `downloading`), it is helpful to provide the user with feedback to tell them how long they need to wait before the operation completes.

The `Summarizer.create()` method can accept a `monitor` property, the value of which is a callback function that takes a [CreateMonitor](https://developer.mozilla.org/en-US/docs/Web/API/CreateMonitor) instance as an argument. `CreateMonitor` has a [downloadprogress](https://developer.mozilla.org/en-US/docs/Web/API/CreateMonitor/downloadprogress_event) event available, which fires when progress is made on downloading the AI model.
You can use this event to expose loading progress data:

```js
const summarizer = await Summarizer.create({
  sharedContext:
    "A general summary to help a user decide if the text is worth reading",
  type: "tldr",
  length: "short",
  monitor(monitor) {
    monitor.addEventListener("downloadprogress", (e) => {
      console.log(`Downloaded ${Math.floor(e.loaded * 100)}%`);
    });
  },
});
```

## Usage quotas

Some implementations have an input quota that governs how many operations a website can request in a given period. The total quota can be accessed via the [Summarizer.inputQuota](Web-API-Summarizer-inputQuota--4f48660726.md) property, while the quota usage for a particular summary operation can be returned using the [Summarizer.measureInputUsage()](Web-API-Summarizer-measureInputUsage--7730174043.md) method:

For example, in the below snippet, we create a new `Summarizer` instance using [create()](Web-API-Summarizer-create_static--d8c2f3baea.md), then return the total input quota via `inputQuota` and the input quota usage for a summarizing a particular text string via `measureInputUsage()`.

We then test to see if the individual input usage for that string is great than the total available quota. If so, we throw an appropriate error; it not, we commence summarizing the string using [summarize()](Web-API-Summarizer-summarize--7f8579b81b.md).

```js
const summarizer = await Summarizer.create({
  sharedContext:
    "A general summary to help a user decide if the text is worth reading",
  type: "tldr",
  length: "short",
});

const totalInputQuota = summarizer.inputQuota;
const inputUsage = await summarizer.measureInputUsage(myTextString);

if (inputUsage > totalInputQuota) {
  throw new Error("Boo, insufficient quota to generate a summary.");
} else {
  console.log("Yay, quota available to generate a summary.");
  const summary = await summarizer.summarize(myTextString);
  // ...
}
```

If you try to run a summarize operation that exceeds the available quota, a `QuotaExceededError` [DOMException](Web-API-DOMException--e2b088cb9e.md) will be thrown.

## Complete example

Let's look at a complete example that demonstrates the Summarizer API in action.

### HTML

In our markup, we first define an input [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) that allows the user to set the text to summarize, and configuration options. This includes a [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) for entering the text to be summarized, an [output](../web-html/Web-HTML-Reference-Elements-output--98bf6df187.md) element to display the character count of the text set by the user, and two [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) elements for choosing a summarizer [type](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer/type) and [length](Web-API-Summarizer-length--e9197a643b.md).

```html live-sample___summarizer-example
<h2>Input</h2>

<form>
  <div>
    <label for="summary-text">Enter text to summarize:</label>
    <textarea id="summary-text" name="summaryText" rows="6"></textarea>
    <output class="input-count">Input character count: </output>
  </div>
  <div>
    <label for="summary-type">Summary type:</label>
    <select id="summary-type" name="summaryType">
      <option value="headline">Headline</option>
      <option value="key-points">Key points</option>
      <option value="teaser">Teaser</option>
      <option value="tldr" selected>tldr</option>
    </select>
  </div>
  <div>
    <label for="summary-length">Summary length:</label>
    <select id="summary-length" name="summaryLength">
      <option value="short" selected>Short</option>
      <option value="medium">Medium</option>
      <option value="long">Long</option>
    </select>
  </div>
  <button type="submit">Submit</button>
</form>
```

The second half of our markup includes a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element to display the generated summary, and a second [output](../web-html/Web-HTML-Reference-Elements-output--98bf6df187.md) element to display the summary character count.

```html live-sample___summarizer-example
<h2>Summary output</h2>

<p class="summary-output"></p>
<output class="output-count">Output summary character count: 0</output>
```

```css hidden live-sample___summarizer-example
* {
  box-sizing: border-box;
}

html {
  font-family: "Helvetica", "Arial", sans-serif;
}

body {
  max-width: 600px;
  margin: 0 auto;
}

form div {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-bottom: 20px;
}

select,
textarea,
.summary-output {
  padding: 5px;
}

.summary-output {
  min-height: 150px;
  border: 1px solid black;
  width: 100%;
  display: block;
}

.error {
  color: red;
}
```

Note that we won't show the CSS for this example, as none of it is relevant to understanding the Summarizer API.

### JavaScript

In our script, we start off by grabbing references to the `<form>`, `<textarea>`, submit `<button>`, summary output `<p>`, and two `<output>` elements.

```js live-sample___summarizer-example
const form = document.querySelector("form");
const textarea = document.querySelector("textarea");
const submitBtn = document.querySelector("button");

const summaryOutput = document.querySelector(".summary-output");
const inputCount = document.querySelector(".input-count");
const outputCount = document.querySelector(".output-count");
```

Next, we use the [EventTarget.addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) method to listen to two sets of events:

- `submit` events on the `<form>` element; when the submit button is clicked, the `handleSubmission()` function is called.
- `input` events on the `<textarea>` element; when the current `<textarea>` value is changed, the `updateInputCount()` function is called.

```js live-sample___summarizer-example
form.addEventListener("submit", handleSubmission);
textarea.addEventListener("input", updateInputCount);
```

The `updateInputCount()` function, defined next, sets the first `<output>` element's [textContent](Web-API-Node-textContent--bc984df7ef.md) to a string containing the length of the `<textarea>` value. We also define a counterpart `displayOutputCount()` function that does the same thing for the second `<output>` element. This isn't called until near the end of the `handleSubmission()` function, after the summary has been returned.

```js live-sample___summarizer-example
function updateInputCount() {
  inputCount.textContent = `Input character count: ${textarea.value.length}`;
}

function displayOutputCount() {
  outputCount.textContent = `Output summary character count: ${summaryOutput.textContent.length}`;
}
```

Now we define the `handleSubmission()` function itself. After preventing the default form submission, we create a new [FormData](Web-API-FormData--8065b9d797.md) object instance containing all our `<form>` data name/value pairs. We then run some data validation tests, checking whether the `<textarea>` content (`summaryText`) is empty or too short to waste cycles on, and printing an error message inside the summary output `<p>` if so.

Provided the text passed the tests, we create a `Summarizer` object using the `create()` method, passing it a `sharedContext` string and the `type` (`summaryType`) and `length` (`summaryLength`) values selected in the form. We then set the output summary `<p>` and `<output>` to "pending" messages and disable the `<submit>` button while we run the `summarize()` operation.

After the `summary` value is successfully returned, we set it as the output summary `<p>` element's `textContent`, call `displayOutputCount()` to display the output character count in the second `<output>` element, and reenable the submit `<button>`.

```js live-sample___summarizer-example
async function handleSubmission(e) {
  e.preventDefault();
  const formData = new FormData(form);

  if (formData.get("summaryText") === "") {
    summaryOutput.innerHTML = `<span class="error">No text entered to summarize!</span>`;
    return;
  } else if (formData.get("summaryText").length < 100) {
    summaryOutput.innerHTML = `<span class="error">I'm not trying to summarize something that short!</span>`;
    return;
  }
  summaryOutput.innerHTML = "";

  try {
    const summarizer = await Summarizer.create({
      sharedContext:
        "A general summary to help a user decide if the text is worth reading",
      type: formData.get("summaryType"),
      length: formData.get("summaryLength"),
    });

    summaryOutput.textContent = "...generating summary...";
    outputCount.textContent = "Output summary character count: -";
    submitBtn.disabled = true;

    const summary = await summarizer.summarize(formData.get("summaryText"));

    summaryOutput.textContent = summary;
    displayOutputCount();
    submitBtn.disabled = false;
  } catch (e) {
    summaryOutput.innerHTML = `<span class="error">${e}</span>`;
  }
}
```

The final step is to call the `updateInputCount()` function at the top level of the script, to ensure that the first `<output>` element containing the input count always displays the correct value on page load.

```js live-sample___summarizer-example
updateInputCount();
```

### Result

The rendered example looks like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Summarizer_API/Using)

Try entering a body of text into the "Input" `<textarea>` then pressing the submit button to generate an AI-generated summary. The text from your favorite Wikipedia page would be ideal. Try generating multiple summaries with different option combinations, to see how they affect the output.

## See also

- [Web AI demos](https://chrome.dev/web-ai-demos/) on chrome.dev
