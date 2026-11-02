> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Systems

Where things live in Studio, for reference.

## Server (`ServerScriptService.AnimeGame`)
- **Core**: player data, power gain, actions (equip, rebirth, potions, quests, settings), revive/downed, toasts.
- **Stages**: stage runs, enemies, win pads, return to lobby.
- **ServerBosses**: 10-minute boss cycle, join queue, fights, drops.
- **Purchases**: all developer products, receipts, Golden Emperor stock, codes.
- **TrainingPasses**: bag passes, 2x Speed, Auto Rebirth.
- **Leaderboards**, **PetPopulation**, **Funnels** (analytics events), **Bootstrap**.
- `MoveReplication`: lets everyone see punches/kicks. `CharacterPodiumEquip`: fighter swaps.

## Client (`StarterPlayerScripts`)
- **AnimeGameClient**: menus (Fighters/Pets/Items/Boosts/Quest/Rebirth/Settings), HUD numbers, enemies, popups.
- **LobbyHUD** + `UI.ReferenceHUD`: the main HUD and Store.
- **TrainingCombatClient**: punching, attacks, gain popups.
- **BossClient**, **ReviveClient**, **WorldsClient**, **TutorialClient**, **NextGoalClient**, **WinPadClient**, **PetFollowClient**, **ButtonJuiceClient**, **MusicClient**.

## Data
- `ReplicatedStorage.GameBalance`: every number (see [[Progression and Balance]]).
- `ReplicatedStorage.EggConfig`: egg contents and pet multipliers.
- `ReplicatedStorage.AnimeGame.Format`: the only number formatter.

## Notable behavior
- Phones: menus turn off the movement joystick while open (it was stealing taps). Buttons use `tapConnect` so slightly-moved taps still count.
- Win pad: checked by the server 10×/s and by your device every frame (server double-checks).
- Lag savers: lobby showcase and pad outlines update 30×/s and only when visible; pet parts welded to the body; decor touch/shadows off.
- Lighting tuned warm and soft; World 2 tinted so snow isn't blown out.

## Lucky Spin, VIP, Premium, notifications (2026-10-02)
- Data: d.Spins (owned), d.FreeSpinAt (next free spin time). Session spins: Bootstrap gives 1 per 20 min of session playtime.
- Server: Core 'Spin' action (free spin first, then owned) picks a prize from GameBalance.SpinWheel.Prizes and sends Feedback 'SpinResult' {Index, Text}; the client wheel lands on that slice.
- Perks: Core.PerkMultiplier(p) = 1 + (VIP 50 + Premium 10)/100, applied to Power (Core.Gain) and stage Wins (Core.AwardWins). Attributes OwnsVIP / Premium (TrainingPasses).
- Notifications: official Roblox "Open Cloud" package in ServerScriptService; TrainingPasses queues each leaving player's free-spin time in MemoryStore SortedMap "SpinReminders" and any running server sends GameBalance.SpinWheel.NotifyMessageId when due.
- Client: Lucky Spin window at the bottom of AnimeGameClient; HUD button = ReferenceHUD group "Spin" (190x192 like Playtime; AnimeGameClient positions it left of BossLobby.Timer, ReferenceHUD layout no longer places it); VIP/Premium/Spin cards in LobbyHUD store.

- See also: [[Swoozy HQ]] · +1 Anime Awakening Hub · Swoozy Template Architecture · Receipts and Security Model
