> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Send Async

> [!success] Checked 2026-10-22
> [TextChannel:SendAsync](https://create.roblox.com/docs/reference/engine/classes/TextChannel#SendAsync).

`TextChannel:SendAsync(message, metadata)` sends a `TextChatMessage` to the server. The method line is marked `Yields`. Security is `None`. Thread safety is `Unsafe`. The capability is `Chat`.

The method can only be used in a `LocalScript`, or in a `Script` whose [[RunContext]] is `Client`. The class description says to call it from a `LocalScript` and does not name the client `RunContext` case. The corresponding `TextSource` of the user, with `CanSend` true, must be in that channel. The method says only messages typed and sent by the user will be delivered.

`message` is the string sent to the channel. The parameter table publishes no default. This method publishes no character limit for `message`.

`metadata` is custom metadata attached to the message. The parameter table publishes no default. The argument has a limit of 200 characters. If it has more than 200 characters, the message is not sent to other users. The sender receives a `TextChatMessage` whose `Metadata` and `Text` are empty strings.

The `SendAsync` description does not say the message text is filtered. On the same class page, `OnIncomingMessage` says that when the callback is bound to the client sending a message, it runs again when the client receives the result of the filtered message from the server. That sentence does not name `SendAsync`.

The call returns a `TextChatMessage`. Its `Status` indicates the condition of the message.

Display rules stay on [[System Message]].

## Links
[[UI and Interface]] · [[TextChatService]] · [[System Message]] · [[RunContext]]
