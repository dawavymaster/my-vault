> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, source/repo]
source: "https://github.com/MadStudioRoblox/ProfileStore"
---
# Repo - ProfileStore

**Source:** https://github.com/MadStudioRoblox/ProfileStore

## What it is
The go-to DataStore wrapper by MAD STUDIO (successor to ProfileService): auto-saving + **session locking** in a single ModuleScript. 346 stars.

## Key concepts and lessons
- Session locking stops two servers from editing the same player's data at once, which is how item **duping** in trading games is prevented.
- Data units are 'profiles'; you start a session, read/write `Profile.Data`, and it saves on auto-save or when the session ends.
- Player-data oriented: one profile per player is the common case.
- Uses few DataStore/MessagingService calls, so it stays inside budgets.

## APIs and patterns
- `ProfileStore.New(store_name, template)`; `store.Mock` for Studio testing
- `store:StartSessionAsync(key, {Cancel = fn})` returns a Profile or **nil** (kick if nil)
- `Profile.Data`, `Profile:Reconcile()`, `Profile:AddUserId(userId)` (GDPR)
- `Profile.OnSessionEnd` (kick: data opened on another server), `Profile:EndSession()` on PlayerRemoving
- `Profile:Save()` right after a developer product purchase

## Snippet (written for this vault, not copied)
```lua
local profile = PlayerStore:StartSessionAsync("Player_" .. player.UserId, {
	Cancel = function() return player.Parent ~= Players end,
})
if not profile then player:Kick("Data failed to load, please rejoin") return end
profile:AddUserId(player.UserId)
profile:Reconcile()
profile.OnSessionEnd:Connect(function() player:Kick("Data opened on another server") end)
-- full script: Guide - ProfileStore Save System
```

## Skills
- Skill - Data Saving
- Skill - Security and Anti-Exploit

## Related
- [[Repo - Kampfkarren Roblox (DataStore2)]]
- [[Repo - gue-hub (user)]]

## In my existing vault
- Data and Saving
- DataStore Session Locking
- DataStore Request Budgets
- DataStore Limits

Back to Second Brain Home
