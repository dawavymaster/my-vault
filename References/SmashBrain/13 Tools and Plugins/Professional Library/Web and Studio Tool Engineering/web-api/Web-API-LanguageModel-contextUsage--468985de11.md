---
title: 'MDN — LanguageModel: contextUsage property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/contextUsage
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 62e3bc27f9a40a9a967f6213f262911bdafbac9c17f6f7fef4f7e13fece7c3bb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 181
---

# MDN — LanguageModel: contextUsage property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [LanguageModel](Web-API-LanguageModel--5fcb0fe513.md) · [LanguageModel: append() method](Web-API-LanguageModel-append--ebd775d1b9.md) · [LanguageModel: contextWindow property](Web-API-LanguageModel-contextWindow--a5be5fb545.md) · [LanguageModel: measureContextUsage() method](Web-API-LanguageModel-measureContextUsage--5b790892d1.md) · [LanguageModel: prompt() method](Web-API-LanguageModel-prompt--92deeef642.md) · [LanguageModel: promptStreaming() method](Web-API-LanguageModel-promptStreaming--9b3ad9eb45.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/contextUsage) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/languagemodel/contextusage/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/languagemodel/contextusage/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.LanguageModel.contextUsage`

## Reference text

*[secure context required]*

The **`contextUsage`** read-only property of the [LanguageModel](Web-API-LanguageModel--5fcb0fe513.md) interface returns the number of context window tokens currently consumed by the session that calls it, including initial prompts and all subsequent turns.

This value increases every time you call [prompt()](Web-API-LanguageModel-prompt--92deeef642.md), [promptStreaming()](Web-API-LanguageModel-promptStreaming--9b3ad9eb45.md), or [append()](Web-API-LanguageModel-append--ebd775d1b9.md).

Compare `contextUsage` with [LanguageModel.contextWindow](Web-API-LanguageModel-contextWindow--a5be5fb545.md) to determine how many tokens remain. When `contextUsage` would exceed `contextWindow`, subsequent method calls throw a `QuotaExceededError` and the [contextoverflow](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/contextoverflow_event) event fires.

To estimate how many tokens a new prompt would use before sending it, call [LanguageModel.measureContextUsage()](Web-API-LanguageModel-measureContextUsage--5b790892d1.md).

## Value

A number representing the current context window usage in tokens.

## Examples

### Monitoring context usage during a conversation

This example writes context usage to the console after a session prompt completes.

```js
const session = await LanguageModel.create();

await session.prompt("Tell me about the history of the internet.");

console.log(
  `Context used: ${session.contextUsage} / ${session.contextWindow} tokens`,
);
```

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/contextUsage)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/contextUsage)

## See also

- [LanguageModel.contextWindow](Web-API-LanguageModel-contextWindow--a5be5fb545.md)
- [LanguageModel.measureContextUsage()](Web-API-LanguageModel-measureContextUsage--5b790892d1.md)
- [contextoverflow](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/contextoverflow_event) event
- [Prompt API](Web-API-Prompt_API--7c595ca0cc.md)
- [Using the Prompt API](Web-API-Prompt_API-Using--cffba91e7a.md)
