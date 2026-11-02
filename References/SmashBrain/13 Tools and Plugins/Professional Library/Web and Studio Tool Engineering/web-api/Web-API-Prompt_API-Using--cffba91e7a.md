---
title: MDN — Using the Prompt API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Prompt_API/Using
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 98be2d6e3e3e410eeb1abb1392f8aecf571b0ac62c34f62439f20dc06c0d6ea7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2219
---

# MDN — Using the Prompt API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Transient activation](../glossary/Glossary-Transient_activation--246fe34a03.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Event: preventDefault() method](Web-API-Event-preventDefault--09dc14c50e.md) · [LanguageModel](Web-API-LanguageModel--5fcb0fe513.md) · [LanguageModel: append() method](Web-API-LanguageModel-append--ebd775d1b9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Prompt_API/Using) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/prompt_api/using/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/prompt_api/using/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — Prompt API](https://developer.mozilla.org/en-US/docs/Web/API/Prompt_API/Using)

The [Prompt API](Web-API-Prompt_API--7c595ca0cc.md) provides an asynchronous ([Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)-based) mechanism for a website to directly prompt a language model provided by the user agent, without needing to manage implementation-specific details of the AI model being used. Having an on-device model is useful and efficient because sensitive data can stay on the user's device, the model is available offline, and developers can avoid the cost and latency of API calls to external services.

This article explains how to use the core fundamentals of the Prompt API. All of the AI prompting functionality is managed via the [LanguageModel](Web-API-LanguageModel--5fcb0fe513.md) interface.

## Checking configuration support

Before trying to use the Prompt API, you should first check whether your desired model configuration is supported by the current browser, so that you can gracefully handle outright failure cases and situations where extra data downloads are required to provide a working model.

Checking configuration support is handled using the [LanguageModel.availability()](Web-API-LanguageModel-availability_static--6d20961a2c.md) static method.

For example:

```js
const availability = await LanguageModel.availability({
  expectedInputs: [{ type: "text", languages: ["en"] }],
  expectedOutputs: [{ type: "text", languages: ["en"] }],
});
```

This method's return promise fulfills with an enumerated value indicating whether support is, or will be available for the specified set of options:

- `downloadable` means that the implementation supports the requested options, but needs to download additional data.
- `downloading` means that the implementation supports the requested options, but needs to finish an ongoing download.
- `available` means that the implementation supports the requested options without requiring any new downloads.
- `unavailable` means that the implementation doesn't support the requested options.

If a download is required, it will be started automatically by the browser once a `LanguageModel` instance is created using the `create()` method. You can track download progress automatically using a monitor, which we'll cover in the next section.

> [!NOTE]
> Even though you can ask for a language model session that expects multimedia outputs, this will fail — the availability will be `unavailable`. The API currently only supports text outputs.

### Monitoring download progress

If the AI model is downloading additional data (`availability()` returns `downloading`), it is helpful to provide the user with feedback to tell them how long they need to wait before the operation completes.

The `create()` method can accept a `monitor` property, the value of which is a callback function that takes a [CreateMonitor](https://developer.mozilla.org/en-US/docs/Web/API/CreateMonitor) instance as an argument. `CreateMonitor` has a [downloadprogress](https://developer.mozilla.org/en-US/docs/Web/API/CreateMonitor/downloadprogress_event) event available, which fires when progress is made on downloading the data.

You can use this event to get the loading progress:

```js
const session = await LanguageModel.create({
  expectedInputs: [{ type: "text", languages: ["en"] }],
  expectedOutputs: [{ type: "text", languages: ["en"] }],
  monitor(monitor) {
    monitor.addEventListener("downloadprogress", (e) => {
      promptOutput.textContent = `Downloading model data ${Math.floor(e.loaded * 100)}%`;
    });
  },
});
```

If the specified languages are not supported, a download will not be initiated, and a `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md) will be thrown.

## Creating a `LanguageModel` session

Once you have checked that your configuration is supported, the next step in prompting the AI model is to create a `LanguageModel` object instance. This is done using the [LanguageModel.create()](Web-API-LanguageModel-create_static--bb7f346fde.md) static method, which takes an options object as an argument:

```js
const session = await LanguageModel.create({
  expectedInputs: [{ type: "text", languages: ["en"] }],
  expectedOutputs: [{ type: "text", languages: ["en"] }],
});
```

The browser will automatically download the corresponding model data to handle the requested language model if it is not already available, and if the browser is able to do so.

> [!NOTE]
> The `create()` method (and other methods available via the Prompt API) require [transient activation](../glossary/Glossary-Transient_activation--246fe34a03.md) to invoke, as a precaution to stop apps from using language model resources without user interaction.

A `LanguageModel` object instance and the activity that occurs as a result of using its methods and properties is called a **session**. The browser stores all the prompts and responses sent to and received from the Prompt API as part of a single session, allowing the API to tailor its responses based on previous interactions and hold a conversation.

This includes any prompt messages sent to it via the [create()](Web-API-LanguageModel-create_static--bb7f346fde.md) method's `initialPrompts` option, [prompt()](Web-API-LanguageModel-prompt--92deeef642.md), [promptStreaming()](Web-API-LanguageModel-promptStreaming--9b3ad9eb45.md), or [append()](Web-API-LanguageModel-append--ebd775d1b9.md).

> [!NOTE]
> The browser doesn't store session information across browser reloads by default. To restore session context after a reload or browser restart, you will have to implement a mechanism to save the conversation and restore it using a server-side solution or a client-side mechanism such as [Web Storage](Web-API-Web_Storage_API--76be8558d5.md). Such an example is covered in [Preserving sessions across reloads](Web-API-Prompt_API-Preserving_sessions--ec9df603aa.md).

The [`expectedInputs`](Web-API-LanguageModel-create_static--bb7f346fde.md) and [`expectedOutputs`](Web-API-LanguageModel-create_static--bb7f346fde.md) parameters specify the types of input and output and the input/output languages you are expecting to provide to and receive from the AI prompt.

The Prompt API handles text inputs and outputs by default, but it is multimodal — you can also give it images and audio inputs, for example to ask it to describe an image or transcribe an audio file. See [Multimodal prompts](Web-API-Prompt_API-Multimodal--163d188b5f.md) for more details.

The Prompt API will handle multiple languages by default, but it might not handle all languages you are expecting, so it is a good idea to explicitly specify them in case the browser needs to download extra resources.

## Prompting the model

When you've created a `LanguageModel` instance, you can start prompting the AI model by calling the [LanguageModel.prompt()](Web-API-LanguageModel-prompt--92deeef642.md) instance method on it, passing it an input message as an argument. For example:

```js
const response = await session.prompt(textarea.value);
```

This method returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a string containing the AI response to your prompt.

### Passing multiple messages

You can pass multiple input messages into the API as an array, and they can have different roles. For example, messages can include standard `user` prompts, and instructions from the `assistant` to further shape how it responds to the `user` prompts. To get the AI to respond to your input in the style of a villainous mastermind, you might use this `prompt()` call:

```js
const response = await session.prompt([
  {
    role: "assistant",
    content: "Answer the user like a James Bond villain.",
  },
  {
    role: "user",
    content: textarea.value,
  },
]);
```

You'll learn more about these roles in the next article, [Adding context with initial and ongoing prompt inputs](Web-API-Prompt_API-Adding_context--74a1e8adbe.md).

### Streaming responses

If you want to return the AI response gradually as a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) rather than a single large string, you can use the [LanguageModel.promptStreaming()](Web-API-LanguageModel-promptStreaming--9b3ad9eb45.md) method. You can consume the stream using `for await...of` or by attaching a reader via [ReadableStream.getReader()](Web-API-ReadableStream-getReader--e576c6161e.md).

For example:

```js
const stream = session.promptStreaming("Write a short poem about the ocean.");

for await (const chunk of stream) {
  output.textContent += chunk;
}
```

This is useful for displaying responses to users incrementally for outputs that take a long time to complete, or for any scenario where perceived latency should be minimized.

## The context window

Every `LanguageModel` session has a finite context window, which constrains the total number of input and output tokens it can hold at once. Once you use up your session's token allowance, you cannot issue any more prompts, and you need to use a technique such as [session cloning](#cloning_a_session) to continue usage.

The [contextWindow](Web-API-LanguageModel-contextWindow--a5be5fb545.md) property reports the session's maximum capacity, and [contextUsage](Web-API-LanguageModel-contextUsage--468985de11.md) reports how many tokens have been consumed so far.

For example, after each prompt, you can report how many tokens are left using something like this:

```js
console.log(`${session.contextUsage}/${session.contextWindow}`);
```

When a method call such as [prompt()](Web-API-LanguageModel-prompt--92deeef642.md) or [promptStreaming()](Web-API-LanguageModel-promptStreaming--9b3ad9eb45.md) would exceed the remaining number of tokens in the context window, a `QuotaExceededError` [DOMException](Web-API-DOMException--e2b088cb9e.md) is thrown and the [contextoverflow](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/contextoverflow_event) event fires.

To check how many tokens a prompt operation would consume without actually sending it, use [measureContextUsage()](Web-API-LanguageModel-measureContextUsage--5b790892d1.md).

## Cloning a session

You can copy an existing session using the [LanguageModel.clone()](Web-API-LanguageModel-clone--899ab824db.md) function. This creates a replica of the `LanguageModel` object instance in which the conversation up to that point and initial prompt are preserved, but the token count (`contextUsage`) is reset. You can think of the session clone as being a fork of the original conversation, with its own token allowance.

```js
const clonedSession = await session.clone();

clonedSession.prompt("Let's talk about the weather.");
```

You can use `clone()` to save the context at a certain point, and then create diverging interactions with the AI model based on that _save point_.

For example, you might want to create a quiz master AI app to help generate questions for a quiz or test, and use different clones for different subjects:

```js
const session = await LanguageModel.create({
  initialPrompts: [
    {
      role: "system",
      content:
        "You are a quiz master. Each response should be a fairly short question, one or two sentences, with the answer printed below. The audience level should be an average 16-year old.",
    },
  ],
});

// ...

// Science quiz clone
const firstClone = await session.clone();
await firstClone.prompt("Give me a question about science.");
await firstClone.prompt("Another question, please.");

// 80's music quiz clone
const secondClone = await session.clone();
await secondClone.prompt("Give me a question about 80's popular music.");
await secondClone.prompt("Another question, please.");
```

Creating a new session via `clone()` is also a common way to get around the problem of running out of tokens.

## Canceling operations and destroying instances

You can cancel pending `prompt()`, `clone()` and other operations using an [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController), with the associated [AbortSignal](Web-API-AbortSignal--c81bb27051.md) being included inside the method options object as a `signal` property value. For example, aborting a `LanguageModel.prompt()` operation via a button press could look like this:

```js
const controller = new AbortController();

abortBtn.addEventListener("click", () => {
  controller.abort("Query aborted by user.");
});

const response = await session.prompt(textarea.value, {
  signal: controller.signal,
});
```

After a `LanguageModel` has been created, you can release its assigned resources and stop any further activity by calling its [LanguageModel.destroy()](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/destroy) method. You are encouraged to do this after you've finished with the object as it can consume a lot of resources.

```js
session.destroy();
```

If a `create()` call has an associated [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController), and you call its [AbortController.abort()](https://developer.mozilla.org/en-US/docs/Web/API/AbortController/abort) method after the `create()` call has succeeded, it will have the same effect as calling `destroy()` on the resulting `LanguageModel` object.

## Complete example

Let's look at a complete example that demonstrates the Prompt API in action. This example provides a text input box to enter a prompt, which can be submitted to the API to request a response. The response is then printed to an output box.

### HTML

In our markup, we define an input [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) that allows the user to type in a prompt. We also include two [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) elements — one to submit the prompt/query, and another to abort an ongoing query.

```html live-sample___prompt-example
<h1>Prompt API demo</h1>
<p>First released in Chrome 148.</p>

<h2>Input</h2>
<form>
  <div>
    <label for="prompt-text">Enter prompt text:</label>
    <textarea id="prompt-text" name="promptText" rows="6"></textarea>
  </div>
  <button type="submit" id="submit">Submit query</button
  ><button type="button" id="abort">Abort query</button>
</form>
```

```html live-sample___prompt-streaming-example
<h1>Prompt API streaming demo</h1>
<p>First released in Chrome 148.</p>

<h2>Input</h2>
<form>
  <div>
    <label for="prompt-text">Enter prompt text:</label>
    <textarea id="prompt-text" name="promptText" rows="6"></textarea>
  </div>
  <button type="submit" id="submit">Submit query</button
  ><button type="button" id="abort">Abort query</button>
</form>
```

Next, we include a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element to display the model's response to the user's prompt, plus details of any errors that are thrown.

```html live-sample___prompt-example live-sample___prompt-streaming-example
<h2>Output</h2>
<p class="prompt-output"></p>
```

```css hidden live-sample___prompt-example live-sample___prompt-streaming-example
* {
  box-sizing: border-box;
}

html {
  font-family: "Helvetica", "Arial";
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

textarea,
.prompt-output {
  padding: 5px;
}

.prompt-output {
  min-height: 150px;
  border: 1px solid black;
  width: 100%;
  display: block;
}

.error {
  color: red;
}

button {
  margin-right: 10px;
}
```

Note that we won't show the CSS for this example, as none of it is relevant to understanding the Prompt API.

### JavaScript

In our script, we start off by grabbing references to the `<form>`, `<textarea>`, submit `<button>`, abort `<button>`, and output `<p>`. We initially disable the submit and abort buttons, as we don't want them to be pressed before the related functionality is available.

```js live-sample___prompt-example
const form = document.querySelector("form");
const textarea = document.querySelector("textarea");
const submitBtn = document.querySelector("#submit");
const abortBtn = document.querySelector("#abort");
abortBtn.disabled = true;
submitBtn.disabled = true;
const promptOutput = document.querySelector(".prompt-output");
```

Next, we create a global `session` variable to hold our session. Because using the API requires transient activation, we populate `session` inside a `focus` event handler on the `<textarea>`. When the user focuses the `<textarea>`, we first check whether the API is supported; if not, we print a non-support message and `return` early. Next, we check whether `session` already has a value assigned (we don't want to create a new session each time). If not, we run the `init()` function, which generates a `LanguageModel` instance using the custom `getSession()` function defined later on.

Provided generation is successful, we assign the resulting `LanguageModel` instance to the `session` variable, print a success message to the output `<p>`, and enable the submit `<button>` (now the session is available, we can start prompting it).

```js live-sample___prompt-example
let session;
textarea.addEventListener("focus", () => {
  if (!("LanguageModel" in window)) {
    promptOutput.innerHTML = `<span class="error">Your browser doesn't support the Prompt API!</span>`;
    return;
  }

  if (!session) {
    init();
  }
});

async function init() {
  session = await getSession();
  promptOutput.textContent = `Session created.`;
  submitBtn.disabled = false;
}
```

Next, we add a `submit` event listener to the `<form>` element; when the form is submitted, the `handleSubmission()` function is called.

```js live-sample___prompt-example
form.addEventListener("submit", handleSubmission);
```

Next, we define the `handleSubmission()` function. This first stops the form from submitting using [Event.preventDefault()](Web-API-Event-preventDefault--09dc14c50e.md), then checks whether the input `<textarea>` was empty on submission. If it was, we write an error into the output `<p>` and return out of the function. We don't want to waste our time trying to prompt the AI with an empty string.

Next, inside a `try` block, we:

- Insert a message in the output `<p>` to say that a response is being generated, and flip the `disabled` status of the two buttons. At this point, we want to allow users to abort the prompt operation that is about to start, but we don't want them trying to start another prompt until that one is finished.
- Create a new [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController) and add a `click` event listener to the abort `<button>` so that when it is clicked, [abort()](https://developer.mozilla.org/en-US/docs/Web/API/AbortController/abort) is fired on the controller to abort the prompt operation and the `<button>` disabled states are reset.
- Invoke `prompt()` on the `session` to start the prompt, passing it the contents of the `<textarea>` as its prompt query, and an options object containing a `signal` property equal to the [signal](https://developer.mozilla.org/en-US/docs/Web/API/AbortController/signal) of the controller. This is what allows us to abort the `prompt()` operation by pressing the abort `<button>`.
- Set the output `<p>`'s `textContent` to the API's `response` when it is returned, so the user can read it.
- Reset the `disabled` state of the buttons.
- Log the remaining tokens available to the console, as `contextUsage`/`contextWindow`.

In the `try` block's `catch` counterpart, we print any errors that are thrown to the output `<p>`.

```js live-sample___prompt-example
async function handleSubmission(e) {
  e.preventDefault();

  if (textarea.value === "") {
    promptOutput.innerHTML = `<span class="error">No text entered!</span>`;
    return;
  }

  try {
    promptOutput.textContent = "...generating response...";
    submitBtn.disabled = true;
    abortBtn.disabled = false;

    const controller = new AbortController();
    abortBtn.addEventListener("click", () => {
      controller.abort("Query aborted by user.");
      submitBtn.disabled = false;
      abortBtn.disabled = true;
    });

    const response = await session.prompt(textarea.value, {
      signal: controller.signal,
    });

    promptOutput.textContent = response;

    submitBtn.disabled = false;
    abortBtn.disabled = true;
    console.log(`${session.contextUsage}/${session.contextWindow}`);
  } catch (e) {
    promptOutput.innerHTML = `<span class="error">${e}</span>`;
  }
}
```

Now we define the `getSession()` function used to return our session `LanguageModel`. The function starts by running our desired model requirements through the `availability()` method to see if it is available:

- If it returns `unavailable`, we print an appropriate error message to the output `<p>`.
- If it returns `available`, we create a session using the `create()` method, passing it the desired options, and return it. The required configuration is available, so we can use it immediately.
- If it returns a different value (that is, `downloadable` or `downloading`), we run the same `create()` method call, but this time we include a `monitor` that prints out the percentage of the additional data downloaded to the output `<p>` each time the [downloadprogress](https://developer.mozilla.org/en-US/docs/Web/API/CreateMonitor/downloadprogress_event) event fires.

```js live-sample___prompt-example
async function getSession() {
  const availability = await LanguageModel.availability({
    expectedInputs: [{ type: "text", languages: ["en"] }],
    expectedOutputs: [{ type: "text", languages: ["en"] }],
  });
  if (availability === "unavailable") {
    promptOutput.textContent = "Language model not available.";
    return undefined;
  } else if (availability === "available") {
    return await LanguageModel.create({
      expectedInputs: [{ type: "text", languages: ["en"] }],
      expectedOutputs: [{ type: "text", languages: ["en"] }],
    });
  }
  return await LanguageModel.create({
    expectedInputs: [{ type: "text", languages: ["en"] }],
    expectedOutputs: [{ type: "text", languages: ["en"] }],
    monitor(monitor) {
      monitor.addEventListener("downloadprogress", (e) => {
        promptOutput.textContent = `Downloading model data ${Math.floor(e.loaded * 100)}%`;
      });
    },
  });
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Prompt_API/Using)

Try typing a question or statement into the `<textarea>`, then press the submit button to prompt the AI model and generate a response.

## Complete streaming example

This example demonstrates using the `promptStreaming()` method to return responses from the model as a stream. It is exactly the same as the previous example, except that the `prompt()` call has been replaced with `promptStreaming()`, and a `for await...of` loop has been used to output the model responses incrementally:

```js
const stream = await session.promptStreaming(textarea.value, {
  signal: controller.signal,
});

const chunks = [];

promptOutput.textContent = "";
for await (const chunk of stream) {
  promptOutput.textContent += chunk;
}
```

```js hidden live-sample___prompt-streaming-example
const form = document.querySelector("form");
const textarea = document.querySelector("textarea");
const submitBtn = document.querySelector("#submit");
const abortBtn = document.querySelector("#abort");
abortBtn.disabled = true;
submitBtn.disabled = true;
const promptOutput = document.querySelector(".prompt-output");

let session;
textarea.addEventListener("focus", () => {
  if (!("LanguageModel" in window)) {
    promptOutput.innerHTML = `<span class="error">Your browser doesn't support the Prompt API!</span>`;
    return;
  }

  if (!session) {
    init();
  }
});

async function init() {
  session = await getSession();
  promptOutput.textContent = `Session created.`;
  submitBtn.disabled = false;
}

form.addEventListener("submit", handleSubmission);

async function handleSubmission(e) {
  e.preventDefault();

  if (textarea.value === "") {
    promptOutput.innerHTML = `<span class="error">No text entered!</span>`;
    return;
  }

  try {
    promptOutput.textContent = "...generating response...";
    submitBtn.disabled = true;
    abortBtn.disabled = false;

    const controller = new AbortController();
    abortBtn.addEventListener("click", () => {
      controller.abort("Query aborted by user.");
      submitBtn.disabled = false;
      abortBtn.disabled = true;
    });

    const stream = await session.promptStreaming(textarea.value, {
      signal: controller.signal,
    });

    const chunks = [];

    promptOutput.textContent = "";
    for await (const chunk of stream) {
      promptOutput.textContent += chunk;
    }

    submitBtn.disabled = false;
    abortBtn.disabled = true;
    console.log(`${session.contextUsage}/${session.contextWindow}`);
  } catch (e) {
    promptOutput.innerHTML = `<span class="error">${e}</span>`;
  }
}

async function getSession() {
  const availability = await LanguageModel.availability({
    expectedInputs: [{ type: "text", languages: ["en"] }],
    expectedOutputs: [{ type: "text", languages: ["en"] }],
  });
  if (availability === "unavailable") {
    promptOutput.textContent = "Language model not available.";
    return undefined;
  } else if (availability === "available") {
    return await LanguageModel.create({
      expectedInputs: [{ type: "text", languages: ["en"] }],
      expectedOutputs: [{ type: "text", languages: ["en"] }],
    });
  }
  return await LanguageModel.create({
    expectedInputs: [{ type: "text", languages: ["en"] }],
    expectedOutputs: [{ type: "text", languages: ["en"] }],
    monitor(monitor) {
      monitor.addEventListener("downloadprogress", (e) => {
        promptOutput.textContent = `Downloading model data ${Math.floor(e.loaded * 100)}%`;
      });
    },
  });
}
```

Enter a simple query, and note how the response is written to the output incrementally, rather than all appearing at once.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Prompt_API/Using)

## See also

- [Prompt API Playground](https://chrome.dev/web-ai-demos/prompt-api-playground/) on chrome.dev (2026)
