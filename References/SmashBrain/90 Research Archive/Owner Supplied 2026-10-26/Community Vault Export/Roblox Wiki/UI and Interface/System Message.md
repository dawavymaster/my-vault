> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# System Message

> [!success] Checked 2026-10-22
> [TextChannel:DisplaySystemMessage](https://create.roblox.com/docs/reference/engine/classes/TextChannel#DisplaySystemMessage).

`TextChannel:DisplaySystemMessage(systemMessage, metadata)` displays a system message to the user. It can only be used in a `LocalScript`, or in a `Script` whose [[RunContext]] is `Client`. The message is only visible to that user. The page says these messages are not automatically filtered or localized.

The method line does not say the call yields. On the same class page, `AddUserAsync` and `SendAsync` are marked `Yields`. This method is not.

Security is `None`. Thread safety is `Unsafe`. The capability is `Chat`.

`systemMessage` is the string sent to the channel. `metadata` identifies system message types, such as the default system messages. The parameter table publishes no default for either argument. This method publishes no character limit for `systemMessage` or for `metadata`. The 200-character metadata limit on the same page is written under `SendAsync`, not under `DisplaySystemMessage`.

The call returns a `TextChatMessage`. Its `Status` indicates the condition of the message.

Bubble distance and the bubble count stay on [[Bubble Chat Config]].

## Links
[[UI and Interface]] · [[TextChatService]] · [[Bubble Chat Config]] · [[RunContext]]
