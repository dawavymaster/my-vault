---
title: "12 Players teams chat and travel"
tags: [index, roblox-reference, code-archive]
date: 2026-10-17
status: imported-example-catalog
reviewed: false
implementation: false
---

# 12 Players teams chat and travel

Read for player lifecycle, teams, chat, leaderboards and teleport coordination. Educational leaderboards may be display-only and teleport samples may require published-place context.

These are imported documentation fragments, not reviewed implementations. Define join/leave cleanup and a failed-travel path; avoid treating displayed state as persistent authority or sending messages during reference study.

Before adapting: [security, context and API use contract](../../../../../90%20Research%20Archive/Campaigns/Roblox%20Development%20Encyclopedia%202026-10-17/Using%20the%20API%20and%20code%20archive.md) · [archive rules and licenses](../README.md). No sample in this catalog was executed or syntax-checked.

## Context groups

59 unique files are reachable through 61 source occurrences in 17 documentation pages. The ordinal counts **all** fenced blocks in that source document, not just Lua blocks. Shared bodies reuse one file and retain every occurrence in their sidecar.

### chat/bubble-chat.md

[Read the containing document](../../Documents/chat/bubble-chat.md) before combining or changing these fragments.

- [Fence 4 — 9 lines](../Snippets/74/bubble-chat--7465913596a932ac0f31.luau) · [all provenance](../Snippets/74/bubble-chat--7465913596a932ac0f31.provenance.json) — NPC bubbles

### players/avatar-context-menu.md

[Read the containing document](../../Documents/players/avatar-context-menu.md) before combining or changing these fragments.

- [Fence 1 — 3 lines](../Snippets/bc/avatar-context-menu--bcd2a96556cf0375c7ff.luau) · [all provenance](../Snippets/bc/avatar-context-menu--bcd2a96556cf0375c7ff.provenance.json) — Enable the Avatar Context Menu
- [Fence 2 — 2 lines](../Snippets/24/avatar-context-menu--2412efbfc5d45b5de6d5.luau) · [all provenance](../Snippets/24/avatar-context-menu--2412efbfc5d45b5de6d5.provenance.json) — Enable the Avatar Context Menu
- [Fence 3 — 2 lines](../Snippets/0a/avatar-context-menu--0a6647377b9df5245cfa.luau) · [all provenance](../Snippets/0a/avatar-context-menu--0a6647377b9df5245cfa.provenance.json) — Open and close the ACM
- [Fence 4 — 1 lines](../Snippets/88/avatar-context-menu--8875b526a2c87751a358.luau) · [all provenance](../Snippets/88/avatar-context-menu--8875b526a2c87751a358.provenance.json) — Open and close the ACM
- [Fence 5 — 15 lines](../Snippets/8a/avatar-context-menu--8a1eddfa574cc1d549a1.luau) · [all provenance](../Snippets/8a/avatar-context-menu--8a1eddfa574cc1d549a1.provenance.json) — Add menu options
- [Fence 6 — 5 lines](../Snippets/59/avatar-context-menu--59f1800d70498ca8d7d2.luau) · [all provenance](../Snippets/59/avatar-context-menu--59f1800d70498ca8d7d2.provenance.json) — Remove menu options
- [Fence 7 — 13 lines](../Snippets/da/avatar-context-menu--daba6dbb8364a943786f.luau) · [all provenance](../Snippets/da/avatar-context-menu--daba6dbb8364a943786f.provenance.json) — Example customization

### players/avatar-editor.md

[Read the containing document](../../Documents/players/avatar-editor.md) before combining or changing these fragments.

- [Fence 1 — 9 lines](../Snippets/c9/avatar-editor--c9fdfa9885f30e6cdc12.luau) · [all provenance](../Snippets/c9/avatar-editor--c9fdfa9885f30e6cdc12.provenance.json) — Request access
- [Fence 2 — 19 lines](../Snippets/c9/avatar-editor--c9a864e4ec5cf5d1e20e.luau) · [all provenance](../Snippets/c9/avatar-editor--c9a864e4ec5cf5d1e20e.provenance.json) — Read user inventory
- [Fence 3 — 16 lines](../Snippets/28/avatar-editor--2871bc90171f7ac1a696.luau) · [all provenance](../Snippets/28/avatar-editor--2871bc90171f7ac1a696.provenance.json) — Search the Marketplace
- [Fence 4 — 14 lines](../Snippets/87/avatar-editor--8712f78ddeae65157e67.luau) · [all provenance](../Snippets/87/avatar-editor--8712f78ddeae65157e67.provenance.json) — Save avatars and outfits
- [Fence 5 — 14 lines](../Snippets/87/avatar-editor--87b994277017933d563d.luau) · [all provenance](../Snippets/87/avatar-editor--87b994277017933d563d.provenance.json) — Save avatars and outfits

### players/avatar-inspect-menu.md

[Read the containing document](../../Documents/players/avatar-inspect-menu.md) before combining or changing these fragments.

- [Fence 1 — 15 lines](../Snippets/eb/avatar-inspect-menu--eb9fbf3b978f379f1b05.luau) · [all provenance](../Snippets/eb/avatar-inspect-menu--eb9fbf3b978f379f1b05.provenance.json) — Inspect currently equipped items
- [Fence 2 — 11 lines](../Snippets/71/avatar-inspect-menu--71693275d06fb7dd9cbf.luau) · [all provenance](../Snippets/71/avatar-inspect-menu--71693275d06fb7dd9cbf.provenance.json) — Inspect specific users

### players/leaderboards.md

[Read the containing document](../../Documents/players/leaderboards.md) before combining or changing these fragments.

- [Fence 1 — 8 lines](../Snippets/a5/leaderboards--a55c18b0879592ed00b6.luau) · [all provenance](../Snippets/a5/leaderboards--a55c18b0879592ed00b6.provenance.json) — Set up leaderstats
- [Fence 2 — 10 lines](../Snippets/d1/leaderboards--d1ad7f252188cb5f9670.luau) · [all provenance](../Snippets/d1/leaderboards--d1ad7f252188cb5f9670.provenance.json) — Set up leaderstats
- [Fence 3 — 14 lines](../Snippets/01/leaderboards--01df2541bbb24f5a6c96.luau) · [all provenance](../Snippets/01/leaderboards--01df2541bbb24f5a6c96.provenance.json) — Add stats
- [Fence 4 — 20 lines](../Snippets/f9/leaderboards--f9b8c1ca461cce1f1475.luau) · [all provenance](../Snippets/f9/leaderboards--f9b8c1ca461cce1f1475.provenance.json) — Update stats
- [Fence 5 — 19 lines](../Snippets/7f/leaderboards--7f38a32d5efdce089574.luau) · [all provenance](../Snippets/7f/leaderboards--7f38a32d5efdce089574.provenance.json) — Order stats
- [Fence 6 — 3 lines](../Snippets/81/leaderboards--8164ee4a27e37edd0c5e.luau) · [all provenance](../Snippets/81/leaderboards--8164ee4a27e37edd0c5e.provenance.json) — Hide the leaderboard
- [Fence 7 — 12 lines](../Snippets/16/leaderboards--164d02ef3f3e2fe2e356.luau) · [all provenance](../Snippets/16/leaderboards--164d02ef3f3e2fe2e356.provenance.json) — Create an ordered data store

### players/users.md

[Read the containing document](../../Documents/players/users.md) before combining or changing these fragments.

- [Fence 1 — 8 lines](../Snippets/16/users--164547c513483cbc5457.luau) · [all provenance](../Snippets/16/users--164547c513483cbc5457.provenance.json) — Get a User from a Player
- [Fence 2 — 1 lines](../Snippets/e6/users--e6661801b89190a9ec5f.luau) · [all provenance](../Snippets/e6/users--e6661801b89190a9ec5f.provenance.json) — Construct a User from an ID
- [Fence 3 — 3 lines](../Snippets/43/users--434f37fcdc85e71de7d2.luau) · [all provenance](../Snippets/43/users--434f37fcdc85e71de7d2.provenance.json) — Using User with engine APIs
- [Fence 4 — 3 lines](../Snippets/31/users--31ddd4c8ea9573eec769.luau) · [all provenance](../Snippets/31/users--31ddd4c8ea9573eec769.provenance.json) — Using User with engine APIs
- [Fence 5 — 2 lines](../Snippets/9e/users--9e9491d861661893899e.luau) · [all provenance](../Snippets/9e/users--9e9491d861661893899e.provenance.json) — Storing user identity
- [Fence 6 — 5 lines](../Snippets/85/users--852102363d930c4d59a3.luau) · [all provenance](../Snippets/85/users--852102363d930c4d59a3.provenance.json) — Storing user identity

### projects/teleport.md

[Read the containing document](../../Documents/projects/teleport.md) before combining or changing these fragments.

- [Fence 1 — 7 lines](../Snippets/27/teleport--27e514f4e83041f94feb.luau) · [all provenance](../Snippets/27/teleport--27e514f4e83041f94feb.provenance.json) — Teleport players
- [Fence 2 — 6 lines](../Snippets/91/teleport--917d153cd91f69b19700.luau) · [all provenance](../Snippets/91/teleport--917d153cd91f69b19700.provenance.json) — Create custom teleport screens
- [Fence 3 — 2 lines](../Snippets/70/teleport--705ac39bee9e504d486e.luau) · [all provenance](../Snippets/70/teleport--705ac39bee9e504d486e.provenance.json) — Teleport to specific servers
- [Fence 4 — 2 lines](../Snippets/80/teleport--80b81b9a41ae694bd2ee.luau) · [all provenance](../Snippets/80/teleport--80b81b9a41ae694bd2ee.provenance.json) — Teleport to specific servers
- [Fence 5 — 2 lines](../Snippets/1d/teleport--1d9e865c4b5ca27a0e6e.luau) · [all provenance](../Snippets/1d/teleport--1d9e865c4b5ca27a0e6e.provenance.json) — Teleport to specific servers
- [Fence 6 — 6 lines](../Snippets/92/teleport--92f3f04a9b0fff2db698.luau) · [all provenance](../Snippets/92/teleport--92f3f04a9b0fff2db698.provenance.json) — Send user data along with teleports
- [Fence 7 — 11 lines](../Snippets/34/teleport--346fabed59306c99dea5.luau) · [all provenance](../Snippets/34/teleport--346fabed59306c99dea5.provenance.json) — Send user data along with teleports
- [Fence 8 — 43 lines](../Snippets/c9/teleport--c917a868913af45e5fa3.luau) · [all provenance](../Snippets/c9/teleport--c917a868913af45e5fa3.provenance.json) — Handle failed teleports
- [Fence 9 — 17 lines](../Snippets/2e/teleport--2ea4d4bcd47017f568ee.luau) · [all provenance](../Snippets/2e/teleport--2ea4d4bcd47017f568ee.provenance.json) — Handle failed teleports

### reference/engine/classes/Chat.md

[Read the containing document](../../Documents/reference/engine/classes/Chat.md) before combining or changing these fragments.

- [Fence 1 — 2 lines](../Snippets/db/chat--dbd366ea80873a78f98e.luau) · [all provenance](../Snippets/db/chat--dbd366ea80873a78f98e.provenance.json) — Chat.BubbleChatEnabled

### reference/engine/classes/ChatWindowMessageProperties.md

[Read the containing document](../../Documents/reference/engine/classes/ChatWindowMessageProperties.md) before combining or changing these fragments.

- [Fence 1 — 13 lines](../Snippets/25/chatwindowmessageproperties--253a1b9affa1d32d34d6.luau) · [all provenance](../Snippets/25/chatwindowmessageproperties--253a1b9affa1d32d34d6.provenance.json) — ChatWindowMessageProperties

### reference/engine/classes/GroupService.md

[Read the containing document](../../Documents/reference/engine/classes/GroupService.md) before combining or changing these fragments.

- [Fence 1 — 24 lines](../Snippets/37/groupservice--37599bc82056aa5b2033.luau) · [all provenance](../Snippets/37/groupservice--37599bc82056aa5b2033.provenance.json) — GroupService:GetAlliesAsync
- [Fence 2 — 24 lines](../Snippets/37/groupservice--37599bc82056aa5b2033.luau) · [all provenance](../Snippets/37/groupservice--37599bc82056aa5b2033.provenance.json) — GroupService:GetEnemiesAsync
- [Fence 3 — 24 lines](../Snippets/37/groupservice--37599bc82056aa5b2033.luau) · [all provenance](../Snippets/37/groupservice--37599bc82056aa5b2033.provenance.json) — GroupService:GetGroupInfoAsync

### reference/engine/classes/Player.md

[Read the containing document](../../Documents/reference/engine/classes/Player.md) before combining or changing these fragments.

- [Fence 1 — 4 lines](../Snippets/24/player--240e400b7fbeb2899ac7.luau) · [all provenance](../Snippets/24/player--240e400b7fbeb2899ac7.provenance.json) — Player:SetSuperSafeChat

### reference/engine/classes/Players.md

[Read the containing document](../../Documents/reference/engine/classes/Players.md) before combining or changing these fragments.

- [Fence 1 — 7 lines](../Snippets/34/players--3495cb6c48f6bc139298.luau) · [all provenance](../Snippets/34/players--3495cb6c48f6bc139298.provenance.json) — Players:GetPlayerFromCharacter
- [Fence 2 — 5 lines](../Snippets/ff/players--ffcec0b333ad65df8d3b.luau) · [all provenance](../Snippets/ff/players--ffcec0b333ad65df8d3b.provenance.json) — Players:GetPlayers
- [Fence 3 — 10 lines](../Snippets/ed/players--edd2017f9b2dc6f3c573.luau) · [all provenance](../Snippets/ed/players--edd2017f9b2dc6f3c573.provenance.json) — Players:GetPlayers
- [Fence 4 — 9 lines](../Snippets/c6/players--c606e21aca4eb40f1929.luau) · [all provenance](../Snippets/c6/players--c606e21aca4eb40f1929.provenance.json) — Players.PlayerAdded
- [Fence 5 — 9 lines](../Snippets/d8/players--d850e41b856680d13068.luau) · [all provenance](../Snippets/d8/players--d850e41b856680d13068.provenance.json) — Players.PlayerRemoving

### reference/engine/classes/StarterGear.md

[Read the containing document](../../Documents/reference/engine/classes/StarterGear.md) before combining or changing these fragments.

- [Fence 1 — 14 lines](../Snippets/10/startergear--10069c0d247a6c9e3c69.luau) · [all provenance](../Snippets/10/startergear--10069c0d247a6c9e3c69.provenance.json) — StarterGear

### reference/engine/classes/TeleportOptions.md

[Read the containing document](../../Documents/reference/engine/classes/TeleportOptions.md) before combining or changing these fragments.

- [Fence 1 — 8 lines](../Snippets/78/teleportoptions--7801978ea976611469d7.luau) · [all provenance](../Snippets/78/teleportoptions--7801978ea976611469d7.provenance.json) — TeleportOptions:SetTeleportData
- [Fence 2 — 8 lines](../Snippets/c3/teleportoptions--c3d16089c1e660771e6e.luau) · [all provenance](../Snippets/c3/teleportoptions--c3d16089c1e660771e6e.provenance.json) — TeleportOptions:SetTeleportData

### reference/engine/classes/TeleportService.md

[Read the containing document](../../Documents/reference/engine/classes/TeleportService.md) before combining or changing these fragments.

- [Fence 1 — 3 lines](../Snippets/b4/teleportservice--b4e6486da8a219960f11.luau) · [all provenance](../Snippets/b4/teleportservice--b4e6486da8a219960f11.provenance.json) — TeleportService:GetTeleportSetting
- [Fence 2 — 1 lines](../Snippets/df/teleportservice--df45f55cf62990b1fee6.luau) · [all provenance](../Snippets/df/teleportservice--df45f55cf62990b1fee6.provenance.json) — Reserved Servers
- [Fence 3 — 4 lines](../Snippets/f1/teleportservice--f1ef348888f559cde538.luau) · [all provenance](../Snippets/f1/teleportservice--f1ef348888f559cde538.provenance.json) — TeleportService:SetTeleportSetting
- [Fence 4 — 14 lines](../Snippets/23/teleportservice--2357ef1d6a4188e7f701.luau) · [all provenance](../Snippets/23/teleportservice--2357ef1d6a4188e7f701.provenance.json) — Loading Screen

### reference/engine/classes/TextChatMessage.md

[Read the containing document](../../Documents/reference/engine/classes/TextChatMessage.md) before combining or changing these fragments.

- [Fence 1 — 27 lines](../Snippets/d5/textchatmessage--d56263b4c70f2bbd4170.luau) · [all provenance](../Snippets/d5/textchatmessage--d56263b4c70f2bbd4170.provenance.json) — TextChatMessage.Metadata

### tutorials/curriculums/gameplay-scripting/create-teams.md

[Read the containing document](../../Documents/tutorials/curriculums/gameplay-scripting/create-teams.md) before combining or changing these fragments.

- [Fence 1 — 13 lines](../Snippets/78/create-teams--785c06d80c47fa08f279.luau) · [all provenance](../Snippets/78/create-teams--785c06d80c47fa08f279.provenance.json) — startSyncingTeamColor
- [Fence 2 — 31 lines](../Snippets/e9/create-teams--e9d15149d6717a5f27f3.luau) · [all provenance](../Snippets/e9/create-teams--e9d15149d6717a5f27f3.provenance.json) — startSyncingTeamPoints
- [Fence 3 — 1 lines](../Snippets/7a/create-teams--7a7352b19d2dbe049b85.luau) · [all provenance](../Snippets/7a/create-teams--7a7352b19d2dbe049b85.provenance.json) — Disable friendly fire
- [Fence 4 — 7 lines](../Snippets/37/create-teams--3710c7fc31a4a89ae302.luau) · [all provenance](../Snippets/37/create-teams--3710c7fc31a4a89ae302.provenance.json) — Disable friendly fire
- [Fence 5 — 11 lines](../Snippets/ba/create-teams--baf3d9ba143b0c866af2.luau) · [all provenance](../Snippets/ba/create-teams--baf3d9ba143b0c866af2.provenance.json) — Disable friendly fire

## Related responsibilities

[All subjects](../README.md) · [User interface input and accessibility](08%20User%20interface%20input%20and%20accessibility.md) · [Networking authority and security](09%20Networking%20authority%20and%20security.md) · [Persistence cloud and cross-server services](10%20Persistence%20cloud%20and%20cross-server%20services.md)

