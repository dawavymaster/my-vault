---
title: 'MDN — LanguageModel: promptStreaming() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/promptStreaming
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 45b825a38a67a327a207c95e1bb67d8f543547e3c946bbdf79dab5c574334061
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 827
---

# MDN — LanguageModel: promptStreaming() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [LanguageModel](Web-API-LanguageModel--5fcb0fe513.md) · [LanguageModel: append() method](Web-API-LanguageModel-append--ebd775d1b9.md) · [LanguageModel: clone() method](Web-API-LanguageModel-clone--899ab824db.md) · [LanguageModel: contextWindow property](Web-API-LanguageModel-contextWindow--a5be5fb545.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/promptStreaming) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/languagemodel/promptstreaming/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/languagemodel/promptstreaming/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.LanguageModel.promptStreaming`

## Reference text

*[secure context required]*

The **`promptStreaming()`** method of the [LanguageModel](Web-API-LanguageModel--5fcb0fe513.md) interface sends input to the language model and returns a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) that delivers the model's response incrementally as it is generated.

This is useful for displaying responses to users incrementally for outputs that take a long time to complete, or for any scenario where perceived latency should be minimized. Consume the stream using `for await...of` or by attaching a reader via [ReadableStream.getReader()](Web-API-ReadableStream-getReader--e576c6161e.md).

## Syntax

```js-nolint
promptStreaming(input)
promptStreaming(input, options)
```

### Parameters

- `input`
  - : The content to prompt the model with. This is either:
    - A string — Shorthand for a single textual message.
    - An array of objects, each representing a single message in a conversation with a language model.
      Objects may have the following properties:
      - `role`
        - : A string indicating the point of view the message is phrased from. Must be one of:
          - `system`
            - : A system-level instruction that guides the model's overall behavior. This must be the first instruction passed to the model.
          - `user`
            - : A message from the user, which the API should respond to.
          - `assistant`
            - : An input that provides context for the AI assistant, such as its persona or the format of its responses. Such messages mainly serve to provide context/history, and further shape how the model responds.
      - `content`
        - : A string representing a textual prompt, or an array of objects. Each object includes the following properties:
          - `type`
            - : An enumerated value representing the type of content. This can be one of:
              - `audio`
                - : Audio content.
              - `image`
                - : Image content.
              - `text`
                - : Textual content.
              - `tool-call`
                - : A tool invocation issued by the model.
              - `tool-response`
                - : The result of a tool invocation.
          - `value`
            - : The content of the message. If the `type` is `text`, this is always a string. If the `type` is `audio` or `image`, the `value` can be one of several different object types; see [What data types are accepted?](Web-API-Prompt_API-Multimodal--163d188b5f.md).
      - `prefix` *[optional]*
        - : A boolean, defaulting to `false`. When `true`, the message is treated as a prefix for the model's next generated response rather than a complete turn.
- `options` *[optional]*
  - : Options for creating a prompt. Properties include:
    - `responseConstraint`
      - : An object following the structure defined by [JSON Schema](https://json-schema.org/) defining the precise format the model's output should be delivered in. When provided and `omitResponseConstraintInput` is `false`, any implementation-defined constraint-description message is included in the measurement.
    - `omitResponseConstraintInput`
      - : A boolean; when `true`, the automatic constraint-description message is excluded from the measurement.
    - `signal`
      - : An [AbortSignal](Web-API-AbortSignal--c81bb27051.md) to cancel the operation.

### Return value

A [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) of [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) chunks. Each chunk represents a piece of the model's response as it is generated. The stream closes when generation completes.

### Exceptions

Errors are surfaced as stream errors rather than as rejected promises. Consumers should handle errors using a stream's standard error-handling mechanisms.

- `AbortError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the operation was canceled via the `signal` option.
- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if usage of the method is blocked by a [language-model](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-language-model--8ea82ab97b.md) [Permissions-Policy](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy--b472a318ae.md).
- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if:
    - A message's `role` is `assistant` and its `type` is anything other than `text`.
    - A message's `type` is `text` and its `value` is not a string.
    - The input or output text is in a language the user agent doesn't support for prompting.
    - A message's `type` is `image` or `audio` but the type was not listed in `expectedInputs`, or the `value` is not an [accepted data type](Web-API-Prompt_API-Multimodal--163d188b5f.md).
- `OperationError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the prompt fails for any other reason not listed in the other exception types.
- `QuotaExceededError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the prompt would cause the session's context usage to exceed the model's [LanguageModel.contextWindow](Web-API-LanguageModel-contextWindow--a5be5fb545.md).
- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if:
    - No messages are included in the messages array.
    - A message's `prefix` property is set to `true` and:
      - The message's `role` is not `assistant`.
      - The message is not the last item in the messages array.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if:
    - `omitResponseConstraintInput` is `true` but `responseConstraint` is not provided.
    - A message's `role` is `system` but it was not the first message passed to the context.

## Description

The `promptStreaming()` method adds the provided input to the context window and generates a response. The entire response is receives incrementally as a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md).

To receive the response as one complete string, use [LanguageModel.prompt()](Web-API-LanguageModel-prompt--92deeef642.md) instead. To add content to the context window without generating a response, use [LanguageModel.append()](Web-API-LanguageModel-append--ebd775d1b9.md).

Each call to `promptStreaming()` adds to the session's context. To branch from a given state without affecting the original session, call [LanguageModel.clone()](Web-API-LanguageModel-clone--899ab824db.md).

## Examples

### Streaming a response to the page

This example writes out chunks from a `promptStreaming()` call's [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) as they arrive.

```js
const session = await LanguageModel.create();
const output = document.querySelector("#output");

const stream = session.promptStreaming("Write a short poem about the ocean.");

for await (const chunk of stream) {
  output.textContent += chunk;
}
```

See also [Using the Prompt API > Complete streaming example](Web-API-Prompt_API-Using--cffba91e7a.md).

### Streaming with an abort signal

This example shows how to use an [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController) with `promptStreaming()`.

```js
const controller = new AbortController();
document
  .querySelector("#stop")
  .addEventListener("click", () => controller.abort());

const stream = session.promptStreaming("Tell me a long story.", {
  signal: controller.signal,
});

try {
  for await (const chunk of stream) {
    output.textContent += chunk;
  }
} catch (err) {
  if (err.name === "AbortError") {
    console.log("Streaming was stopped by the user.");
  }
}
```

### Collecting streamed chunks into a single string

In this example, chunks from a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) are collected before the whole stream is written out.

```js
const session = await LanguageModel.create();
const stream = session.promptStreaming("Explain quantum entanglement.");
const chunks = [];

for await (const chunk of stream) {
  chunks.push(chunk);
}

const fullResponse = chunks.join("");
console.log(fullResponse);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/promptStreaming)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/promptStreaming)

## See also

- [LanguageModel.prompt()](Web-API-LanguageModel-prompt--92deeef642.md)
- [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md)
- [Prompt API](Web-API-Prompt_API--7c595ca0cc.md)
- [Using the Prompt API](Web-API-Prompt_API-Using--cffba91e7a.md)
- [Adding context with initial and ongoing prompt inputs](Web-API-Prompt_API-Adding_context--74a1e8adbe.md)
