---
title: 'MDN — LanguageModel: contextWindow property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/contextWindow
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: df71f1b77352bafc3cd7af59e115ba8d623ec2f708d12e68ea541e6307048f49
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 201
---

# MDN — LanguageModel: contextWindow property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [LanguageModel](Web-API-LanguageModel--5fcb0fe513.md) · [LanguageModel: contextUsage property](Web-API-LanguageModel-contextUsage--468985de11.md) · [LanguageModel: measureContextUsage() method](Web-API-LanguageModel-measureContextUsage--5b790892d1.md) · [LanguageModel: prompt() method](Web-API-LanguageModel-prompt--92deeef642.md) · [Prompt API](Web-API-Prompt_API--7c595ca0cc.md) · [Using the Prompt API](Web-API-Prompt_API-Using--cffba91e7a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/contextWindow) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/languagemodel/contextwindow/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/languagemodel/contextwindow/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.LanguageModel.contextWindow`

## Reference text

*[secure context required]*

The **`contextWindow`** read-only property of the [LanguageModel](Web-API-LanguageModel--5fcb0fe513.md) interface returns the total number of context window tokens available for this session. It is set when the session is created and does not change during the session's lifetime.

Compare `contextWindow` against [contextUsage](Web-API-LanguageModel-contextUsage--468985de11.md) to determine how many tokens remain. Use [measureContextUsage()](Web-API-LanguageModel-measureContextUsage--5b790892d1.md) to estimate how many tokens a new prompt would consume before sending it.

The value is implementation-specific and varies depending on the model, device capabilities, and the session's configuration. A value of `Infinity` indicates that the user agent does not impose a hard limit.

## Value

A number representing the session's context window capacity in tokens. This value may be `Infinity` if the user agent does not impose a specific limit beyond available memory or JavaScript string constraints.

## Examples

### Warning when the context is nearly full

The following example uses a function to verify that context is available before calling [LanguageModel.prompt()](Web-API-LanguageModel-prompt--92deeef642.md). It first calculates the remaining context and passes that value to `measureContextUsage()`. If `needed` is less than or equal to `remaining`, it returns `true` and the session continues.

```js
const promptText = "Let me ask you an interesting question...";
const session = await LanguageModel.create();

async function contextAvailable(promptText) {
  if (session.contextWindow === Infinity) {
    return true;
  }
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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/contextWindow)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LanguageModel/contextWindow)

## See also

- [LanguageModel.contextUsage](Web-API-LanguageModel-contextUsage--468985de11.md)
- [LanguageModel.measureContextUsage()](Web-API-LanguageModel-measureContextUsage--5b790892d1.md)
- [Prompt API](Web-API-Prompt_API--7c595ca0cc.md)
- [Using the Prompt API](Web-API-Prompt_API-Using--cffba91e7a.md)
