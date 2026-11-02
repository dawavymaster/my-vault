> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Player Friends

> [!success] Checked 2026-10-22
> [Player](https://create.roblox.com/docs/reference/engine/classes/Player) and [Players](https://create.roblox.com/docs/reference/engine/classes/Players).

`Players:GetFriendsAsync(userId)` returns every friend as a `FriendPages` object. Each entry has `Id`, `Username`, and `DisplayName`. It yields. This is the full list, not who is online.

`Player:GetFriendsOnline` is deprecated. Use `GetFriendsOnlineAsync`. The deprecated method says the async call shares its behavior: it only works on `LocalPlayer`, it returns at most 200 friends, and asking for more logs a warning. `maxFriends` defaults to 200. The async result is cached for 30 seconds. `PlaceId` is absent when `LocationType` is 0.

`IsFriendsWith` is deprecated. Use `IsFriendsWithAsync`. Invites stay on [[SocialService]]. [[FriendService]] publishes no methods.

## Links
[[Players Service]] · [[SocialService]] · [[FriendService]] · [[Engine Services]]
