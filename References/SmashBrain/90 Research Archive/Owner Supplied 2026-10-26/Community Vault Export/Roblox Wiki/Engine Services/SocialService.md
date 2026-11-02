> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# SocialService

SocialService opens Roblox's built-in invite prompts so players can invite friends into your experience, a key growth lever.

- `SocialService:CanSendGameInviteAsync(player)` checks if the prompt is allowed (call before showing your Invite button).
- `PromptGameInvite(player, experienceInviteOptions?)` opens the invite sheet for the local player. Call `CanSendGameInviteAsync` first. The optional second argument can be a recipient id. Checked 2026-10-22 on [SocialService](https://create.roblox.com/docs/reference/engine/classes/SocialService).
- `ExperienceInviteOptions` can set `PromptMessage`, `InviteUser`, and `LaunchData`. Read launch data on join with `player:GetJoinData().LaunchData`.
- `GameInvitePromptClosed` fires when the sheet closes. `recipientIds` is no longer filled in. It is an empty array. Do not reward from that list. Reward when the friend actually joins.
- `PromptLinkSharingAsync` is server-only. It yields, then shows a share sheet or copies the link.
- `PromptPhoneBook` / `CanSendCallInviteAsync` exist for Roblox Connect calling where available.
- The teleport guide names `GetPlayersByPartyId` for the players who share a `Player.PartyId`. Send that list with TeleportService, not with `TeleportPartyAsync`.

```lua
local SS = game:GetService("SocialService")
local ok, can = pcall(SS.CanSendGameInviteAsync, SS, player)
if ok and can then SS:PromptGameInvite(player) end
```

## Links
[[Engine Services]] - TeleportService - [[Matchmaking]] - [[Players Service]] - GroupService - [[ExperienceNotificationService]] - [[Retention Metrics]] - [[Discovery Algorithm]] - [[Roblox Wiki]]
