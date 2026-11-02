> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Glossary

A-Z of Roblox game-dev words with one-line plain meanings. Checked 2026-10-02.
See also Analytics Guide, [[Monetization Systems]], [[Scripting and Architecture]], [[Genre Playbooks]], [[Studio Workflow and Tools]].

## A
- **Accessory**: an item worn on an avatar (hat, hair, back item), attached by an Attachment.
- **Admin abuse event**: a scheduled live event where the developer uses admin powers to give everyone boosts/rare items; big for CCU spikes.
- **Ads Manager**: Creator Hub tool for paid Sponsored ads and search ads, paid in Robux or ad credit.
- **AFK**: "away from keyboard"; idle play. Many simulators reward AFK time.
- **Age rating / Maturity label**: Minimal, Mild, Moderate, Restricted; set by the content questionnaire. See [[Policies, Safety and Age Ratings]].
- **Age checks / Facial age estimation**: Roblox age verification needed for some features like chat between ages (rolled out 2025-26).
- **Anchored**: a part that physics won't move.
- **Animator**: object inside Humanoid/AnimationController that plays animations; needed on server for others to see them.
- **AnimationTrack**: a loaded animation you can Play/Stop.
- **ARPDAU**: average revenue per daily active user (revenue / DAU).
- **ARPPU**: average revenue per paying user (revenue / payers).
- **Asset**: anything uploaded to Roblox with an id (image, mesh, audio, model, animation).
- **Asset Manager**: Studio window listing all images, meshes, audio and packages in the place.
- **Assistant**: Roblox Studio's built-in AI helper (chat, Planning Mode, playtest agent).
- **Attachment**: a point on a part used by constraints, particles, beams and accessories.
- **Attribute**: a custom value saved on an instance (`SetAttribute`/`GetAttribute`); replicates.
- **Aura**: a glowing visual effect around a character; also the collectible in RNG games.
- **Auto-clicker / Auto-train**: a perk that taps or trains for you; common game pass.
- **Avatar**: the player's character look.

## B
- **Backdoor**: hidden malicious script in a free model (often `require(id)`) that gives someone control of your game.
- **Badge**: an award players earn in a game; costs Robux to create beyond the free daily amount.
- **Banner**: in gacha games, a time-limited summon pool.
- **Beam**: a texture stretched between two attachments (lasers, light rays).
- **BillboardGui**: UI that floats in 3D and always faces the camera (name tags, health bars).
- **BindToClose**: function that runs when a server shuts down; used to save data.
- **Boost**: a temporary multiplier (2x power for 15 min).
- **Brainrot**: internet slang for absurd meme content (Italian brainrot characters); also the collectible units in Steal a Brainrot.
- **Bundle**: several products sold together, usually cheaper per item.

## C
- **CanCollide / CanTouch / CanQuery**: whether a part blocks players / fires Touched / is hit by raycasts.
- **CanvasGroup**: a UI frame drawn as one image so you can fade or round it as a whole; costs memory and redraws when children move.
- **CCU**: concurrent users; players online at once.
- **Checkpoint**: a spawn point you unlock in an obby.
- **Clicker**: a simulator where tapping gives the main currency.
- **Client**: the player's device; runs LocalScripts. Never trust it.
- **CollectionService**: tags instances ("Lava", "Coin") so one script handles all of them.
- **Constraint**: physics joint (Weld, Hinge, Rope, AlignPosition...).
- **Conversion (payer conversion)**: % of players who buy anything.
- **CPM**: cost per 1,000 ad impressions.
- **Creator Dashboard**: the analytics/monetization pages for your games on create.roblox.com.
- **Creator Hub**: create.roblox.com: docs, dashboard, store, talent, forum links.
- **Creator Store**: Roblox's marketplace for models, plugins, audio, images (formerly Toolbox/Library).
- **CTR**: click-through rate; % of people who see your icon/ad and click.
- **Cube 3D**: Roblox's AI model that generates meshes from text.

## D
- **D1 / D7 / D30**: % of new players who come back 1, 7, 30 days later. The main ranking signal.
- **DAU**: daily active users.
- **DataStore**: Roblox's built-in saved data storage for player progress.
- **Decal**: an image stuck to a part face.
- **Developer Product (Dev Product)**: a repeat purchase (currency, boosts, spins).
- **DevEx**: Developer Exchange; converting earned Robux into real money. See [[Business and DevEx]].
- **DevForum**: Roblox's official developer forum (announcements, help).
- **Difficulty chart**: an obby with stages sorted by colour-coded difficulty.
- **DMCA**: copyright takedown request; can remove assets or games.
- **Dupe**: an exploit or bug that duplicates items; ruins economies.

## E
- **Egg / Hatch**: buy an egg to get a random pet; the "hatch" animation reveals it.
- **Elite**: a stronger version of a normal enemy.
- **Engagement-based payouts**: see Premium Payouts.
- **Equip best**: a button that equips the strongest pets/items automatically.
- **Experience**: Roblox's official word for a game.
- **Experience Guidelines / questionnaire**: form that sets your maturity label.
- **Exploiter**: a player using cheats to change their client.

## F
- **FilteringEnabled**: the always-on rule that client changes don't replicate to the server.
- **FOMO**: fear of missing out; limited-time items and events.
- **Free model**: a model from the Creator Store; check for scripts.
- **Funnel**: Creator Dashboard chart of how many players pass each step (tutorial, stage 1, stage 2...).

## G
- **Gacha**: paying/rolling for random units with rarities.
- **Game Pass**: a one-time purchase that gives a permanent perk.
- **Group**: a Roblox community that can own games and receive revenue.
- **GUI / ScreenGui**: 2D interface on the screen.

## H
- **Highlight**: an instance that draws an outline/fill around a model; limited to about 31 visible at once.
- **Hitbox**: the invisible area that counts as a hit.
- **Humanoid**: object that makes a model a character (health, walking, animations).
- **Hyperion**: Roblox's anti-cheat on the Windows client (Byfron).

## I
- **Idle game**: progress happens with little input or while away.
- **Incremental**: a game about numbers going up and multipliers stacking (+1 games).
- **Index**: a collection book of pets/auras; completing sets gives rewards.
- **Instance**: any object in the game tree.
- **IP**: intellectual property (anime, brands); never use without license.

## J
- **Jumpstart / Incubator**: Roblox programs funding promising studios.

## K
- **KPI**: key performance indicator (D1, playtime, ARPDAU).

## L
- **Layered clothing**: 3D clothing that wraps over any avatar body.
- **Leaderboard / leaderstats**: in-game player ranking; `leaderstats` folder shows numbers in the player list.
- **Limiteds**: limited-quantity avatar items that can be resold.
- **LocalScript**: script that runs on the player's device.
- **LOD**: level of detail; simpler models when far away.
- **Luau**: Roblox's language, based on Lua 5.1 with types and speed improvements.
- **Luck**: a multiplier on rare-drop chances in eggs/RNG.

## M
- **MAU**: monthly active users.
- **Managed pricing (price optimization)**: Roblox auto-tests product prices; turn off if HUD shows fixed prices.
- **MaterialVariant**: a custom texture set for a material (our "Studs" on Plastic).
- **MCP**: Model Context Protocol; how Claude talks to Studio and Blender.
- **MemoryStore**: fast temporary cross-server storage (queues, matchmaking, global events); data expires.
- **MeshPart**: a part using an imported or generated 3D mesh.
- **ModuleScript**: a script that returns a table other scripts `require`; for shared code.
- **Monetization**: making money via passes, products, subscriptions, ads, UGC.
- **Morph**: replacing a player's character with another model.
- **Mutation**: a random rare variant (gold, rainbow) that multiplies value.

## N
- **Neon**: glowing material; washed out if overused.
- **NPC**: non-player character.

## O
- **Obby**: obstacle course game.
- **Offline earnings**: rewards for time away.
- **Onboarding**: the first-time player flow/tutorial.
- **Open Cloud**: Roblox web APIs with API keys (upload assets, DataStores, notifications, publish places).
- **OrderedDataStore**: DataStore sorted by number; used for global leaderboards.

## P
- **Package**: a reusable asset that updates everywhere it is used.
- **Part**: basic building block (block, sphere, wedge, cylinder).
- **Pass (Game Pass)**: see Game Pass.
- **Pet sim**: simulator focused on collecting pets from eggs.
- **Place**: one map/file inside an experience; an experience can have many places.
- **PlayerGui**: where a player's ScreenGuis live.
- **Playtime / Session length**: average minutes per play session.
- **Plugin**: a Studio add-on tool.
- **Premium**: ~~Roblox's paid subscription giving monthly Robux.~~ Old paid subscription with monthly Robux. Replaced by **Roblox Plus** ($4.99/month, no monthly Robux, 10%/20% off) on 2026-04-30. (checked 2026-10, source: https://www.businesswire.com/news/home/20260410099173/en/)
- **Premium Payouts**: OLD - Robux Roblox paid for time Premium members spent in your game. Ended 2025-07-24, replaced by **Creator Rewards**.
- **Private server**: a paid or free server only for invited players.
- **ProcessReceipt**: callback that grants Developer Products; must return PurchaseGranted only after saving.
- **ProfileStore**: popular community DataStore wrapper with session locking (successor to ProfileService).
- **Prompt**: `ProximityPrompt` ("Press E") or a purchase prompt.

## Q
- **qPTR / play-through rate**: % of players who click Play from your page or recommendation and actually stay (qualified play-through). Shows if the thumbnail matches the game.
- **Quest**: a task with a reward (daily/weekly).

## R
- **R6 / R15**: avatar rigs with 6 or 15 body parts. R6 is simpler and common in combat games.
- **Rate limit**: cap on how often a player can fire a remote or action.
- **Rebirth / Prestige**: reset progress for a permanent multiplier.
- **Recommended For You**: home page row powered by the recommendation algorithm.
- **RemoteEvent**: one-way message between client and server.
- **RemoteFunction**: client-server call that returns a value; never let the server wait on the client.
- **Replication**: copying changes from server to clients.
- **ReplicatedStorage**: folder seen by both server and clients (shared modules, remotes).
- **Retention**: how many players come back (D1/D7/D30).
- **RNG**: random number generator; random rolls/drops; also the genre (Sol's RNG).
- **Robux (R$)**: Roblox's currency.
- **Rojo / Argon**: tools that sync code from files on disk into Studio.
- **Rthro**: Roblox's taller, realistic-proportion avatar bodies.
- **RunService**: per-frame events (Heartbeat, RenderStepped).

## S
- **Script**: server script (or client if RunContext set).
- **Script Sync**: Studio feature (2026) syncing scripts with files on disk for external editors.
- **Search ads**: paid ads in Roblox search results.
- **Server**: Roblox machine running a game instance; the authority.
- **ServerScriptService / ServerStorage**: server-only folders for scripts / assets.
- **Session lock**: prevents a player's data loading on two servers at once (stops dupes).
- **Shiny / Huge / Golden**: rarer pet variants.
- **Sim / Simulator**: grind-numbers-up genre.
- **Soft launch**: releasing quietly to test metrics before ads.
- **Sound / SoundGroup**: audio objects; groups control volume.
- **Spawn / SpawnLocation**: where players appear.
- **Sponsored**: paid ad placement on the home page/discover (via Ads Manager).
- **StarterGui / StarterPlayerScripts**: folders copied to each player.
- **Steal-a game**: genre where players steal earning units from others' bases (Steal a Brainrot).
- **StreamingEnabled**: only loads parts of the map near the player; lowers memory on phones.
- **Studs**: Roblox's unit of length; also the classic bumpy texture.
- **Subscription**: monthly recurring purchase in an experience.
- **SurfaceGui**: UI drawn on a part's face.

## T
- **Tag**: CollectionService label on an instance (editable in Properties window).
- **TD**: tower defense.
- **Team Create**: live collaborative editing in Studio.
- **Teleport / TeleportService**: moving players between places or servers.
- **Terrain**: Roblox's voxel landscape (grass, water).
- **Texture**: tiling image on a part face (unlike Decal, it repeats).
- **Thumbnail**: game page images/video; icon is the square image on cards. See Thumbnails and Icons.
- **Today's Picks**: Roblox-curated home sort (editorial picks).
- **Top Trending / Up-and-Coming**: Charts sorts based on growth.
- **Trading**: swapping items between players; needs safe confirm UI.
- **Tween / TweenService**: smooth animation of a property over time.
- **Tycoon**: genre where you build a base with money from droppers.

## U
- **UGC**: user-generated content; avatar items made by creators, sellable in the Marketplace.
- **UICorner / UIStroke / UIGradient / UIAspectRatioConstraint**: UI modifiers for rounded corners, outlines, gradients, fixed shape.
- **Union**: parts merged by Solid Modeling; can be slow and "sandboxed".
- **Universe**: the experience id that groups its places (universe id ≠ place id).
- **Update log**: in-game list of changes; good for returning players.

## V
- **ViewportFrame**: UI that shows a 3D model (pet/character previews).
- **VIP**: game pass with boosts and a chat tag.
- **Visits**: total times players joined; cumulative, not a health metric.
- **Voice chat**: spatial voice for age-checked users.

## W
- **Wally**: package manager for Roblox Luau libraries.
- **Weld / WeldConstraint**: joins parts rigidly.
- **Whale**: a player who spends a lot.
- **Win pad**: end-of-stage pad that gives wins.
- **Workspace**: the 3D world folder.

## Z
- **Z-fighting**: flicker when two faces overlap in the same plane.
- **ZIndex / DisplayOrder**: UI draw order inside a ScreenGui / between ScreenGuis.

## Sources
- [Roblox Creator Docs](https://create.roblox.com/docs)
- [Roblox docs - Analytics](https://create.roblox.com/docs/production/analytics)
- [Roblox docs - Monetization](https://create.roblox.com/docs/production/monetization)
- [Roblox docs - Studio MCP server](https://create.roblox.com/docs/studio/mcp)
- [Roblox docs - Script Sync](https://create.roblox.com/docs/scripting/sync)
- [Wikipedia - List of Roblox games](https://en.wikipedia.org/wiki/List_of_Roblox_games)

- Every term has a longer note in the Roblox Wiki.

- Studio-specific jargon (Honkzilla, TAE, BvB, studio.lock...): Swoozy Glossary · [[Swoozy HQ]]
