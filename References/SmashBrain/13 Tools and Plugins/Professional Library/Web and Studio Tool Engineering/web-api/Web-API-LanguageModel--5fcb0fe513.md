---
title: MDN — LanguageModel
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ace9e01729d6b29d30997c8b30c7151ac2dfac1b8f468f26e8e021b6f4138a9e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 360
---

# MDN — LanguageModel

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [LanguageModel: append() method](Web-API-LanguageModel-append--ebd775d1b9.md) · [LanguageModel: availability() static method](Web-API-LanguageModel-availability_static--6d20961a2c.md) · [LanguageModel: clone() method](Web-API-LanguageModel-clone--899ab824db.md) · [LanguageModel: contextUsage property](Web-API-LanguageModel-contextUsage--468985de11.md) · [LanguageModel: contextWindow property](Web-API-LanguageModel-contextWindow--a5be5fb545.md) · [LanguageModel: create() static method](Web-API-LanguageModel-create_static--bb7f346fde.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/languagemodel/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/languagemodel/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.LanguageModel`

## Reference text

*[secure context required]*

The **`LanguageModel`** interface of the [Prompt API](Web-API-Prompt_API--7c595ca0cc.md) represents a session with a browser-provided language model. It exposes static methods for creating sessions and checking availability, as well as instance methods for prompting the model, appending context, and managing the context window.

`LanguageModel` instances cannot be constructed directly. Instead, use the static [LanguageModel.create()](Web-API-LanguageModel-create_static--bb7f346fde.md) method.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel)

## Static methods

- [LanguageModel.availability()](Web-API-LanguageModel-availability_static--6d20961a2c.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an enumerated value indicating whether the language model is available for the given options.
- [LanguageModel.create()](Web-API-LanguageModel-create_static--bb7f346fde.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a new `LanguageModel` session, downloading the model data if necessary.

## Instance methods

- [LanguageModel.append()](Web-API-LanguageModel-append--ebd775d1b9.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when the given input has been added to the session's context window, without generating a response.
- [LanguageModel.clone()](Web-API-LanguageModel-clone--899ab824db.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with a new `LanguageModel` session that is a copy of the session it is called on, including all context.
- [LanguageModel.destroy()](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/destroy) *[experimental]*
  - : Releases the resources assigned to the `LanguageModel` instance it is called on and stops any further activity on it.
- [LanguageModel.measureContextUsage()](Web-API-LanguageModel-measureContextUsage--5b790892d1.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with the number of context window tokens that the given input would consume if it were used in an operation such as `prompt()` or `append()`.
- [LanguageModel.prompt()](Web-API-LanguageModel-prompt--92deeef642.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with the model's complete response to the given input.
- [LanguageModel.promptStreaming()](Web-API-LanguageModel-promptStreaming--9b3ad9eb45.md)
  - : Returns a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) that streams the model's response to the given input as it is generated.

## Instance properties

- [LanguageModel.contextUsage](Web-API-LanguageModel-contextUsage--468985de11.md) *[read-only]*
  - : Returns the number of context window tokens currently consumed by this session.
- [LanguageModel.contextWindow](Web-API-LanguageModel-contextWindow--a5be5fb545.md) *[read-only]*
  - : Returns the total context window size available for this session, in tokens.

## Events

- [contextoverflow](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/contextoverflow_event)
  - : Fired when a `prompt()`, `promptStreaming()`, or `append()` call exceeds the context window size.

## Examples

### Creating a session and prompting the model

This example first calls [create()](Web-API-LanguageModel-create_static--bb7f346fde.md) to get a new session. It specifies that the language model adopt a `"system"` role and defines how it should behave. Note that the example uses `await` because `create()` returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md). This may take some time to resolve if the model needs to be downloaded.

After creating the session, the example calls [prompt()](Web-API-LanguageModel-prompt--92deeef642.md) to ask a specific question.

```js
const session = await LanguageModel.create({
  initialPrompts: [
    {
      role: "system",
      content: "You are a helpful assistant.",
    },
  ],
});

const response = await session.prompt("What is the capital of France?");
console.log(response); // "The capital of France is Paris."
```

### Streaming a response

This example calls [promptStreaming()](Web-API-LanguageModel-promptStreaming--9b3ad9eb45.md) to get an instance of [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) and writes it to the console in chunks.

```js
const session = await LanguageModel.create();
const readableStream = session.promptStreaming("Tell me a short story.");

for await (const chunk of readableStream) {
  console.log(chunk);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel)

## See also

- [Prompt API](Web-API-Prompt_API--7c595ca0cc.md)
