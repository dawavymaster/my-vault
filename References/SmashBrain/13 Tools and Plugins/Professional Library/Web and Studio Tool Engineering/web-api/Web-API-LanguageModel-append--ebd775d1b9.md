---
title: 'MDN — LanguageModel: append() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/append
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e5e0c8587533030ef1b4ed756cf95c5ec402eda3f7e1564578a20361840e2f59
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 732
---

# MDN — LanguageModel: append() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [LanguageModel](Web-API-LanguageModel--5fcb0fe513.md) · [LanguageModel: contextWindow property](Web-API-LanguageModel-contextWindow--a5be5fb545.md) · [LanguageModel: measureContextUsage() method](Web-API-LanguageModel-measureContextUsage--5b790892d1.md) · [LanguageModel: prompt() method](Web-API-LanguageModel-prompt--92deeef642.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/append) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/languagemodel/append/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/languagemodel/append/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.LanguageModel.append`

## Reference text

*[secure context required]*

The **`append()`** method of the [LanguageModel](Web-API-LanguageModel--5fcb0fe513.md) interface adds content to the session's context window without generating a model response. It returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when the content has been successfully loaded into context. Use this method to preload a context before asking the model a question.

A context may be a document, conversation, history, or background information. You can call the `append()` method at any point during the session's lifetime.

## Syntax

```js-nolint
append(input)
append(input, options)
```

### Parameters

- `input`
  - : The content to append to the context window. This is either:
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
  - : An object representing the options that can be passed. Properties include:
    - `signal`
      - : An [AbortSignal](Web-API-AbortSignal--c81bb27051.md) to cancel the append operation.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with `undefined` when the content has been prefilled into the context window, or rejects with one of the following exception values on failure.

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
  - : Thrown if prefilling fails for any other reason not listed in the other exception types.
- `QuotaExceededError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if appending `input` would cause the session's context usage to exceed the model's [LanguageModel.contextWindow](Web-API-LanguageModel-contextWindow--a5be5fb545.md).
- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if:
    - No messages are included in the messages array.
    - A message's `prefix` property is set to `true` and:
      - The message's `role` is not `assistant`.
      - The message is not the last item in the messages array.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if a message's `role` is `system` but it was not the first message passed to the context.

## Examples

See also [Adding context with initial and ongoing prompt inputs > Appending extra messages to the context](Web-API-Prompt_API-Adding_context--74a1e8adbe.md).

### Append context before prompting

This example shows how to append to a context for the user role before calling `prompt()`.
Note that we can just specify text input (`documentText`) in this case, because `user` is the default role.

```js
const documentText = "This is my important essay...";
const session = await LanguageModel.create();

// Preload the document text into context
await session.append(documentText);

// Now ask questions about the document
const summary = await session.prompt(
  "Summarize the key points of this document.",
);
console.log(summary);
```

### Appending context with an abort signal

An abort signal lets you cancel an append operation. The example below passes an [AbortSignal](Web-API-AbortSignal--c81bb27051.md) to the `signal` member and calls its `abort()` method after 3 seconds.

```js
const controller = new AbortController();
setTimeout(() => controller.abort(), 3000);

try {
  await session.append(
    "Here is some background context for future questions.",
    {
      signal: controller.signal,
    },
  );
  console.log("Context appended successfully.");
} catch (err) {
  if (err.name === "AbortError") {
    console.log("Append was aborted.");
  }
}
```

### Checking context usage after appending

The code below shows how to log the number of tokens used after appending a large amount of context.

```js
const largeDocument = "This is my large body of text...";
const session = await LanguageModel.create();
await session.append(largeDocument);

console.log(
  `Context used: ${session.contextUsage} / ${session.contextWindow} tokens`,
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/append)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/append)

## See also

- [LanguageModel.prompt()](Web-API-LanguageModel-prompt--92deeef642.md)
- [LanguageModel.measureContextUsage()](Web-API-LanguageModel-measureContextUsage--5b790892d1.md)
- [Prompt API](Web-API-Prompt_API--7c595ca0cc.md)
- [Using the Prompt API](Web-API-Prompt_API-Using--cffba91e7a.md)
- [Adding context with initial and ongoing prompt inputs](Web-API-Prompt_API-Adding_context--74a1e8adbe.md)
