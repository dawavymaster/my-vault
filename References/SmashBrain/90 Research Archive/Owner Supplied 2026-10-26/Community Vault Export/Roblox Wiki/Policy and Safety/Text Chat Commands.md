> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Text Chat Commands

> [!success] Released
> Checked 2026-10-22. [TextChatCommand](https://create.roblox.com/docs/reference/engine/classes/TextChatCommand) and [TextSource](https://create.roblox.com/docs/reference/engine/classes/TextSource).

- A custom command is a `TextChatCommand` parented to `TextChatService`. It has at most two aliases: `PrimaryAlias` and `SecondaryAlias`. The class page does not publish a separate prefix property, and it does not publish a message length.
- `SecondaryAlias` defaults to an empty string. Then only `PrimaryAlias` triggers the command. Matching on `SecondaryAlias` is case-insensitive. The alias must be followed by the end of the message or a space, so `"/e"` matches `"/e"` and `"/e dance"` but not `"/emote"`.
- A match goes through `TextChannel:SendAsync()`. The message is not sent to other users, and `Triggered` fires with the `TextSource` that sent it and the full unfiltered text. `Enabled` false means a matching message is not sunk and is sent to other users.
- `AutocompleteVisible` defaults to true. Then `PrimaryAlias` is offered in autocomplete. False hides that suggestion. The command still runs when typed in full through either alias. The menu itself is `ChatInputBarConfiguration.AutocompleteEnabled`.
- `TextSource.CanSend` false means that user can only read messages in that `TextChannel`. The page does not say this changes alias matching. `CanSend` saves. `UserId` does not.

> [!warning] The alias examples do not use the same slash
> The `Triggered` example sets `PrimaryAlias` to `mute` and says the message `/mute SomeUserName` fires it. The `SecondaryAlias` example puts the slash inside the alias. The case-insensitive and end-or-space rules are written only on `SecondaryAlias`.

## Links
[[TextChatService Policy]] · [[TextChatService]] · [[Policy and Safety]] · [[Roblox Wiki]]
