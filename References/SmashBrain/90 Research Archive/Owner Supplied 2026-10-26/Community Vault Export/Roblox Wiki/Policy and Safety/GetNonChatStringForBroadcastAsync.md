> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# GetNonChatStringForBroadcastAsync

> [!success] Checked 2026-10-22
> [TextFilterResult:GetNonChatStringForBroadcastAsync](https://create.roblox.com/docs/reference/engine/classes/TextFilterResult#GetNonChatStringForBroadcastAsync).

`GetNonChatStringForBroadcastAsync` returns one filtered string for non-chat text that every user can see. The class page's example is a sign that stays visible after the author leaves.

- It is not the chat call. Chat goes through [[TextChatService Policy]]. The two non-chat getters are on [[TextFilterResult]].
- `GetNonChatStringForUserAsync(toUserId)` is the non-chat call for one user, based on age and other details. The class page's example is a pet name.
- The class page does not say the broadcast string is filtered for the youngest viewer. Age is named only on the per-user getter.
- Filter when the player submits, not on every keystroke. If `FilterStringAsync` fails, show nothing. See [[TextService FilterStringAsync]].

## Links
[[Policy and Safety]] · [[TextFilterResult]] · [[TextService FilterStringAsync]] · [[Text Filtering]] · [[When Text Filtering Is Required]] · [[Public Text Rate Limit]]
