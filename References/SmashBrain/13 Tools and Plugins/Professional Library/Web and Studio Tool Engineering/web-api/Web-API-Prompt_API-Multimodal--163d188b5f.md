---
title: MDN — Multimodal prompts
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Prompt_API/Multimodal
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 40229fc1fac9ae6bf84e2bf18b5e864666cea2b4d4e0ff516d328c83a522fee2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 764
---

# MDN — Multimodal prompts

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Transient activation](../glossary/Glossary-Transient_activation--246fe34a03.md) · [AudioBuffer](Web-API-AudioBuffer--820829ed03.md) · [Blob](Web-API-Blob--ebae84163e.md) · [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md) · [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md) · [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Prompt_API/Multimodal) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/prompt_api/multimodal/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/prompt_api/multimodal/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — Prompt API](https://developer.mozilla.org/en-US/docs/Web/API/Prompt_API/Multimodal)

The [Prompt API](Web-API-Prompt_API--7c595ca0cc.md) accepts multimodal inputs, including image and audio content. This article looks at how to handle multimodal inputs in your app.

## Specifying expected input types

To declare that you want to use image and/or audio inputs in your session, you need to include them in the `expectedInputs` option of the [create()](Web-API-LanguageModel-create_static--bb7f346fde.md) method:

```js
return await LanguageModel.create({
  expectedInputs: [
    { type: "text", languages: ["en"] },
    { type: "image" },
    { type: "audio" },
  ],
  expectedOutputs: [{ type: "text", languages: ["en"] }],
});
```

## Providing multimodal input data

When providing multimodal inputs — for example in a [prompt()](Web-API-LanguageModel-prompt--92deeef642.md), [promptStreaming()](Web-API-LanguageModel-promptStreaming--9b3ad9eb45.md), or [append()](Web-API-LanguageModel-append--ebd775d1b9.md) call, or in the [`initialPrompts`](Web-API-LanguageModel-create_static--bb7f346fde.md) option of a `create()` call — you need to specify the correct data `type` in your input objects, and point to the data source in your `value` properties.

The following example passes three `user` inputs into a `prompt()` call, one of each type — `text`, `image`, and `audio`.

```js
const response = await session.prompt([
  {
    role: "user",
    content: [
      { type: "text", value: "Describe my image and audio:" },
      { type: "image", value: imgElem },
      { type: "audio", value: audioBuffer },
    ],
  },
]);
```

## What data types are accepted?

The Prompt API accepts several different formats for audio and image data:

- Audio:
  - [AudioBuffer](Web-API-AudioBuffer--820829ed03.md)
  - [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md)
  - [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md)
  - [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)
  - [Blob](Web-API-Blob--ebae84163e.md)
- Image:
  - [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md)
  - [SVGImageElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGImageElement)
  - [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) (uses the frame at the current `<video>` position)
  - [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md)
  - [ImageBitmap](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmap)
  - [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md)
  - [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md)
  - [Blob](Web-API-Blob--ebae84163e.md)
  - [ImageData](Web-API-ImageData--97303801ed.md)

## Complete example

Let's look at a multimodal example, which allows you to select a local image file and have the API describe it for you.

The overall app structure is very similar to examples in previous guides. We won't walk through all the code exhaustively; instead, we'll just explain the most relevant parts. To check out the complete codebase in more detail, press the "Play" button in the [rendered live output](#result) to open the full code in MDN Playground.

### HTML

The file to describe is chosen using an [`<input type="file">`](../web-html/Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md) element. The API's image description is output to a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element. We also include an [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element to display the chosen image.

```html live-sample___multimodal
<h1>Prompt API demo</h1>
<p>
  <strong>Focus the demo window, then press a key to start the app</strong>.
  This demo loads an image from your local filesystem, and then uses the Prompt
  API to describe it. First released in Chrome 148.
</p>

<h2>Input</h2>

<section>
  <form>
    <div>
      <label for="url">Choose image from your local files:</label>
      <input type="file" id="inputElem" accept="image/*" />
    </div>
    <button type="submit" id="submit">Submit query</button
    ><button type="button" id="abort">Abort query</button>
  </form>
  <img />
</section>

<h2>Output</h2>

<p class="prompt-output"></p>
```

```css hidden live-sample___multimodal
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

section {
  display: flex;
  gap: 10px;
}

form {
  flex: 1;
}

img {
  display: block;
  flex: 1;
  max-width: 300px;
  border: 1px solid #999999;
}

form div {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-bottom: 20px;
}

input,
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

### JavaScript

We create a `session` variable to hold our session. Because using the API requires [transient activation](../glossary/Glossary-Transient_activation--246fe34a03.md), we populate `session` inside a `keydown` event handler on the demo window. When the user focuses the demo and presses a key, we first check whether the API is supported; if not, we print a non-support message. If support is available, we check whether `session` already has a value assigned (we don't want to create a new session each time). If not, we run the `init()` function.

```js hidden live-sample___multimodal
const form = document.querySelector("form");
const inputElem = document.querySelector("input");
const submitBtn = document.querySelector("#submit");
const abortBtn = document.querySelector("#abort");
abortBtn.disabled = true;
submitBtn.disabled = true;
inputElem.disabled = true;
const promptOutput = document.querySelector(".prompt-output");
const imgElem = document.querySelector("img");
```

```js live-sample___multimodal
let session;
window.addEventListener("keydown", () => {
  if (!("LanguageModel" in window)) {
    promptOutput.innerHTML = `<span class="error">Your browser doesn't support the Prompt API!</span>`;
  } else if (!session) {
    init();
  }
});
```

The `init()` function generates a `LanguageModel` instance using the custom `getSession()` function.

Provided generation is successful, we assign the resulting `LanguageModel` instance to the `session` variable, print a success message to the output `<p>`, enable the `<input>` so that images can be chosen, and assign event listeners to update the UI when a new image is chosen in the file picker, and handle submission of a prompt query.

```js live-sample___multimodal
async function init() {
  session = await getSession();
  if (!session) return;
  promptOutput.textContent = `Session created.`;
  inputElem.disabled = false;
  inputElem.addEventListener("change", getImage);
  form.addEventListener("submit", handleSubmission);
}
```

The `getSession()` function works the same as in other examples ([`getSession()` is explained here](Web-API-Prompt_API-Using--cffba91e7a.md)), except that we include `image` in our `expectedInputs` option as well as `text`:

```js
return await LanguageModel.create({
  expectedInputs: [{ type: "text", languages: ["en"] }, { type: "image" }],
  expectedOutputs: [{ type: "text", languages: ["en"] }],
});
```

The `getImage()` function first checks whether a file is chosen in the `<input type="file">` picker. If not, we print a suitable error to the output `<p>` and then `return`. At the end of the function body, we set the `<img>` element's `src` attribute to an object URL created from the file selected in the file picker, so that the image will be displayed in the UI.

Above that, we add two event listeners to the `<img>`:

- If an `error` event fires on the `<img>`, we print a suitable error to the output `<p>` and then `return`.
- If a `load` event fires on the `<img>`, we print a success message to the output `<p>` to tell the user the app is ready to query the image, and then enable the submit `<button>` so the query can be submitted.

```js live-sample___multimodal
function getImage() {
  const file = inputElem.files[0];
  if (!file) {
    promptOutput.innerHTML = `<span class="error">No file selected!</span>`;
    return;
  }

  imgElem.addEventListener("error", () => {
    promptOutput.innerHTML = `<span class="error">Image not loaded!</span>`;
  });

  imgElem.addEventListener("load", () => {
    promptOutput.innerHTML = "Image query ready to submit!";
    submitBtn.disabled = false;
  });

  imgElem.src = URL.createObjectURL(file);
}
```

The `handleSubmission()` function uses the same flow as previous examples to prompt the language model and retrieve its output ([see explanation](Web-API-Prompt_API-Using--cffba91e7a.md)). The main difference is that in the `prompt()` call inputs, we first ask the API to describe the image, and then pass it a reference to the `<img>` element itself.

```js live-sample___multimodal
async function handleSubmission(e) {
  e.preventDefault();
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

    const response = await session.prompt(
      [
        {
          role: "user",
          content: [
            { type: "text", value: "Please describe the following image:" },
            { type: "image", value: imgElem },
          ],
        },
      ],
      {
        signal: controller.signal,
      },
    );

    promptOutput.textContent = response;

    submitBtn.disabled = false;
    abortBtn.disabled = true;
    console.log(`${session.contextUsage}/${session.contextWindow}`);
  } catch (e) {
    promptOutput.innerHTML = `<span class="error">${e}</span>`;
    submitBtn.disabled = true;
    abortBtn.disabled = false;
  }
}
```

```js hidden live-sample___multimodal
async function getSession() {
  const availability = await LanguageModel.availability({
    expectedInputs: [{ type: "text", languages: ["en"] }, { type: "image" }],
    expectedOutputs: [{ type: "text", languages: ["en"] }],
  });
  if (availability === "unavailable") {
    promptOutput.textContent = "Language model not available.";
    return undefined;
  } else if (availability === "available") {
    return await LanguageModel.create({
      expectedInputs: [{ type: "text", languages: ["en"] }, { type: "image" }],
      expectedOutputs: [{ type: "text", languages: ["en"] }],
    });
  }
  return await LanguageModel.create({
    expectedInputs: [{ type: "text", languages: ["en"] }, { type: "image" }],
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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Prompt_API/Multimodal)

Focus the embedded demo window and press a key on your keyboard to start the app, then select an image using the file picker. When the image loads, press the "Submit query" button. After a short wait, the API's description of the image should appear in the output `<p>`.

## See also

- [MediaRecorder + Audio Prompt API demo](https://chrome.dev/web-ai-demos/mediarecorder-audio-prompt/) on chrome.dev (2026)
- [Prompt API with image input demo](https://chrome.dev/web-ai-demos/canvas-image-prompt/) on chrome.dev (2026)
