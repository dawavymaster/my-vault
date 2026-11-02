---
title: 'MDN — LanguageModel: prompt() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/prompt
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a59bab900f76f8e78294caaec65c9a66dabf317fcec597e11cc769a1f7d525d9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 856
---

# MDN — LanguageModel: prompt() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [LanguageModel](Web-API-LanguageModel--5fcb0fe513.md) · [LanguageModel: append() method](Web-API-LanguageModel-append--ebd775d1b9.md) · [LanguageModel: clone() method](Web-API-LanguageModel-clone--899ab824db.md) · [LanguageModel: contextWindow property](Web-API-LanguageModel-contextWindow--a5be5fb545.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/prompt) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/languagemodel/prompt/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/languagemodel/prompt/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.LanguageModel.prompt`

## Reference text

*[secure context required]*

The **`prompt()`** method of the [LanguageModel](Web-API-LanguageModel--5fcb0fe513.md) interface sends input to the language model and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with the model's complete response as a string.

## Syntax

```js-nolint
prompt(input)
prompt(input, options)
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

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) containing the model's complete response.

### Exceptions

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

The `prompt()` method is the primary mechanism for interacting with a language model session. It adds the provided input to the context window and generates a response. The entire response is buffered and returned as a single string when generation completes.

For long responses or streaming use cases, use [LanguageModel.promptStreaming()](Web-API-LanguageModel-promptStreaming--9b3ad9eb45.md) instead to receive the response incrementally. To add content to the context window without generating a response, use [LanguageModel.append()](Web-API-LanguageModel-append--ebd775d1b9.md).

Each call to `prompt()` adds to the session's context. To branch from a given state without affecting the original session, call [LanguageModel.clone()](Web-API-LanguageModel-clone--899ab824db.md).

## Examples

### Basic text prompt

This example shows basic `prompt()` usage with a single user text input.

```js
const session = await LanguageModel.create();
const response = await session.prompt(
  "Summarize the water cycle in one paragraph.",
);
console.log(response);
```

See also [Using the Prompt API > Prompting the model](Web-API-Prompt_API-Using--cffba91e7a.md).

### Multi-turn conversation

```js
const session = await LanguageModel.create();

const reply1 = await session.prompt("My name is Alex.");
console.log(reply1); // "Nice to meet you, Alex!"

const reply2 = await session.prompt("What's my name?");
console.log(reply2); // "Your name is Alex."
```

### Constrained JSON output

The following example shows how to pass JSON to the `responseConstraint` option to specify that you want an array returned by the call to `prompt()`.

```js
const session = await LanguageModel.create();
const raw = await session.prompt("Name three planets in our solar system.", {
  responseConstraint: {
    type: "object",
    properties: {
      planets: {
        type: "array",
        items: { type: "string" },
      },
    },
    required: ["planets"],
  },
});

const { planets } = JSON.parse(raw);
console.log(planets); // ["Mercury", "Venus", "Earth"]
```

See also [Adding context with initial and ongoing prompt inputs > Adding response constraints](Web-API-Prompt_API-Adding_context--74a1e8adbe.md).

### Canceling a prompt

The following example shows how to enable a user to cancel a prompt with a button. It does this by creating an [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController). Its `abort()` is callable from a button's `click` handler. For this to work, a reference to the controller's `signal` property must be passed to `prompt()`.

```js
const controller = new AbortController();

// Select your cancel button from the DOM
const cancelButton = document.querySelector("#btn-cancel");

// Trigger the abort when the user clicks the button
cancelButton.addEventListener("click", () => {
  controller.abort();
});

try {
  const response = await session.prompt("write a very long story.", {
    signal: controller.signal,
  });
  console.log(response);
} catch (err) {
  if (err.name === "AbortError") {
    console.log("prompt was canceled.");
  } else {
    console.error("An unexpected error occurred:", err);
  }
}
```

See also [Using the Prompt API > Canceling operations and destroying instances](Web-API-Prompt_API-Using--cffba91e7a.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/prompt)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/prompt)

## See also

- [LanguageModel.promptStreaming()](Web-API-LanguageModel-promptStreaming--9b3ad9eb45.md)
- [LanguageModel.append()](Web-API-LanguageModel-append--ebd775d1b9.md)
- [Prompt API](Web-API-Prompt_API--7c595ca0cc.md)
- [Using the Prompt API](Web-API-Prompt_API-Using--cffba91e7a.md)
- [Adding context with initial and ongoing prompt inputs](Web-API-Prompt_API-Adding_context--74a1e8adbe.md)
