---
title: 'MDN — LanguageModel: measureContextUsage() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/measureContextUsage
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1ca3db742776f36f0d256b59d23fc374eb529266ce759efed8166c3fa210b1db
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 688
---

# MDN — LanguageModel: measureContextUsage() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [LanguageModel](Web-API-LanguageModel--5fcb0fe513.md) · [LanguageModel: append() method](Web-API-LanguageModel-append--ebd775d1b9.md) · [LanguageModel: contextUsage property](Web-API-LanguageModel-contextUsage--468985de11.md) · [LanguageModel: contextWindow property](Web-API-LanguageModel-contextWindow--a5be5fb545.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/measureContextUsage) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/languagemodel/measurecontextusage/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/languagemodel/measurecontextusage/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.LanguageModel.measureContextUsage`

## Reference text

*[secure context required]*

The **`measureContextUsage()`** method of the [LanguageModel](Web-API-LanguageModel--5fcb0fe513.md) interface estimates how many context window tokens the given input would consume without sending it to the model or modifying the session's state.

This allows you to check how much of the context window a given input requires before deciding whether to send it. The result can be compared against [LanguageModel.contextWindow](Web-API-LanguageModel-contextWindow--a5be5fb545.md) and [LanguageModel.contextUsage](Web-API-LanguageModel-contextUsage--468985de11.md) to determine whether the input can fit into the context window limit.

This is particularly useful for long-context applications such as document summarization, where you may need to split or truncate content to stay within the context window limit.

## Syntax

```js-nolint
measureContextUsage(input)
measureContextUsage(input, options)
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
  - : Options for measuring context usage. Properties include:
    - `responseConstraint`
      - : An object following the structure defined by [JSON Schema](https://json-schema.org/) defining the precise format the model's output should be delivered in. When provided and `omitResponseConstraintInput` is `false`, any implementation-defined constraint-description message is included in the measurement.
    - `omitResponseConstraintInput`
      - : A boolean; when `true`, the automatic constraint-description message is excluded from the measurement.
    - `signal`
      - : An [AbortSignal](Web-API-AbortSignal--c81bb27051.md) to cancel the operation.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a [Number](../web-javascript/Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) representing the number of context window tokens the input would consume.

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

## Examples

### Warning when the context is nearly full

The following example uses a function to verify that context is available before calling [LanguageModel.prompt()](Web-API-LanguageModel-prompt--92deeef642.md). It first calculates the remaining context and passes that value to `measureContextUsage()`. If `needed` is less than or equal to `remaining`, it returns `true` and the session continues.

```js
const promptText = "Let me ask you an interesting question...";
const session = await LanguageModel.create();

async function contextAvailable(promptText) {
  const remaining = session.contextWindow - session.contextUsage;
  const needed = await session.measureContextUsage(promptText);

  return needed <= remaining;
}

if (await contextAvailable(promptText)) {
  const response = await session.prompt(promptText);
  console.log(response);
} else {
  console.warn("Prompt skipped: Not enough context window remaining.");
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/measureContextUsage)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/measureContextUsage)

## See also

- [LanguageModel.contextUsage](Web-API-LanguageModel-contextUsage--468985de11.md)
- [LanguageModel.contextWindow](Web-API-LanguageModel-contextWindow--a5be5fb545.md)
- [LanguageModel.append()](Web-API-LanguageModel-append--ebd775d1b9.md)
- [Prompt API](Web-API-Prompt_API--7c595ca0cc.md)
- [Using the Prompt API](Web-API-Prompt_API-Using--cffba91e7a.md)
