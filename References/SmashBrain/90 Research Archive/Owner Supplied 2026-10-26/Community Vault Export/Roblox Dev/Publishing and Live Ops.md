> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Publishing and Live Ops

How to ship updates, run servers, change values live, test changes with real players and recover from a bad update. Checked 2026-10-02.

## This project (read first)
- The owner publishes. Claude cannot publish or save the place. Claude finishes work, runs the tests, then tells the owner exactly what changed and asks them to republish.
- Studio crashes lose everything since the last save. After any big change, tell the owner to press **Ctrl+S right away**, before more work (see Lessons Learned).
- Place 70614926971178, universe 10767673359 (see Claude Technical Notes).
- Claude reads the Creator Dashboard daily (see How Claude Works, Analytics Guide). After a publish, the next check should look at errors and the funnel first.

## Publishing flow
- **File > Save to Roblox** (Alt+S on Windows) uploads a new *saved* version. Players do not get it.
- **File > Publish to Roblox** (Alt+P) makes a new *published* version. New servers start on it; old servers keep running the old version until restarted.
- Publishing only covers the open place. In a multi-place universe, publish each changed place.
- Packages: publish changed packages first, or places using them keep the old copy.
- **Version history**: Creator Hub > Creations > the game > Places > the place > Version History. Every save/publish is a version with date and author.
- **Rollback**: in Version History pick a good version > **Restore**. That makes it the newest published version. Then restart servers (below). Or in Studio: open the old version, then publish it.
- Before publishing: Ctrl+S, run the test suites ([[Testing and QA]]), check the Output window is clean.

## Restarting servers after an update
Creator Hub > Creations > game > **Configure > Server Management** (revamped 25 Mar 2026).
- **Restart only servers with outdated versions**: tick this. Servers already on the new version stay up.
- You can pick which place versions to restart, per place.
- **Delay**: matchmaking stops sending new players to old servers, existing players get time to leave, then they are migrated.
- A preview shows how many servers and players will be affected.
- Players are **migrated** to new servers on the latest version (this is the built-in "soft shutdown"; since March 2024 a custom soft-shutdown script is not needed).
- Shutting down one server shows players a "Disconnected" popup with Reconnect.
- Older names you may still see: "Restart servers for updates" / "Migrate to latest update". Same idea.
- Players lose anything not saved. Make sure `BindToClose` saves every profile (see [[Data and Saving]]).
- Restarts have been reported to miss some servers. Check the server list after, restart again if needed.
- "Upcoming restart notifications" (an engine event to warn scripts before a restart) were only planned in March 2026. Unverified whether shipped.

```lua
-- Last-chance save on shutdown (restarts, migrations, crashes of the process)
game:BindToClose(function()
	if game:GetService("RunService"):IsStudio() then return end
	for _, plr in game.Players:GetPlayers() do
		task.spawn(saveProfile, plr) -- your save function
	end
	task.wait(3) -- whole callback must finish within ~30 s
end)
```

## Join problems (error 279 and friends)
Error 279 = "failed to connect" (ID=17 etc.). Checklist:
- Did the server script crash or hang on start? Look at the server console / Error report in Creator Hub.
- Huge map or many parts loading at once? Keep StreamingEnabled on.
- Player's firewall/antivirus/VPN/school network (most common for one player).
- Roblox outage? Check status.roblox.com.
- Teleports to a reserved server that already closed.
- Private place / wrong allowed devices / age rating blocks the player.
- Just after a publish: old servers can disconnect players during migration. Usually fixes itself.

## Experience settings
- **Genre + subgenre**: one each, shown on the game page, used in genre charts ("Trending in Simulation"). Can change only once every 3 months. Genres include Simulation (Idle, Incremental Simulator, Physics Sim, Sandbox, Tycoon, Vehicle Sim), Action (Battlegrounds & Fighting...), RPG, Obby & Platformer, Roleplay & Avatar Sim, etc. For our simulators: **Simulation > Incremental Simulator**.
- **Description**: first two lines matter most. Include update log, codes, what to do. Avoid emoji spam and "like the game for..." promises. See Getting Players.
- **Max players (server size)**: bigger servers = more people to play with, more server load. For kid simulators 10-16 is typical; 1-4 feels empty. Co-play is a ranking signal ([[Social and Multiplayer]]), so leave room for friends to join.
- **Server fill** (per place): "Roblox optimized" (default, keeps spare slots for friends) vs "Maximum" vs custom reserved slots. Keep the default unless you have a reason.
- **Private servers**: free or a Robux price per month. Cheap/free private servers raise intentional co-play. Paid ones are a small steady income.
- **Allowed devices**: phone, tablet, computer, console, VR. Turn console on only if gamepad works ([[Testing and QA]]).
- **Maturity & Compliance questionnaire** must be done to be public (see [[Policies, Safety and Age Ratings]]). From Nov 2026 a shorter version for most 16+ creators.
- **Security**: "Enable Studio Access to API Services" (DataStores in Studio), "Allow HTTP Requests", "Allow Third Party Sales/Teleports". Only turn on what you need.
- **Team Create** and **collaborators**: Collaborate tab in Studio or Creator Hub > Collaborators. Give the lowest role that works (Play / Edit). Team Create now needs an age check.
- **Group ownership**: groups can own games; group roles control who can edit/publish and see revenue. Easier than moving a game later. Revenue goes to the group funds.

## Places and universes
- A universe (experience) holds one start place plus extra places. Each place has its own servers and version history. See [[Places and Universes]].
- DataStores, products, passes, badges and configs belong to the universe and are shared by every place.
- Separate places are worth it for huge separate worlds, lobbies vs matches, or a **test place**. Otherwise one place is simpler (our game: one place, worlds far apart in space).

## TeleportService and reserved servers
```lua
local TeleportService = game:GetService("TeleportService")
-- Send a party to a private copy of a place
local code = TeleportService:ReserveServer(placeId) -- server only
local opts = Instance.new("TeleportOptions")
opts.ReservedServerAccessCode = code
opts:SetTeleportData({ from = "lobby" })
local ok, err = pcall(TeleportService.TeleportAsync, TeleportService, placeId, partyPlayers, opts)
```
- Always pcall and retry; handle `TeleportInitFailed`.
- Teleport data from the client can be faked; never trust it for rewards.
- Teleports do not work in Studio (planned for early 2027).

## Open Cloud (APIs from outside the game)
Use API keys made in Creator Hub > Open Cloud > API Keys with only the scopes needed. Never put keys in game scripts or notes.
- **Place publishing**: POST a .rbxl/.rbxlx to publish a place version (for CI/Rojo pipelines).
- **Messaging**: publish to a MessagingService topic in live servers (e.g. global announcements, "restart in 5 min").
- **DataStores / OrderedDataStores / MemoryStores**: read and fix player data from outside.
- **User notifications**: send experience notifications to opted-in players (needs 100+ visits, a notification string made in Creator Hub, `payload.type = "MOMENT"`). In-game: `ExperienceNotificationService:PromptOptIn()` to ask players.
- **Configs** and **Experiments**: Open Cloud API for configs was requested and "in progress" (unverified if shipped).
- **Developer push notifications** for opted-in players: announced RDC 2026, late 2026.
- **Analytics**: custom dashboards and analytics alerts shipped in 2026; an "analytics agent" (plain-language questions) and journey (Sankey) analytics are late 2026. A public analytics Open Cloud API is unverified.

## Live config without republishing: Experience Configs
Shipped late 2025. Key/value settings changed in Creator Hub (or Studio **File > Open Configs**) that reach live servers in seconds, no publish, no restart.
- Types: string, number, boolean, JSON (100k chars). Up to 1,000 configs.
- New edits are **staged** first: visible only in your Studio playtests. Then **Publish now** (15 s - 1 min) or **Publish over 15 min** (gradual).
- History page with author + message; **Restore** reverts.
- Conditions (country, language, new/returning, payer, platform spend...), up to 20 per key.
- **Server only.** Send values to clients yourself (attributes or a remote).

```lua
local ConfigService = game:GetService("ConfigService")
local snap = ConfigService:GetConfigAsync()
local eventOn = snap:GetValue("halloween_event") or false
snap:GetValueChangedSignal("halloween_event"):Connect(function()
	eventOn = snap:GetValue("halloween_event")
	workspace:SetAttribute("HalloweenOn", eventOn) -- clients read this
end)
-- In Studio: ConfigService:SetTestingValue("halloween_event", true)
```
Good uses: event on/off, boss HP, drop rates, prices shown in-game (not product prices), feature kill switches. Always have a safe default if the key is missing.

Older alternatives (still fine): MessagingService broadcast, a MemoryStore/DataStore "flags" key polled every minute.

## A/B testing: Experiments
Creator Hub > game > **Experiments**. Built on configs.
- **In-game experiments**: control + up to 2 variants of config values. **Matchmaking experiments**: one at a time.
- Assignment is per player via `ConfigService:GetConfigForPlayerAsync(player)`; calling `GetValue` on it enrolls the player.
- Runs 14-60 days, decision at day 14. Metrics: D1/D7 retention, playtime, session time, ARPU, ARPPU, payer conversion.
- **Early harm detection**: in the first 24 h, playtime/ARPU/conversion checked every 5 min; alerts if clearly worse.
- Segmentation/targeting shipped 2026.
- Under ~1,000 DAU results are weak; the tool shows the minimum detectable effect. Small game = test only big changes.
- Can't edit a running experiment or run two on the same key.

```lua
local snap = ConfigService:GetConfigForPlayerAsync(player)
local firstEggPrice = snap:GetValue("first_egg_price") or 100
```

## Testing before going public
- **Experience Betas** (Dec 2025): Settings > Privacy Public > "Enable beta mode". Playable by link/search/ads, hidden from recommendations; beta data does not count toward ranking after launch. 10 min cooldown to re-enter beta.
- **Early Testing** (announced, late 2026): invite up to 10 age-checked friends of similar age to an in-development game. Not shipped as of 2026-10-02 (unverified).
- A **separate test universe** for risky changes (own DataStores).

## Update cadence and content
- Update every 2-4 weeks. Publish Friday afternoon or Saturday morning (US time) when kids are on. Never publish right before you sleep.
- Each update: one headline feature + small fixes + a code.
- **Update log**: in-game board/popup and top of the description. Date + 3-5 bullets kids can read.
- **Codes**: server-side table (or a config), case-insensitive, one use per player saved in profile, expiry date. Post codes in description, group, Discord.
- Put the update name in the game title briefly ("[UPDATE 3]"), remove it after a week.

## Events
- **Roblox Events (Creator Hub > Engagement > Events)**: schedule an event with a time and thumbnail; players can mark "interested" and get reminded; shows on the game page. Use for every update.
- **Limited-time events (holidays)**: 1-3 weeks. Structure: themed map area or decoration, event currency, a limited pet/item, event quests, a countdown. Turn on/off with a config key, not a publish. Keep event items after the event (players hate losing them).
- Plan holiday dates early: Halloween, Christmas/winter, Easter, summer.

## After a bad update
1. Look at errors (Creator Hub > Monitoring / Error report) and the Output of a live server (F9 console > Server).
2. If it breaks saving, purchases or joining: **rollback at once** (Version History > Restore, then restart outdated servers).
3. If it is a value problem: fix with a config, no publish.
4. Tell players (group shout / description / Discord): what broke, that it is fixed, compensation code if fair.
5. Write it in Lessons Learned.

## Monitoring after release
- First hour: error report, crash rate, CCU, join success, purchases still granting.
- First day: funnel and D1 retention vs before (Analytics Guide). Analytics alerts can warn automatically.
- Watch Server Memory / heartbeat in the console for leaks ([[Performance and Optimization]]).
- Late 2026: Observability platform (session traces). Unverified until it appears.

## Communication
- **Group**: owner group shout for updates, group wall closed or moderated. Group membership can give a small perk (see [[Social and Multiplayer]]).
- **Discord**: link only for 13+ (Roblox only allows social links shown to eligible users). Use the official "Social links" in game settings.
- **Description**: always current; old update text removed.
- **Experience notifications** and Events to bring players back.

## Name protection
- Unverified: no official "name protection" feature found. Protect the brand by owning the group name, the game name in the group, and the Discord. Report copycat games through the standard report/DMCA flow (see [[Business and DevEx]]).

## Checklist
- [ ] Ctrl+S done; owner told to save.
- [ ] All test suites pass, Output clean ([[Testing and QA]]).
- [ ] Phone layout checked.
- [ ] Description/update log/codes updated.
- [ ] Owner publishes; restart **outdated** servers with a short delay.
- [ ] Check error report and live server console within 1 hour.
- [ ] Check funnel/retention next day; rollback plan ready.
- [ ] Event scheduled in Creator Hub if it's a real update.
- [ ] Vault notes (Changelog etc.) updated.

## Mistakes we've made / common mistakes
- Studio crashed and lost unsaved work. Save after every big change.
- Telling the owner "it's live" when only Studio has it. Claude can't publish; say "ready to republish".
- Publishing without restarting servers, so half the players stay on the old version for hours.
- Forgetting `BindToClose`, so restarts lose a few minutes of progress.
- Testing DataStores in Studio on the live universe and wiping real data.
- Big value changes by republishing at night with no way to undo. Use configs.
- Putting Open Cloud API keys in scripts.
- Event items vanishing after the event.

## Sources
- [Release game updates](https://create.roblox.com/docs/projects/update-games)
- [Revamped Server Restarts and Server Management (Mar 2026)](https://devforum.roblox.com/t/revamped-server-restarts-and-server-management/4537709)
- [Experience configs](https://create.roblox.com/docs/production/configs)
- [Configs and experiments live](https://devforum.roblox.com/t/live-now-use-configs-and-experiments-to-grow-your-game-faster/4051385)
- [Experiments](https://create.roblox.com/docs/production/experiments)
- [Roblox newsroom: analytics and experimentation (Aug 2026)](https://about.roblox.com/newsroom/2026/08/optimize-testing-live-updates-roblox-analytics-experimentation-platform)
- [Experience Betas](https://devforum.roblox.com/t/a-new-way-to-test-before-launch-experience-betas/4144485)
- [Creator Roadmap 2026: Fall Update](https://devforum.roblox.com/t/creator-roadmap-2026-fall-update/4880208)
- [RDC26: What We Announced](https://devforum.roblox.com/t/rdc26-what-we-announced/4865880)
- [Genres](https://create.roblox.com/docs/production/publishing/experience-genres)
- [Experience notifications](https://create.roblox.com/docs/production/promotion/experience-notifications)
- [Open Cloud user notifications](https://create.roblox.com/docs/cloud/guides/experience-notifications)
- [Data stores (Studio access)](https://create.roblox.com/docs/cloud-services/data-stores)


## Calendar template
4-Week-Calendar-Template — Fri hype → Sat drop → Sat Admin Abuse (LiveOps Planner).
