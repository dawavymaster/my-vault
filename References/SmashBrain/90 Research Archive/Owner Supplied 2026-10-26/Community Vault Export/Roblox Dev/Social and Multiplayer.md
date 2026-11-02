> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Social and Multiplayer

How to make players play together (it is now a big ranking signal), and how to do chat, invites, friends, groups, trading and leaderboards safely. Checked 2026-10-02.

## Why it matters in 2026
- The Recommended For You algorithm weights **intentional co-play days**: days a player plays with friends by invite, joining a friend, or a private server (not random matchmaking). Strong ranking and retention signal.
- So: invite buttons, friend boosts, join-friend, cheap private servers, and co-op goals all help discovery. See Getting Players.

## Server size
- Too small (1-4) = can't fit friends, server feels empty. Too big = lag and crowded spawns.
- Kid simulators: 10-16 players. Battlegrounds: 15-20. Keep the default "Roblox optimized" server fill so friends have slots.
- More players on a server = more chance of a friend joining you. See [[Publishing and Live Ops]].

## TextChatService
Legacy chat is gone (removed 30 Apr 2025, then auto-migration); all text chat must go through **TextChatService** (needed for filtering and age-check rules) (checked 2026-10, source: https://devforum.roblox.com/t/-/3237100).
- Default channels: `RBXGeneral`, `RBXSystem`, whisper channels are made automatically.
- Custom channels: create a `TextChannel` under TextChatService, `AddUserAsync(userId)`.
- Bubble chat: `TextChatService.BubbleChatConfiguration` (colors, font, distance).
- System messages (e.g. "X hatched a Legendary!"): `TextChannel:DisplaySystemMessage()` on the client.

```lua
-- Client: VIP chat tag
local TextChatService = game:GetService("TextChatService")
TextChatService.OnIncomingMessage = function(msg: TextChatMessage)
	local props = Instance.new("TextChatMessageProperties")
	local src = msg.TextSource
	if src then
		local plr = game.Players:GetPlayerByUserId(src.UserId)
		if plr and plr:GetAttribute("VIP") then
			props.PrefixText = "<font color='#FFD54A'>[VIP]</font> " .. msg.PrefixText
		end
	end
	return props
end
```
- Set the attribute on the server from the game pass check; never trust the client.
- Only one `OnIncomingMessage` callback can exist; keep all tag logic in one script.

## Filtering
- **Any text one player writes that others see must be filtered**: pet names, sign text, trade notes, clan names.
- `TextService:FilterStringAsync(text, fromUserId)` then `GetNonChatStringForBroadcastAsync()` (everyone) or `GetNonChatStringForUserAsync(userId)`. Always pcall; on failure show nothing.
- Never store unfiltered text and show it later without filtering again.

## Age checks and chat (2026)
- Since **7 Jan 2026** every user needs an age check to chat. 6 age groups (under 9 ... 21+). Under 9s get preset messages only; others chat only with nearby age groups; 13+ can chat freely with Trusted Friends.
- Many young players can't chat at all. **Don't make gameplay depend on chat.** Use buttons, emotes, pings, quick-message wheels.
- APIs: `TextChatService:GetChatGroupsAsync()` and `VoiceChatService:GetChatGroupsAsync()` group players of similar ages (e.g. for team chat).
- Pre-set "Quick Words" for all ages are planned for late 2026; creators may get to customize them.

## Global (cross-server) chat
- Shipped globally May 2026 (fully live by July 2026). Chat window has **Here** (this server) and **Global** tabs; Global links about 400 players across servers, grouped by language, locale and age group. Chat summaries help players catch up.
- No work needed; can be turned off in Creator Hub settings.
- Custom TextChannel tabs were reported hidden after the update; test your own channels.
- Cross-server chat APIs (per place, custom groups) planned late 2026.
- Good for small games: servers feel busier.

## Voice chat
- Opt-in per experience (Settings > Communication) and per player (age-checked 13+).
- Proximity voice by default. `VoiceChatService` controls it. For kid games usually leave off or default; never require it.

## Friends ("Connections" history)
- July 2025 Roblox renamed Friends to "Connections" and added Trusted Connections. In spring 2026 it went **back to "Friends"** and "Trusted Friends". No API changes. UI text should say "Friends".

```lua
-- Server: friend boost (+10% per friend in server, max 4)
local function friendCount(plr: Player): number
	local n = 0
	for _, other in game.Players:GetPlayers() do
		if other ~= plr then
			local ok, isFriend = pcall(plr.IsFriendsWith, plr, other.UserId)
			if ok and isFriend then n += 1 end
		end
	end
	return math.min(n, 4)
end
-- Re-check on PlayerAdded/PlayerRemoving; cache the result, IsFriendsWith is a web call.
```
- `Players:GetFriendsAsync(userId)` returns pages of all friends (for "friends playing" lists). Slow; cache.
- Show the boost in the HUD ("Friend Boost +20%"). It rewards bringing friends.

## Invite prompts
```lua
local SocialService = game:GetService("SocialService")
local ok, canInvite = pcall(SocialService.CanSendGameInviteAsync, SocialService, player)
if ok and canInvite then
	local opts = Instance.new("ExperienceInviteOptions")
	opts.PromptMessage = "Invite friends to train with you!"
	opts.InviteMessageId = "1234567890" -- notification asset from Creator Hub (needs {experienceName})
	opts.LaunchData = "invitedBy=" .. player.UserId -- max 200 chars, read with Player:GetJoinData()
	SocialService:PromptGameInvite(player, opts)
end
```
- `InviteUser = userId` targets one friend; otherwise the friend picker shows.
- Prompt from the client (LocalScript) on a button press; `SocialService.GameInvitePromptClosed` fires after.
- Hide the invite button when `CanSendGameInviteAsync` is false (some platforms/ages).

## Invite rewards (Friend Referral System)
- Rewarding in-game items for **friends who actually join** is allowed and supported. Never promise Robux or real money.
- `player:GetJoinData().ReferredByPlayerId` gives the inviter's id when someone joins through an invite/referral link (links can go to people not on Roblox yet and don't expire).
- Rules from the docs: one reward per invitee, cooldown between referrals, a cap per inviter (e.g. 3), watch for abuse. Save "already rewarded" in the DataStore.
- Never reward for *sending* an invite (spammable), for likes, or for favorites (against Community Rules).

## Favorite prompt
```lua
-- Client. Officially for avatar items; PlaceId works but is "not officially supported".
local AES = game:GetService("AvatarEditorService")
AES:PromptSetFavorite(game.PlaceId, Enum.AvatarItemType.Asset, true)
```
- Ask once, after a good moment (first rebirth), never at join. No reward for favoriting.

## Group rewards
- `player:IsInGroup(groupId)` (cached per session; pcall). Give a small perk (chat tag, +5% wins, a cosmetic pet).
- Re-check when they press "Verify" so they don't need to rejoin.
- Group joins are free followers for update shouts.

## Leaderboards
- **In-game**: `leaderstats` folder (top-right list). Show 1-3 values max, formatted short ("1.2M"). Use our formatter (Claude Technical Notes).
- **Global**: `OrderedDataStore` (top 100 Wins/Power/Rebirths) on a 3D board. Update a player's score every few minutes and on leave, refresh the board every 60-120 s; `GetSortedAsync(false, 100)`.
- OrderedDataStore only stores integers; for huge numbers store a log-scaled value (e.g. `math.floor(math.log10(x) * 1e6)`) and convert back for display.
- Rebuild boards without exploiters (skip banned ids).
- Weekly boards: key per week (`"Wins_" .. os.date("!%Y_%W")`).

## Trading systems
Trading is the #1 source of dupes and scams. Only add it if the game needs it.
- Everything on the **server**: offers, locks, final swap.
- Two-step confirm: both press Ready > short countdown (3-5 s) > both Confirm. Any change to the offer resets Ready.
- Swap in one atomic step and save **both** profiles right away (session-locked data; see [[Data and Saving]]). Use unique ids per item, never stack counts as identity.
- Show both sides clearly with item value/rarity. Warn on uneven trades.
- Trade log (who, what, when) for support and rollback.
- Rate limit trade requests; add a "trade requests off" setting.
- **Paid items** (bought with Robux or from paid random items): check `PolicyService:GetPolicyInfoForPlayerAsync(player).IsPaidItemTradingAllowed`. If false, block trading those items for that player. Required by Roblox.
- Common scams to design against: swapping item at the last second (fix: reset Ready), fake "trust trade" (fix: no gift-first flow), lookalike names (fix: show rarity/icons).
- See [[Security and Anti-Exploit]], [[Policies, Safety and Age Ratings]].

## Parties / teleport together
- Party UI: invite in-server players, leader starts. Server keeps the party list.
- Use `TeleportService:ReserveServer` + `TeleportAsync` with all members in one call (see [[Publishing and Live Ops]]). Retry failed players.
- Cross-server "join friend": `TeleportService:TeleportToPlaceInstance` with the friend's JobId (from MessagingService/MemoryStore presence). Simpler: rely on Roblox's own Join button.

## Griefing prevention
- Turn player-player collisions off (CollisionGroups) in simulators so players can't block pads or push others.

```lua
local PhysicsService = game:GetService("PhysicsService")
PhysicsService:RegisterCollisionGroup("Players")
PhysicsService:CollisionGroupSetCollidable("Players", "Players", false)
-- set every character BasePart.CollisionGroup = "Players" on CharacterAdded (and DescendantAdded)
```
- PvP opt-in only (toggle or arena). Never let strong players kill weak ones in the lobby.
- No player-built text/signs without filtering. Rate-limit emotes/pings/trades.
- Hide/blur other players' pets option for low-end phones and crowded spawns.

## Spectating
- Camera follows another player's Humanoid (`Camera.CameraSubject = other.Character.Humanoid`). Left/right buttons cycle players. Good when waiting for a boss/round.
- Make it client-only; nothing to trust.

## Server bosses as co-op glue
- A big boss every 10 min that everyone fights together; rewards scale with damage share but everyone who hits gets something.
- Countdown in the HUD and a teleport button. Our game: ServerBosses (queue 30 s, first spawn/interval 600 s, see Claude Technical Notes).
- Shared goals ("server hatched 1,000 eggs: 2x luck for 10 min") make strangers useful to each other.

## Checklist
- [ ] Invite button (with `CanSendGameInviteAsync` check) and friend boost shown in HUD.
- [ ] Referral rewards: one per invitee, capped, saved.
- [ ] Private servers cheap or free.
- [ ] All player text filtered; chat via TextChatService; game playable without chat.
- [ ] Player collisions off; PvP opt-in.
- [ ] Leaderboards: leaderstats short; global boards refresh <= every 60 s and handle huge numbers.
- [ ] Trading (if any): server-only, double confirm, atomic save, `IsPaidItemTradingAllowed`.
- [ ] UI says "Friends", not "Connections".
- [ ] Multiplayer tested with 2+ clients ([[Testing and QA]]).

## Mistakes we've made / common mistakes
- Fighters slid around for other players because the server had no Animator; punch animations needed relaying (Lessons Learned).
- Calling `IsFriendsWith`/`IsInGroup` every frame (web calls, throttled). Cache.
- Rewarding favorites/likes (rule break) or rewarding invite *sends* (spam).
- Relying on chat for core gameplay after age checks.
- Trading with client-side item lists = dupes.
- Global boards with raw huge numbers overflowing OrderedDataStore.
- Two scripts both setting `OnIncomingMessage`; one silently wins.

## Sources
- [Optimizing Discovery (Roblox newsroom, Jun 2026)](https://about.roblox.com/newsroom/2026/06/optimizing-discovery-great-games-reach-millions-players-roblox)
- [Improved Recommended For You algorithm](https://devforum.roblox.com/t/boost-your-discovery-with-the-improved-recommended-for-you-algorithm-and-analytics-for-creators/3587441)
- [Cross-Server Chat and Chat Summaries are live](https://devforum.roblox.com/t/cross-server-chat-and-chat-summaries-are-now-live-plus-chat-roadmap-updates/4632665)
- [Age Check Requirement to Chat Now Live Globally](https://devforum.roblox.com/t/age-check-requirement-to-chat-now-live-globally/4226101)
- [Age Check to Chat fast-follow roadmap (Mar 2026)](https://devforum.roblox.com/t/march-26-2026-an-update-on-our-age-check-to-chat-fast-follow-roadmap/4539685)
- [Friends Are Back! Expanding Trusted Friends](https://devforum.roblox.com/t/friends-are-back-expanding-trusted-friends-for-a-new-way-to-chat-and-play/4554217)
- [Player invite prompts](https://create.roblox.com/docs/production/promotion/invite-prompts)
- [Friend referral system](https://create.roblox.com/docs/production/promotion/referral-system)
- [Avatar Editor Service](https://create.roblox.com/docs/players/avatar-editor)
- [Paid random items / PolicyService](https://create.roblox.com/docs/production/monetization/paid-random-items)
- [Creator Roadmap 2026: Fall Update](https://devforum.roblox.com/t/creator-roadmap-2026-fall-update/4880208)
