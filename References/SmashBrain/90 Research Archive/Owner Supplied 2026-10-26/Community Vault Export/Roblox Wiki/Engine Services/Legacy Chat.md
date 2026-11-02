> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Legacy Chat

> [!warning] Checked 2026-10-22
> [Chat](https://create.roblox.com/docs/reference/engine/classes/Chat). The class page does not tag `Chat` Deprecated. `LoadDefaultChat` names `TextChatService` as a migration option, and it also names a custom chat implementation.

The class description calls this the legacy chat system. It does not say the service is deprecated, and it does not say one class supersedes it.

`LoadDefaultChat` says that setting it false prevents the legacy chat framework from loading. The same sentence says that is useful when replacing the framework with a custom chat implementation or migrating to `TextChatService`.

The member list marks one method, `FilterStringForPlayerAsync`, Deprecated. That line says it has been superseded by `Chat:FilterStringAsync` and `Chat:FilterStringForBroadcast`.

`FilterStringAsync` warns that calling it from a `LocalScript` is deprecated and names `TextService:FilterStringAsync` for server filtering. `FilterStringForBroadcast` says calling `FilterString` from a `LocalScript` is deprecated. Neither warning tags the `Chat` class.

[[Chat Service and Bubble Chat]] says the service is deprecated. That sentence is not on this class page.

## Links

[[Engine Services]] · [[TextChatService]] · [[Chat Service and Bubble Chat]] · [[Roblox Wiki]]
