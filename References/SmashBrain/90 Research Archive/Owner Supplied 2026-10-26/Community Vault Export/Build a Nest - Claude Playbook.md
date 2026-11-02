> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Build a Nest - Claude Playbook

Everything Claude has learned working on Build a Nest, in one place. **Read this first at the start of every Build a Nest session.** Keep it up to date: when something new is learned, add it here (and the dated story to [[Changelog]] / [[Lessons Learned]]).

Related: [[Build a Nest]] · [[Design Rules]] · [[Lessons Learned]] · [[Asset IDs]] · [[Reference Images]] · [[Open Items]] · [[Claude Technical Notes]]

## 1. The owner's rules (always)
- **At the start of EVERY task: check the vault (grep Request History + Design Rules + this playbook for the feature) and load the matching skill** (roblox-dev:roblox-ui for UI, roblox-world-builder for map pieces, roblox-dev:roblox-datastores for saves, roblox-dev:roblox-security for remotes/purchases...). Owner repeated this on 2026-10-03.
- **The game stays PRIVATE until the owner says so.** Publishing a version does not change privacy; check `develop.roblox.com/v1/universes/10768992924/configuration` privacyType after publishing.
- **Look in Obsidian FIRST, every task.** References are embedded in `Request History/YYYY-MM-DD.md` (grep the feature name: chest, leaderboard, lever...). Also [[Reference Images]], `Roblox Dev/*.md` (how-to + Roblox rules), `Growth/*.md`. The owner has asked for this many times.
- **Save EVERY picture the owner sends into `Reference Images/`** with a clear name, and list it (with what it is for) in [[Reference Images]]. Check for duplicates by file contents (md5) first. Chat images are in the session's `images/` temp folder.
- **Write everything learned into the vault** after every change: [[Changelog]], [[Open Items]], [[Build a Nest]], [[Lessons Learned]], [[Design Rules]], this playbook.
- **Claude saves (Ctrl+S) AND publishes (Alt+P)** after every finished, tested change, then confirms the publish (section 4).
- Only Build A Nest (place 119938059621807, universe 10768992924, group Swoozy Games 33045014). Never touch +1 Anime Awakening.
- Owner Roblox user id **3744109040** (ezeefu4).
- Never add to the owner's save while testing; Claude MAY stop the owner's play test whenever it needs to make changes (owner 2026-10-03: "you can just stop playing whenever you want").
- Kids game: grade-3 words, honest numbers, no fake timers / fake stock.
- Style: Studs look, FredokaOne, faint UI studs, square HUD tiles, same-size buttons per row. Icons: Free Icon Pack 256px "1st Outline" (use "2nd Outline" when the icon lacks the dark outer stroke, e.g. the up arrow). Music only 1840684529 "Cool Vibes" (since 2026-10-04). One badge only (Welcome).
- No z-fighting, no overlapping parts, no lag. No `--` comment in the middle of a line before code (run `.tools/comment_scan.py`).
- Rewards: never reward likes / favorites (Roblox rule). Community Chest rewards joining the group only.

## 2. Files and install
- Source of truth: `.tools/BuildANest/NestConfig.luau`, `NestServer.luau`, `NestClient.luau`, `NestLoading.luau`, and `.tools/NestWorldBuilder.luau` (rebuilds `Workspace.World`).
- Serve `.tools` locally: `python -m http.server 8766 --bind 127.0.0.1` (background, timeout 7200000; it stops after 2 h, restart when needed).
- Install in Edit mode: `HttpService.HttpEnabled = true`, `GetAsync` each file into `.Source`, `loadstring(GetAsync("NestWorldBuilder.luau"))()`, HttpEnabled false. Compare byte sizes with `wc -c` (Python writes CRLF on Windows: +1 byte/line, harmless).
- In the world builder, read NestConfig with `loadstring(ReplicatedStorage.NestConfig.Source)()` (a `require` in Edit mode returns an old cached copy).
- Studio `studio_id` changes when Studio restarts: call `list_roblox_studios` first. Studio has crashed before: **save right after any change you can only make by hand in Studio**.

## 3. Testing
- `ServerStorage.NestTest:Invoke("selftest")` (Studio only): ~59 checks. It is **silent** (pop-ups disabled during the test) and restores the profile afterwards. Other commands: cash / act / get / give / reset / offline.
- Every change: comment scan → install → selftest → play test + screenshots (`screen_capture` with camera position) → console clean → stop → save → publish → confirm → vault.
- The test account owns every pass in Studio (8x luck etc.): check balance at luck 1 too.
- Studio uses its own stores (`BuildANest_Studio_v2`, `..._Gifts_Studio_v1`, `BuildANest_LBStudio_*`); live saves are never touched by Studio tests.
- AlwaysOnTop BillboardGuis and some SurfaceGuis don't show in `screen_capture` from far: check from close up before "fixing".

## 4. Save, publish, confirm
- PowerShell: bring the "Build A Nest [🐦] - Roblox Studio" window to the front (Alt key trick + SetForegroundWindow, retry 4x, only send keys if it really is in front), Ctrl+S, then Alt+P.
- Confirm in the browser (logged in): `fetch('https://develop.roblox.com/v1/assets/119938059621807/saved-versions?limit=10&sortOrder=Desc', {credentials:'include'})` → newest `isPublished: true` with a fresh time. (`limit` must be 10/25/50/100.) The public games API hides the game while it is content-restricted.
- If Alt+P doesn't publish (version stays published=false): UI Automation - expand the "File" menu item, poll for the "Publish to Roblox" MenuItem (it can take a moment to appear) and Invoke it. Then re-check.
- If Studio's window is small, the 3D view may not render in screen_capture: maximize it (ShowWindow 3).
- If the browser is logged out: open `https://www.roblox.com/login` in the pane and ask the owner to log in (never type passwords).

## 5. Creator Hub (browser)
- **New developer product:** `.../experiences/10768992924/developer-products/create`. Fill `input[name=name]`, `textarea[name=description]`, `input[name=price]` with the native value setter + input events; turn off `button[role=switch]#isRegionalPricingEnabled` (managed pricing OFF); click "Save Changes". Verify via `apis.roblox.com/developer-products/v2/universes/10768992924/developerproducts?limit=50`.
- **Icons:** generate with `.tools/BuildANest/img/make_store_icons.py` (house badge style, FredokaOne from Roblox's font folder). Upload the PNG through Studio `upload_image`, wait until `thumbnails.roblox.com/v1/assets?assetIds=...` says Completed, fetch that CDN image as a blob in the page and put it into `input[type=file]` with a DataTransfer. Every product and pass must have an icon (audit: products API + `game-passes/v1/universes/.../game-passes?passView=Full`).
- **Price audit:** game price (C.Robux) must equal dashboard `UserBasePriceInRobux` for every item; all on sale; every id exists. Last audit 2026-10-03: 4 passes + 14 products OK.
- **RTBF (data deletion):** Monitoring > Data stores > RTBF Deletion. Standard Key for profile/gift stores, **Ordered Key** for leaderboards: store name, key `{UserId}`, scope `global`. Add a template for every new store with player data. Current (8): Profiles_v2, Profiles_v1, Studio_v2, Gifts_v1, LB_PerSec, LB_Rebirths, LB_Height, LB_Earned (old TOP CASH store, no longer written). Page: create.roblox.com/dashboard/creations/experiences/10768992924/analytics/data-stores?activeTab=RtbfSetting (the list only updates after a reload).
- Max Players = 6 (Places > Access).

## 6. Studio tricks
- Studio scripts can't publish meshes (`CreateAssetAsync` not available). **Import a model:** Windows UI Automation: expand the "File" menu item, Invoke "Import"; in the "Open 3D File" dialog focus it, Alt+N, type the path, Enter; screenshot the "Import Preview" window and click "Import" (bottom right). Blender FBX comes in at 100x (cm) and rotated: scale 0.01, fix orientation, set PivotOffset upright.
- Blocky / studded things (birds, chest, lever, boards) are better built from parts in code than in Blender: they match the stud style and are easy to recolour.
- Never key a weak table by Instances (entries vanish at once); store per-part data as attributes.
- Big flat ground parts: `CastShadow = false` (self-shadow looked like flickering texture).
- `announce()` clears its ScreenGui: call it before adding confetti.
- Client-side looks (podium animation, dashed rings, wing flap, run speed) live in NestClient; the server decides results only.

## 7. Game systems map (where things are)
- Roll: server picks + bumps `Rolls`; client animates (lever, silhouettes, bounce, flash). Podium shapes = `ringLook()`.
- Two podiums per plot (v53): `RollStation` "RINGS" (rings: Offer / Rolls / BestTier, Action "Roll") and `BirdStation` "BIRDS" (birds: BirdOffer / BirdRolls / BestBird, Action "RollBird", prompt "BirdRollPrompt"). Client podium code is per kind: `KINDS` table in NestClient (`ringMake` / `birdMake`, `hover`), `podium[player][kind]`. Best bird = cash multiplier `C.BirdBoost` (perSec + offline). Nest birds use the best bird's colours. Add a bird: append to `C.Birds` (Boost, Price, Weight, Color, Wing).
- Plot layout (v53): 96 x 80, PLOT_X 106, podiums at the back (x = -inward*38, z +-9.6), nest at inward*8 (cells 8 studs, rim max ~29), collect pad front corner, mailbox beside it along the side fence (inward*(hx-25)), chest the other front corner. Decor lanes are 32 wide (fences z +-40 / +-72).
- Tutorial: `tutorial()` + `rollStep()` in NestClient, profile `Tut` (0 = running, 2 = done; set to 2 when the first ring is placed). New players (`newPlayer()`) see only Build + cash. One line, no sub-line, always spotlight the thing to tap. Rebirth hint when `rbReady` and Rebirths == 0.
- New rings: after release, ALWAYS append to the end of `C.Pieces` (BestTier is a position in that list). Before release (game private, no real saves - true on 2026-10-03) the list can be reordered freely. Add a bird colour (BIRD_LOOK), a podium shape (`ringLook`), and check the tallest nest stays under the owner sign.
- Shop: passes, cash packs, Starter Pack, 2x Cash 15 min (6 R$), Server Luck, limited pack (`C.LimitedPack`, real end time - make the next one before it ends), gifts (`C.Gifts`, gift store), Claim x3.
- Community Chest: big chest in each plot's front corner (v53), walk into the dashed square → Group Reward popup.
- Leaderboards: 3 ordered stores, written every 2 min + on leave, read every 60 s, 3 boards at each end of the path.
- Analytics: onboarding funnel + recurring funnels (Roll, Shop, Starter, OfflineX3, Rebirth, Codes, Boost, Gift), economy events, progression, "Rolled" custom event.
- Shapes live in NestConfig: `C.RingParts(pc, R, H)` (woven ring + its pieces) and `C.BirdParts(b)` (bird; returns parts + feet y). Used by the server nest, the client podium (`ringMake` / `birdMake`) and icons (`modelIcon` / `swatch` / `birdIcon`). Ring materials: `RING_MAT` (`pc.Mat`). Inventory hover stats: `showItemTip()`.
- Birds: profile `Birds` (owned, not placed) + `Perch` (`["x,z"] = birdId`). Income = `C.Income(grid, perch)` (each stack x (1 + its bird's boost)). Placing a bird = Action Place with a bird id; Pickup takes the bird first. Start bird `C.StartBird`.
- Day/night: a NestServer loop turns `Lighting.ClockTime` and sets `ReplicatedStorage.Night`; perSec x `C.NightBoost`. NestTest "clock" jumps the time. The builder never touches Lighting (owner preset "Simulator").
- Stack popup: `StackStatAnchor` BillboardGui in NestClient (nearest stack within 6.5 studs, any plot).
- Funnels: onboarding list `FUNNEL` + step names `F.*`; recurring `FUNNELS` (max 10).
- Run speed: 24 on your plot, 32 elsewhere (client `WALK, RUN`).
- Studio play tests start as a NEW player (`C.StudioFreshStart`), so the tutorial runs every time. To test with progress, use NestTest give/cash or set it false.
- Active boosts: `boostIcon()` row bottom-right (ActiveBoosts holder) - add new timed boosts there.
- Loading screen: click anywhere to skip; birds in fixed slots so they can bob.
- Owner sign: `ownerSign(plot, player)` in NestServer, anchor `OwnerSignAnchor` 70 studs above the middle of each plot (clear of the tallest nest); your own sign shows only when zoomed out past 45 studs (`SIGN_ZOOM`), other players' signs always. Chest "FREE" sign: only your own plot's is shown (client loop).
- Avatar pictures (`GetUserThumbnailAsync`) don't load in Studio test sessions; they do live.
- Billboard signs that stand next to each other: use `fitText()` in NestServer + a studs-sized `UDim2.fromScale` BillboardGui, so they shrink with distance instead of overlapping.
- Come-back rewards (v64): `C.Daily` (7 days, profile `Daily = {Day, Last}` UTC day numbers) and `C.Playtime` (server `playStart` / `playGot`, this visit only). Rewards via `giveReward()`; client tiles in the Rewards holder; window "Daily". Golden Chick is in `C.ExclusiveBirds` (not rollable; `C.AllBirds` for owned lists).
- Get the Rest: server sends Fx "Short" when Buy fails by a small gap (`C.BridgeOk`); client card -> Action "Bridge" -> Robux "Bridge" (product 3716269628) -> grants `d.BridgeNeed` (min $500).
- NestClient is at the 200-register limit: new features go in `;(function() ... end)()`.
- Passes (v66): `C.PassOrder` = shop/gift order; new pass = C.Robux entry + C.PassField + Gift product in C.Gifts + Creator Hub (create, sales page). VIP: `C.VipBoost` in perSec/offline, tag in sync(), Daily x2. Auto Collect: game loop adds straight to Cash.
- Rewards row (right): FREE 2x (ad, hidden unless available) / INVITE / DAILY / GIFT. Next Goal bar top middle. Friend-join reward on PlayerAdded (`C.FriendJoinReward`, `d.FriendJoins`).
- Tap-to-world uses `ScreenPointToRay` + Include filter (cells in Build, own Nest in Pickup).

## 8. Performance rules (v69)
- Nest = `Nest` model with `Stack_x,z` models + `Birds/Bird_x,z`. Place/Pickup -> `rebuildStack(p, key)` (instant). `buildNest(p)` (whole) only for join / rebirth / reset.
- Client placing prediction: `previewPlace()` in NestClient (PlacePreview folder, cleared on the next NestJson change).
- `C.RingParts(pc, R, H, wallsOnly)`: lower rings are walls only (`C.RingWallParts` = 12).
- CanTouch only on CollectPad (builder sets the rest off). NestJson only set when changed; client `readNest()` skips unchanged JSON.
- Budget seen 2026-10-03: whole map ~3,100 parts, 36 rings = 531 parts, server 59 fps, client ~239 fps (Studio PC). Check again after big features: parts (`GetDescendants` count), touch parts, server fps (`workspace:GetRealPhysicsFPS()`), client fps (count RenderStepped for 3 s).
- NestClient is at Luau's 200-register limit: new features go inside `;(function() ... end)()`; check with `loadstring(src)` in Edit before installing.

## 9. How Claude works on this game (the loop, every request)
1. Read the vault first (this playbook, Design Rules, Lessons Learned, Request History, Reference Images) and load the matching skill.
2. Save every picture from the owner into `Reference Images/` + list it in [[Reference Images]].
3. Find the real cause in the code (grep), fix it there; patch files with small Python replace scripts (assert each match is unique).
4. `comment_scan.py`, install (HttpService GetAsync into `.Source`), `loadstring` compile check.
5. Play test: NestTest selftest (all pass), screenshots, read the console, test the exact thing the owner reported (click it, time it, count it).
6. Stop play, Ctrl+S + Alt+P, confirm the new published version + privacy Private.
7. Write it all down: Changelog, Request History (owner's words + images), Lessons Learned, Design Rules, this playbook, Asset IDs, Open Items.

## 10. Marketing assets (v71)
- `Marketing/BuildANest/`: raw captures (raw_*.jpg), thumbnails thumb1-3 (1920x1080), BuildANest_Gameplay_RobloxPage.mp4 (real gameplay, no text/music).
- Remake: stage with NestTest rebirths 2 + give/givebird, hide UI, capture, compose with PIL (see Lessons Learned v71). ffmpeg: imageio_ffmpeg binary.
- Leaderboard stats: Earned / Rebirths / Height. 2x Luck Saturday in luckOf (`RS.LuckSaturday`).
- Galactic items (v73): `C.SecretRings` / `C.SecretBirds`, `C.SecretChance` (1e-6), `C.SecretPick(r, luck, list)` checked before the normal pick in Roll / RollBird; no tier (never change the pool); Fx "Galactic" to all. Thumbnails: `Marketing/BuildANest/make_thumbs.py`.

- **Daily Deal:** `C.Deals` (rotation by `os.time() // 86400`), `C.DealOf(day)`, product key `DailyDeal`; profile `DealDay` (bought), `DealSeen` (day shown at prompt). Add deals to the list; keep each clearly worth more than 15 R$, no fake "was" prices.

- **Analytics map (2026-10-03):** recurring funnels (max 10, all used): Roll, Shop, Starter, OfflineX3, Rebirth, Boost, Gift, Codes, Bird, Chest. Onboarding funnel (first steps). Custom events: Rolled, RolledBird, IndexRing, IndexBird, DailyReward, DailyOpened, PlaytimeGift, CommunityChest, AdWatched, FriendJoined, OfflineClaimed, IndexOpened, FeedbackOpened, InviteOpened, BuildOpened, BridgeShown, SpeedLane. Client-only moments go through `Action "Event"` (whitelist CLIENT_EVENTS in NestServer).

- **Admin panel:** `handlers.Admin(p, d, kind, arg)` in NestServer (owner id check first). Kinds: Message, Luck2x, Luck3x, Cash2x, CashRain, GiveItem, Stop. To add an event: add to TIMED/TITLE + apply(), then a button in the client's `name == "Admin"` panel. Text must go through TextService filtering.
- Weather (v123): `C.Weathers` / `C.Mutations` / `C.WeatherAt(t)` (15 min cycle, 3 min event, `Random.new(slot)` picks it). Server loop every `C.WeatherTick` (5 s) sets RS "Weather"/"WeatherUntil" and runs `mutateNest`. Admin override RS "AdminWeather"/"AdminWeatherUntil" (MessagingService "NestAdmin" kind "Weather"). Mutated birds = "Base:Mutation" ids resolved by the `C.BirdById` metatable; `C.Mutate(id, m)`. Test hook: `NestTest "weather" <Id> <seconds>`. Client: `WEATHER_F` tile (boostIcon order 4) + FX IIFE at the end of NestClient.
- Playtime (v123): `C.Playtime` 12 entries, `handlers.Playtime(p, d, i)` any order; attribute "PlayGot" = "2,5,12" list; personal `d.LuckUntil` (in `luckOf`, attribute "LuckUntil"). Window "Playtime".
- Top row (v123): ScreenGui "NestTop" (TopbarSafeInsets) holds global `TOPROW` = [AdminHolder][NextGoal].
- Weather v125: `C.Weathers[i].EventChance` (per whole event) -> `w.Chance` per tick; `C.WeatherByProduct`; products WeatherRain/Snow/Storm/Rainbow set RS "BoughtWeather"/"BoughtWeatherUntil" (priority: test > admin > bought > schedule). `C.FxTex` particle textures. Mutation looks: colour treatment in `C.BirdParts`, particles + "ShockLight" in NestServer `makeBird` (attribute "Mutation" on the bird model), Rainbow colour cycle + shock flicker in the client bird bob loop, weather LOOK table (atmosphere / clouds / light) in the client weather IIFE. `rainbowText(label)` global.
- Content v127: `C.MaxRebirths`, `C.TokensFor/TokensUpTo`, `C.Upgrades` + `C.UpgradeBonus(id, level)` (used in perSec, luckOf, offline, mutateNest), `C.IndexMilestones`, `C.IndexTotal/IndexCount` (shared by server claim + client window). Profile: Tokens, TokensInit, Upg, MutSeen, IndexGot, GoldRim. Handlers Upgrade / IndexClaim. Windows "Upgrades" (Rebirth Shop) and the Index ("Nests") milestone + MUTATIONS sections. Bird `Shape` field (Phoenix uses the Firebird shape).
- Admins (v133): `C.Admins` / `C.IsAdmin(userId)` / `C.AdminName(player)` in NestConfig. Never check `C.OwnerId` for admin powers again.
- Install the client from `NestClient.min.luau` (run `python strip_comments.py NestClient.luau NestClient.min.luau` first) - the full file is over Studio's 200k Source limit. Quests v134: `C.QuestPool`, `C.QuestsFor(day)`, `questBump(p, d, kind, n)` (global), `handlers.Quest(p, d, i)` (4 = all-done bonus), attributes QuestsJson / QuestReady. Weather queue: global `weatherQueue`.
