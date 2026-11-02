> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Social Invites and Friend Bonuses

Players who play with friends stay longer and bring new players. Roblox gives an invite prompt API, and many games add a bonus for playing with friends.

- **Invite prompt**: `SocialService:PromptGameInvite(player)` opens Roblox's invite UI; check `SocialService:CanSendGameInviteAsync(player)` first.

```lua
local SocialService = game:GetService("SocialService")
local ok, can = pcall(SocialService.CanSendGameInviteAsync, SocialService, player)
if ok and can then SocialService:PromptGameInvite(player) end
```

- **Friend bonus**: e.g. +10% per friend in the server (cap it); check with `player:IsFriendsWith(otherUserId)` on the server.
- **Referral rewards**: invite options support launch data so you can reward the inviter; verify on the server.
- **Gotchas**: never reward just sending invites (spam incentive, against guidelines); reward friends actually joining or playing together. Some users can't receive invites due to settings ([[Age Groups and Parental Controls]]).
- Feeds [[Virality Loops]] and [[Engagement Signals for Discovery]].

## Links
[[Analytics and Growth]] | [[Virality Loops]] | [[Join Group Rewards]] | [[Engagement Signals for Discovery]] | [[Players Service]] | [[Roblox Wiki]]
