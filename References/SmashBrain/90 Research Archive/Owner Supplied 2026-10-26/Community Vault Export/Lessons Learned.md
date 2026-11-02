> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Lessons Learned

## 2026-10-18 - UFO for Eggs: check studio.lock before start_stop_play too
- A gameplay-review seat started and stopped Play in "Ufo For Eggs" while the menu-review seat held studio.lock (nothing in the place changed, but it could have killed the other seat's playtest). Check studio.lock BEFORE any start_stop_play, not only before execute_luau - starting or stopping Play is a Studio write like any other.

## 2026-10-10 - Egg VS Egg optimization pass 2 (numbers)
- Measure busy servers with a throwaway server Script made in play (Source set from execute_luau): N real EggSim matches on the real boards, snapshots fired through the real remotes, os.clock totals in a workspace attribute. Use wall time, not frame counts (Studio's server Heartbeat isn't 60 Hz).
- The sim is cheap (0.01 ms per step, 8 boards ~0.2% of a core); the real cost of many fights is NETWORK to spectators (~300 B per snapshot x 20 Hz x boards = ~47 KB/s for 8 boards) and server FireClient time that grows with every watcher. Distance-tiered snapshot rates (20 / 10 / 7 Hz) cut it ~25-40%; the client must then render one snapshot gap behind (`max(0.1, 1.4 x gap)`) or far boards stutter.
- Skip client render of boards outside the camera view (WorldToViewportPoint + half-box margin); snapshots keep arriving so they catch up instantly.
- World SurfaceGui MaxDistance 0 means ALWAYS drawn: cap it client-side (DescendantAdded, StreamingEnabled).
- Workspace streaming properties (StreamingTargetRadius...) can't be read from execute_luau (capability); check them in the Properties panel.
- Python `open()` + write with newline='' turns CRLF files into LF (EggLoading was CRLF): fine for Luau but shows up as a whole-file diff - keep endings.

## 2026-10-10 - local checks without Studio (Lune + selene)
- The Egg VS Egg sim test runs out of Studio in ~10 s: `.tools/EggVsEgg/local/check.ps1` (see Claude Technical Notes "Local checks before Studio"). Run it before every Studio install; Studio is only for Instances, UI, remotes and the server selftest.
- Lune has no `Random`. Roblox's `Random` is the same PCG32 as Luau's `math.random`, and `NextNumber` takes the LOW 32-bit word first - with the words swapped the numbers look fine but every seeded result differs (Common 34.6% instead of 43.5%). Check a shim against `math.randomseed/math.random` before trusting it.
- Selene's defaults are 98% `multiple_statements` noise in our one-line style; keep a deny-list of real-bug lints so the check is 0 or a real problem.

## 2026-10-10 - UI + map checker skills
- `execute_luau` calls time out after ~30 s: long client scans must `task.spawn` and leave the result in an attribute (PlayerGui "UICheck"), read by a second call.
- Studio's renderer can freeze while the MCP still answers: white panels, `screen_capture` times out, play client `ViewportSize` 1x1, tweens (and the loading screen) never finish. GUI numbers are garbage then - check the viewport before measuring. Minimize/restore and resizing the window did not bring it back; it needs a Studio restart.
- Hold the studio.lock with a keep-alive (touch every minute): after 10 minutes another agent may treat it as stale, take it and stop your playtest.
- Invisible solid helper parts (the boards' StandFloor blocks) are reachable with a normal jump - a reachability flood fill with the real jump height finds them; eyeballing never does.

## 2026-10-09 - Egg VS Egg egg + creature art pass
- Front features on the stacked-layer egg (`P.front`) take their depth from the WIDEST layer their Y range touches. Keep every face feature, eye white and crack segment inside one layer (EggLayers lines at y -4.5 / -2.5 / 0.5 / 2.5 / 4.5): crossing a line pushes it out in front of the pupil on top of it (Big eyes lost their pupils) or makes it float in front of the narrower layer.
- Seen from the front (camera at -Z looking +Z), the model's +X is on the viewer's LEFT. Mirrored features (brows, glints) need their angle sign worked out with that in mind - the Angry brows were worried for days.
- A spec-level z-fight scan must check that BOTH faces are open air just outside themselves (push 0.026 studs, test against every part); without that, buried back faces of front features flood the report (103 false-ish hits). Check at scale 1 too: critter heads shrink face space (fs ~0.4-0.6), so offsets that are fine on the egg flicker on the creature - keep nested pieces >= 0.2 units inside their parent's edges.
- Crests / frills / hoods placed in "top space" sit inside a critter's head unless they are offset from the head's back face (`P.T.back`).
- Studio got minimized again between calls: restore with ShowWindow 4 right before each screen_capture, then re-minimize with 7 (owner keeps Studio off his screen). Never capture while another agent's playtest runs - it shoots their client view; wait inside the play server with a `task.wait` loop (the call errors when play stops) instead of polling get_studio_state.

## 2026-10-09 - Egg VS Egg devices + performance
- Phone tap targets without changing the look: give small buttons a transparent child TextButton ("tap pad") sized to 44 px / the UIScale chain, wired to the same handler - do it once inside the shared tapConnect helper, not per button.
- This place has no PlayerModule under PlayerScripts (engine-side), so `GetControls()` fails; hide the thumbstick/jump with `GuiService.TouchControlsEnabled = false` (and back to true) instead. Never `WaitForChild` an optional module inside a mode callback - it leaks a waiting thread each call.
- Fit the DynamicThumbstickFrame from the real buttons' AbsolutePosition (2V2 left edge, tile column bottom), not from layout constants - constants drifted and the frame covered 2V2 on iPhone 14.
- StudioDeviceSimulatorService has no "off" id ("" / "none" fail); reset to hd_1080 (PC preset). Device presets: iphone_14 750x390 (+58 inset), iphone_16_pro_max 832x440, ipad_9th_generation 1080x810.
- Window AbsolutePosition in a ScreenGui with IgnoreGuiInset still reads 58 px less than the screenshot on phone presets - check "under the top bar" in a screenshot, not from AbsolutePosition alone.

## 2026-10-09 - saving Studio without stealing the screen
- SaveStudio.ps1 has to focus Studio to send Ctrl+S (background key messages don't work). It now remembers the window the owner was using, re-minimizes Studio if it was minimized, and refocuses that window ~0.35 s after the keystroke (owner: "don't return the Studio window to my monitor"). A brief flash is unavoidable with keystroke saves; Team Create (cloud autosave) would remove the need, but that is the owner's setting to turn on.

## 2026-10-09 - graphify note updates
- `graphify update .` only re-reads CODE. Notes need the semantic step (subagents per ~20 notes, prompt = the skill's references/extraction-spec.md).
- An incremental merge replaces every re-read note's old nodes; if the new extraction is coarser (big notes skimmed) the shrink guard refuses to write. Then use `.tools/graphify_additive_merge.py <chunk.json>` (adds new nodes/edges, keeps the old ones) and `graphify cluster-only .`. The semantic cache (save_semantic_cache) can rebuild a chunk file if the chunk files were deleted.
- Skip the ~1,000 reference/icon images in semantic runs (each image = its own agent); Reference Images.md already describes every picture.

## 2026-10-06 - Egg VS Egg (parallel subagents)
- Write a CONTRACT.md (instance names, module APIs, remote payloads, coordinate rules) BEFORE launching parallel agents; then server/client/sim/map agents can work at once and fit together on the first install. Forward each finished agent's contract additions to the agents still running.
- When the Claude app closes, background agents stop - resume them with SendMessage (their transcripts survive) and restart the `.tools` http.server; the Studio id changes after a restart (list_roblox_studios again).
- Studio "API access" off -> DataStore UpdateAsync errors "403: Cannot write to DataStore from studio if API access is not enabled." (not the StudioAccessToApisNotAllowed text) - match "API access"/"^403" for a Studio-only throwaway profile, or the player never loads.
- Server auto-bans unknown Act kinds -> before every install grep the client's act("Kind") calls against the server's H table.
- Studio screen_capture draws 3D (world AND ViewportFrames) black after a while; check viewport part counts in code instead of trusting the picture.

## 2026-10-06 - loading screen
- Wrap a loading screen's steps in pcall and run the exit after it: an error inside a step must never leave players on the loading screen.
- The exit wipe takes < 1 s - too fast to screen_capture between MCP calls; hold it with an attribute if you need frames.

## 2026-10-06 - images uploaded through Studio MCP
- upload_image puts the image on the OWNER's account; in a GROUP game `rbxassetid://id` then fails (AssetFetchStatus.Failure) but `rbxthumb://type=Asset&id=ID&w=420&h=420` loads. Use rbxthumb, or upload to the group via Creator Hub for full resolution.

## 2026-10-06 - Roll a Lumberjack UI pass
- Roblox's DynamicThumbstick draws its idle stick at (frame left + 166, frame bottom - 156) (ThumbstickStart.Position) - moving the frame moves the idle stick; read it from ThumbstickStart, don't guess.
- Creator Hub: the managed-pricing switch only saves after a one-time "Managed Pricing" agreement (Terms of Use) dialog - that needs the owner's yes. JS .click() on the hidden checkbox doesn't reach React: click the visible switch.
- A landscape phone is ~370 px tall: a window with a header + tab bar shows ~5 lines; keep text >= 22 px rather than shrinking the window.

## 2026-10-05 - Roll a Lumberjack step 9
- Patch scripts: EVERY replace needs `assert s.count(a) == 1`. One unchecked `s.replace` silently missed (tabs vs spaces) and shipped a nil variable that broke every chop animation in v13 - the selftest (server) can't see client errors: read the client console after each install.
- Auto-ban points must never come from "Roblox said no" checks (UserOwnsGamePassAsync can lag right after a real purchase) or from rate limits (lag bunches real taps). Drop/retry quietly.
- The in-app browser can lose its Roblox login between sessions: version checks then need the owner to log in again (never type passwords).

## 2026-10-05 - Roll a Lumberjack fix list (v13)
- A rig made with CreateHumanoidModelFromDescription keeps a HumanoidDescription that REPAINTS body colours after you recolour parts: destroy it (and BodyColors) before blackening a silhouette.
- R6 shoulders: pivot 0.5 below the arm top (Roblox's C1 y = 0.5). A pivot at the very top makes raised arms swing off the shoulder corner ("stances look broken"). R6 has no elbows: pick poses that read without them.
- Make chops hit: measure where the blade is at the strike frame (clone the rig, freeze the Transforms, read AxeHead vs the trunk) and place each worker at reach x scale + trunk.
- A ScrollingFrame with ScrollBarThickness 0 still draws a faint line: also set ScrollBarImageTransparency = 1.
- Walking up to "the plot" with FindFirstAncestorWhichIsA in a loop skips levels; walk Parent until Parent == Plots.
- Loading "team on the plot" checks must use min(team, unlocked spots) or they wait for the 25 s timeout.

## 2026-10-05 - Roll a Lumberjack step 8 + device sweep
- "Phone = touch AND height < 600" missed iPads (810 tall): the cash sat under the thumbstick and the tiles reached the move area. Use "any touch screen" for the move-area layout.
- Per-letter TextLabels in a UIListLayout need `AutomaticSize = X`, a fixed width per letter makes "I" float in a gap.
- SaveStudio.ps1 -Publish can silently miss (saved version shows isPublished=false): always re-check saved-versions and resend once.
- The saved-versions API only accepts limit 10/25/50/100.
- To screenshot a short-lived BillboardGui effect, clone its frame into a temporary ScreenGui; the play camera snaps back to the character.

## 2026-10-05 - Roll a Lumberjack shop + map
- Creator Hub from scripts: the developer-products / game-passes POST APIs fail from the page ("Failed to fetch"); the forms work. The dashboard is a Next.js app: `window.next.router.push(url)` keeps your JS helpers alive between items, so one call can create 3 items (fill inputs with the native value setter + input events, icon = thumbnails CDN blob -> DataTransfer -> file input, managed-pricing switch off, Save). Passes: create (name, description, icon), then the Sales page (for-sale switch + price + regional switch off).
- Creator Hub lists prices 10% lower for a Roblox Plus viewer (`PriceDiscountDetails` RobloxPlusSubscription); `UserBasePriceInRobux` is the real price.
- Never take a CSRF token from auth.roblox.com/v2/logout (it's how a real logout works) - read it from the 403 of the call you are making.
- Terraced edge ridges: make the end strips grow by the step inset each level so the upper steps meet the side strips (no gaps, no overlaps); check the ridge doesn't bury spawn pieces.
- A Highlight parented to a model dies with it: make a new one per silhouette.
- Pacing bots must clear `ownsPass` too: the owner's account owns real passes (Luck x2 showed on the sign).

## 2026-10-05 - Roll a Lumberjack reference rework
- **StreamingEnabled is ON in new places**: a Model can reach the client before its parts, so `FindFirstChild("HumanoidRootPart")` / `PrimaryPart` were nil and the rigs never animated (no error anywhere). Set `ModelStreamingMode = Atomic` on runtime models the client decorates, and retry when parts are missing.
- **Tweening an unparented NumberValue can stop mid-way** (garbage collected): logs froze in the air ("wood is glitched"). Drive short animations from one RenderStepped loop; give temp parts a Debris backstop.
- R6 joints: set C0/C1 to plain offsets (no rotations) so `Motor6D.Transform = CFrame.Angles(a, 0, 0)` swings an arm forward/up by `a`. A tool blade welded along the arm sits on the arm's +Z side to face DOWN when the arm swings forward.
- Motor6D poses don't apply inside a ViewportFrame (no physics step).
- Catalog search: catalog.roblox.com allows ~1 request / 20 s after a burst; `AvatarEditorService:SearchCatalog` from a Studio client (SortType Relevance - MostFavorited ignores the keyword) has no such limit.
- Luau: a line starting with `(` right after another statement is a parse error - start it with `;(`.
- Long bash heredocs with mixed quotes break in this shell: write the patch as a .py file and run it.
- When the owner's reference and the house default conflict, follow the reference (top-band tutorial, in-world roll station) but keep the launch rule "bought things work by themselves" and say so.

## 2026-10-05 - Roll a Lumberjack foundation
- A client step that runs every frame must never fire a remote every frame: the tutorial's last step sent Tut 60+/s until the server answered = the >60 actions/s auto-ban rule. Guard with a "sent" flag (caught before install).
- `.tools/comment_scan.py` only scans Build a Nest files. For another game run a copy with a glob argument (scratchpad scan.py) - don't edit the shared tool.
- `Players.MaxPlayers` is read-only from Studio scripts: set Max Players 6 on Creator Hub (Places > Access).
- Lumberjacks stood behind their trees (invisible from the path): put workers on the path side of what they work on and scale them up ~20%.
- Studio screenshots were black until the Studio window was maximized (ShowWindow 3) - the vault fix works.

## 2026-10-05 - Catch a Crab icons / anti-cheat
- New uploaded images show nothing (or our placeholder) until Roblox's review finishes (thumbnails API state "Pending" -> "Completed", minutes to hours). Check the state before "fixing" a missing icon.
- Auto-ban only on signals the real client can never produce (unknown remote names, admin-only actions from non-admins); anything lag or bugs can cause (teleport-looking jumps, wrong numbers) is refused, never punished.
- RTBF form on Creator Hub: the type dropdown options are <button>s (Standard Data Store / Standard Key / Ordered Key); inputs rtbf-data-store-name, rtbf-key-pattern, rtbf-scope-pattern.

## 2026-10-05 - Catch a Crab icons / world
- Pink or magenta objects vanish on the magenta key wall: shoot them on a pure green wall instead (make_icons.py detects green from the corner pixel).
- In a playtest something resets the camera every frame (bot moves, client scripts): force icon / screenshot cameras with RunService:BindToRenderStep at RenderPriority.Last + 10, unbind after.
- Edit-mode build scripts must read the config with loadstring(CrabConfig.Source)(): require() in Edit returns a stale copy (a new zone was missing).

## 2026-10-04 - Catch a Crab pacing bot / skill tree
- Paper pacing (price / income) can be badly wrong: walking NPCs that serve one at a time added ~12 s per sale. Measure with a bot that plays the real handlers at human speed (CrabTest "botstep" + a server loop waiting the returned seconds) before trusting a pacing table.
- Tinting a coloured glow image (gold) with ImageColor3 multiplies the colours: blue on gold = muddy teal. For a coloured halo use a white/neutral shape (the hex fill) at low opacity, as a SIBLING behind the button (children always draw on top of their parent with Sibling ZIndex).
- A UI audit that opens and closes every window will also close a popup you're about to screenshot - run it after the shot.

## 2026-10-04 - Catch a Crab admin panel / phone HUD
- Roblox's own menu buttons sit on the LEFT of the top bar: a tile left of NEXT GOAL looked fine in the Studio emulator but was covered on the owner's real phone. Put top-bar tiles on the right and keep the bar's clamp aware of them.
- A row of tiles along the top of a phone HUD runs into the event line under NEXT GOAL; a column beside the right-side stack works (it can go lower than the stack because the jump button is further right).
- Bash heredocs in this tool mangle backslashes / quotes in long Python patches: write the patch to a scratch .py file and run it.

## 2026-10-04 - Catch a Crab customers / HUD
- NPCs from `Players:CreateHumanoidModelFromDescription` come with an Animate LocalScript that never runs (not a player's character) - they slide. Play the tracks from the server through the Animator (default R15: walk 913402848, idle 507766388, point 507770453, toolnone 507768375).
- Their joints are AnimationConstraints: `C0` is read only (TweenService and plain assignment both error). Pose arms with animations instead.
- An error inside a customer run left the NPC standing at the stall forever: on failure, destroy it and schedule the next one.
- Touch screens bigger than a phone (iPad) still have Roblox's jump button (~210 px over the bottom): right-side HUD stacks must end above it too, not only on phones.
- `AbsoluteSize` can lag a frame inside a fit callback - compute sizes from Size x UIScale and the viewport instead.
- Selftests that check luck / cash numbers must turn live events (weather, Admin Abuse, admin boosts) off, or they fail whenever an event is on.

## 2026-10-04 - Catch a Crab loading screen
- Game scripts can't read MaterialVariant ColorMap/NormalMap ("lacking capability Plugin") - the error stops the loading script. Keep texture ids in config (C.MaterialTextures) and preload those.

## 2026-10-04 - Catch a Crab map
- A patch that cuts a file at `s.index("return C")` matched `return C.Admins[...]` inside an earlier function and duplicated half the config. Anchor patches on text that is unique (assert `count == 1`) or on the LAST occurrence (`rindex`).
- Outlined icons from Studio models: build them far away in front of a big magenta SmoothPlastic wall (+ floor), CastShadow off, 300 studs apart so neighbours stay out of frame; screen_capture each with a camera from the bounding box; then key out magenta, keep the biggest blob, erode 2 px, scale to 214 px on 256, dilate the alpha (MaxFilter 15) for the dark outline (`.tools/CatchACrab/img/make_icons.py`). Don't fill holes - a bucket handle is a loop. Delete the staging folder before publishing.
- screen_capture right after opening a window (or right after Play starts) often shows the window EMPTY; the rows were there and the next capture showed them. Check the GUI tree before "fixing" an empty window.
- SaveStudio.ps1 can say "could not focus Studio" while you use another window; retry in a loop and confirm the new version on saved-versions.
- graphify on the vault: if extraction subagents only read the NEW parts of big notes, do NOT use build_merge (it replaces every node from a re-extracted file and wanted to delete 512). Add the new nodes/edges on top of graph.json, then `graphify cluster-only .`. The graphify Python is `AppData/Roaming/uv/tools/graphifyy/Scripts/python.exe` (`graphify-out/.graphify_python`).
- Chat images DO land on disk- Measure UI timing inside the game (a client loop that records when Visible / rows appear) instead of trusting screenshots: the "empty window" was real - U.open waited 2 s on `WaitForChild("PlayerModule", 2)` and this place has no PlayerModule. Never put a yielding call before drawing a window.
- One shared per-player spam timer drops legit requests that come right after another (tutorial step right after a grab). Use a cooldown per action kind (Build a Nest's COOLDOWN table).
- The dim full-screen TextButton under windows already sinks touches, so the joystick doesn't move while a menu is open - no need to disable controls.
- Phone emulator: `user_mouse_input` by instance_path can miss; click the GUI AbsolutePosition centre + the 47 px notch inset in x.
 in the session's `images/` folder when sent as an attachment (the first bucket picture didn't) - copy them into Reference Images right away.
- MapAudit counts rocks sticking up through a see-through, non-collide water surface as clipping ("in Workspace.World.Water") - that's on purpose, ignore those hits.
- The z-fighting scan that MapAudit only described is now a file: `.tools/ZFightScan.luau` (axis-aligned faces, same plane + direction, overlap > 0.3 studs^2, different look).
- Plots around a ring can't keep the 8-stud checker lined up; axis-aligned rows of plots can.
- The "Simulator" lighting preset (ColorCorrection Saturation 0.7, cyan Atmosphere, Bloom 2) turns normal Roblox colours neon. Pick muted base colours and check them in a screenshot under the preset.
- Glass water reflects the sky: under a cyan sky the sea disappeared into it. SmoothPlastic + Transparency ~0.38 + deep blue reads as sea.
- Lighting.Technology can't be read from execute_luau (capability error) - read the other Lighting properties one by one with pcall.
- Max Players: Creator Hub > Places > Access > "Maximum Visitor Count" (form_input + Save Changes); verify with develop.roblox.com/v2/places/{placeId} maxPlayerCount.

Mistakes and discoveries, so they don't happen again.

## Gameplay and balance
- Enemy health assumed 4 hits per second, but attacks are capped at 1.4-1.9. Fights were 3× too long. Always balance against the real attack rate.
- Big jumps scare players off: Stage 3 (62% quit), Stage 6 (51%), rebirth 1 → 2 (55%). Keep steps between stages and rebirths smooth, about 4-10×.
- Quest rewards of 3×-300× best-stage wins cut the whole game from ~4 h to ~1 h. Keep them 0.2-0.5×.
- Golden Emperor 12× was too strong; 3× ("200% better") was your pick.
- Young players: show real numbers (rebirth 1x → 2x, not 0x → 1x), "Ready to Rebirth!" not "Level 11 / 10".

## Multiplayer
- Each fighter needs an Animator on the server, or other players see them sliding.
- Punch/kick animations are local; they're relayed so others see them.

## Mobile
- Roblox's joystick area steals taps over menus. Every full-screen menu must turn the joystick off while open.
- Taps inside scrolling lists turn into scrolls if the finger moves; buttons use a tap helper.
- Test layouts at phone size (about 844×390).

## Code
- A `--` comment in the middle of a line once broke a whole script (Worlds menu). Run the tests and check the console after every change.
- Far stages are 1000+ studs from spawn; load the lobby before teleporting.
- "Studs" is a MaterialVariant on Plastic, not a real material (`Material = Plastic, MaterialVariant = "Studs"`).
- After a Studio restart the MCP can't create scripts in ServerStorage. Keep build helpers in the vault (`.tools/PortalBuilder.luau`) and paste them.
- Run the three test suites one at a time; one long 4-minute call was cut off when Studio crashed.
- SurfaceGuis can look blank in a screenshot right after they are made; take the picture again before assuming it is broken.

## Design
- In Studio the owner owns every pass (8x luck), so odds feel very different from a normal player's. Check balance at luck 1 and at luck 8.
- Roblox Highlight outlines didn't draw on the podium items (fill did). For a glowing outline use parts instead: a SelectionBox for box edges, a slightly bigger, thinner neon copy behind a disc for a rim.
- A BillboardGui centred inside a solid part is hidden by the part; use AlwaysOnTop (with a short MaxDistance).
- Kids get stuck when a tutorial step depends on luck ("Pull the lever" -> rolled something too pricey). Every step needs a line for the unlucky case.
- Don't keep a rolled offer between visits: the owner expects a fresh mystery box each time.
- Pets look best as one simple cube with a face; extra wings/tails/halos looked messy.
- Strong studs look bad; keep them faint.
- Neon looks washed out if overused; one or two glowing parts per pet.
- World 2's lobby is a copy of World 1's, so a map problem in one lobby is also in the other. Check both.
- Run `.tools/MapAudit.luau` after map changes: it finds trees and rocks stuck in walls. Hills built into each other on purpose are fine.
- When replacing `function X(` in a script, check it isn't really `local function X(` (inserting before it once split "local" off and broke the whole client script).
- The Fighters menu needs a script-free copy of every fighter in RS.AnimeGame.CharacterPreviews. World 2's were forgotten; the server now fills them in at start.
- The Studio connection can't copy models that contain "sandboxed" unions (the goblin swords). Make look variants (like elites) in the client code instead of copying templates.
- Studio's 3D view sometimes stops rendering (window minimized?). Then screenshots are black; check models by code and ask the owner to look.
- Studio crashes lose everything since the last Ctrl+S. After any big change, tell the owner to save right away (Claude cannot save the place).

- **2026-10-02 - New UI must copy the house style.** The first Lucky Spin window used rounded purple panels unlike every other menu, and the owner had to ask for it to be restyled. Before building any UI or map piece, open the closest existing one (Fighters/Inventory, Daily Rewards) and reuse its helpers (`tile`, `studded`, `txt`, icon-pack X). See the menu recipe in [[Game Dev Playbook]].

- **2026-10-02 - Selling random rewards for Robux has rules.** Any egg, crate, spin or pack with a random result that can be paid for, even through a currency like Wins bought with Robux or a luck boost, needs exact odds before purchase that include boosts, plus a PolicyService block for restricted countries. Build this in from day one (see Policies, Safety and Age Ratings).
- **2026-10-02 - Pass descriptions drift.** The Gear 5 pass said "125% of your best fighter" while the game gave a flat +500. Check dashboard descriptions against the game whenever a reward changes.
- **2026-10-02 - Claude can't submit the maturity questionnaire** (blocked by safety rules). Prepare the honest answers in Open Items and the owner submits.
- **2026-10-02 (Build a Nest) - A mid-line `--` comment broke a script again** (NestClient line 126). Before installing any script, scan for a comment that has code after it on the same line.
- **2026-10-02 - Height you can't see isn't a climb.** Making the default camera look up at a nest from the ground doesn't work (the camera resets, and HUD bars hide the target). What worked: put the player in the thing they grew (stand in your nest at its height, facing out). Check this with a real Play-mode screenshot, not a fixed camera shot.
- **2026-10-02 - Screen captures don't show BillboardGuis that live in PlayerGui** (AlwaysOnTop popups). Clone the root into a temporary ScreenGui to see it.
- **2026-10-02 - Roblox rejected the +1 Anime Awakening game-page video.** Our trailer broke the video rules: it was a slideshow of still screenshots with zoom/pan (not real gameplay), it had "PLAY NOW ON ROBLOX!" (an advert/claim), lots of overlay text, and music that isn't from Roblox's audio catalog. Game-page videos must be REAL recorded gameplay (freecam angles and highlight cuts are OK), use little text that only explains gameplay, use no claims or ads, and use only catalog music or none. Rejected videos count toward the 3 uploads a month. Our `make_trailer.py` trailer is fine for TikTok/YouTube, but not for the Roblox game page.
- **2026-10-02 - Recording real gameplay works from Studio:** ffmpeg gdigrab on the Studio window title (`-i "title=+1 Anime Awakening - Roblox Studio"`, crop to even size) while a client "director" script moves the camera and fires the real game actions. Crop out the Studio toolbar and Roblox menu. No text/music = safe for Roblox video rules.
- **2026-10-02 - Ring segments need a real height gap.** Alternating sizes by +0.06 left touching tops only 0.03 apart (still flickers). Raise every other segment so tops differ by about 0.1. Fence lines meeting at a corner double the corner post and cross rails in the same plane, so dedupe posts and lift one direction of rails. Square floors under round rings poke out at the corners, so use a cylinder.
- **2026-10-02 - Clean up test state before the owner tests.** Studio play-tests save to the real DataStore under the owner's account. After building a huge test nest, reset the profile (NestTest "reset"), clear server boosts, then rejoin to confirm a fresh start.
- **2026-10-02 - Mid-line comment broke a script AGAIN** (NestClient, a `--` note after a table field). Rule: never write a comment on a line that continues on the next line; run the comment scan before every install.


- **2026-10-02 (Build a Nest) - Studio MCP play-test input quirks.** Mouse x/y clicks are measured below Roblox's top bar, so small top buttons get missed: click HUD buttons by `instance_path` (e.g. `LocalPlayer.PlayerGui.NestHUD.Frame.Top.Nests`). A quick E `keyPress` can miss a ProximityPrompt; use keyDown, wait 200 ms, keyUp. `character_navigation` to UpgradeSpot puts you inside the sign, so stand in front of it instead. Never press Robux buttons in Studio while ids are 0: they grant the item for free into the owner's real save.
- 2026-10-02: Studio crashed AGAIN before the owner saved, and all of that turn's Anime edits were lost (Build a Nest scripts went back to an older copy too). Recovery: the exact patch code was still in the session transcript, and Build a Nest's source is in the vault. After every Studio edit, ask the owner to Ctrl+S right away, and keep big patches as files in .tools.
- **2026-10-02 (Build a Nest) - `x and nil or y` never gives nil.** `mode = (mode == m) and nil or m` always set the mode again, so tapping Build/Pickup a second time never closed them (bug since v2). Use a plain if/else whenever the middle value can be nil or false. Same trap made a colour always grey.
- **2026-10-02 - Only one UIStroke per GUI object is drawn.** A second "Selected" stroke on a button never showed. Put the extra outline on a child overlay frame.
- **2026-10-02 - Black Studio screenshots = the Studio window is minimized.** Check with PowerShell (`IsIconic` on the "Build A Nest [🐦] - Roblox Studio" window) and restore it with `ShowWindow(handle, 4)` (shows it without stealing focus). Then 3D captures work again.
- **2026-10-02 - Fresh image uploads show blank for a few minutes** (Roblox checks them first). Don't judge a new texture/icon from the first screenshot; check again later.
- **2026-10-02 - Big announcements stacked on top of each other** (selftest fired rebirth + code at once). Now the newest replaces the old one.
- **2026-10-02 - Rebirth sets cash to 0**, so test scripts that rebirth several times must add cash before each rebirth.

- 2026-10-02: Saving/publishing Studio from a script: WScript.Shell SendKeys "worked" but no version was ever made (Claude wrongly reported "saved" several times). Low-level keybd_event + SetForegroundWindow works (.tools/SaveStudio.ps1, -Publish for Alt+P). ALWAYS check Creator Hub > Places > Version History for the new version / Published tick before saying it's saved or live.
- **2026-10-02 (Build a Nest) - Creator Hub forms from Claude's browser.** The browser pane can't reach localhost, so images go in as base64 inside the page script (keep them small: 150 px JPEG, about 8 KB) and always check a byte checksum before uploading - a long string copied by hand got corrupted twice and the checksum caught it. New dev products default to Managed Pricing ON (an "Agree" popup): switch it off instead of agreeing. "Item for sale" on passes is a role=switch button, not the hidden checkbox.
- **2026-10-02 - Toggling a ProximityPrompt's Enabled can stop it from showing again** (the lever went dead). Keep prompts enabled and refuse on the server instead.
- **2026-10-02 - The game's creator owns all its passes** (UserOwnsGamePassAsync = true), so Studio tests by the owner run with every pass on.
- **2026-10-02 - Studio play-tests use their own DataStore** (BuildANest_Studio_v2), so test cash/passes never reach a real save.
- **2026-10-02 - Windows sometimes refuses to bring Studio to the front** while the owner is using another window; then Claude can't press Ctrl+S and must ask the owner to save.
- A SurfaceGui can look missing in screen_capture from a far temporary camera; check from close up before "fixing" it. Still: keep text on a part that never changes Shape.
- When a value is only set in some branches (s.size for rings), set a default when the object is created, or the per-frame loop errors every frame.
- A see-through Neon part right under a BillboardGui makes the sign flicker / cut off at some camera angles. Make the part solid. AlwaysOnTop also hid the sign in screen_capture, so it was dropped.
- Studio publish = Alt+P with Studio in front; verify with games.roblox.com/v1/games?universeIds=... "updated" time.
- announce() clears its ScreenGui, so anything added to it before (confetti) disappears; call announce first.
- AlwaysOnTop BillboardGuis do not appear in screen_capture; prefer normal billboards placed above things.
- Python open(p, "w") on Windows writes CRLF; file sizes jump by one byte per line (harmless for Luau, not a foreign edit).
- Flat ground plates casting shadows on themselves look like flickering/moving texture patches from far away. Set CastShadow = false on big flat ground parts.
- Studio scripts cannot publish meshes (AssetService:CreateAssetAsync "not available yet"); Blender models need File > Import 3D.
- Studio scripts cannot publish meshes, but File > Import can be driven by Windows UI Automation (menu Invoke, Alt+N + path in the file dialog, click Import at the bottom right of Import Preview). Blender FBX imports at 100x scale (cm) and pitched: fix scale 0.01 and orientation, set PivotOffset upright.
- Save right after any fix you can only do by hand in Studio: a crash loses unsaved edits (crash recovery kept older ones).
- Never key a weak table by Roblox Instances (setmetatable({}, {__mode="k"})): entries vanish almost immediately. Store per-part data as attributes or in a strong table cleaned on Destroying.

## 2026-10-03 - Bird podium
- A podium that shows a block (bird) can't use the ring's white "rim" silhouette trick: a bigger block hides the item. Rim only for round rings.
- When reusing a variable name like `t` inside a render loop, check it isn't already the clock (`t = os.clock()`): renamed the podium table to `pt`.
- NestTest takes (cmd, a, b, c) and finds the player itself - don't pass the player in.
- Billboard signs over the podium need to sit above the tallest item (rings up to ~7 studs + extras): 12.5 studs.

## 2026-10-03 - v57 polish
- Tutorial shade pieces: an overlap draws a dark line, a gap a bright line. Round to whole pixels (floor the hole's top/left, ceil its bottom/right) and make the pieces meet exactly.
- 3 product icons had white boxes because the white-background `store/small/*.jpg` had been uploaded. Check the dashboard icon's corner pixel with the thumbnails API (alpha 0 = fine).
- Edit a product icon: `.../developer-products/{id}/configure`, put the CDN PNG blob into `input[type=file]` with a DataTransfer, click Save Changes ("Successfully updated developer product").
- `user_mouse_input` x/y are screen pixels including Roblox's top bar; use `instance_path` to hit a GUI button reliably.
- Tutorial steps must check `newPlayer()` first: old profiles can lack `Collected` and would see step 1 again.
- ViewportFrame icons: put the parts in a Model and frame the camera from `GetBoundingBox()` so tall extras (feathers) never clip.

## 2026-10-03 - v59
- The world builder used to set Lighting on every rebuild, which would overwrite the owner's own lighting preset. Now it never touches Lighting.
- Test phone size by shrinking the Studio window (MoveWindow) until `workspace.CurrentCamera.ViewportSize` is ~844x392, screenshot, then maximize again.
- AlwaysOnTop BillboardGuis don't show in `screen_capture`; read the label text from the Client datamodel instead.
- Part budget: a ring is ~16 parts; only one invisible core per ring collides/queries, the rest have CanCollide/CanQuery/CanTouch/CastShadow off. Ceiling: very tall endgame nests (6x6, 14 high) reach ~5K parts per plot - switch to imported meshes if phones lag.
- Roblox allows at most 10 recurring funnel names; the selftest checks it.
- Bash heredocs with long text can break; write the Python vault script to a file and run it.

## 2026-10-03 - v61 lighting
- A custom Sky does not darken with ClockTime. For a night look, tint ColorCorrection on the client (fade in/out) and restore the preset's own values in the morning (read them at start).
- Server-side Lighting changes during play are not saved to the place; the owner's Edit-mode preset stays intact.
- Neon pieces bloom strongly with the owner's Bloom 2 (Golden gems, Phoenix flames) - watch if it gets too bright.

## 2026-10-03 - v62
- NestClient is at Luau's 200 top-level locals limit ("Out of local registers"). Put every new feature in its own `do ... end` block (or a table); forward-declare only what other code needs.
- Always play-test after a client change before publishing: a register-limit error kills the whole HUD silently (only the console shows it).

## 2026-10-03 - v64
- A `do ... end` block does NOT fix Luau's "Out of local registers (200)" error at the top level - the locals still share the main function's registers. Wrap new client features in `;(function() ... end)()` (the leading `;` stops Luau reading it as a call on the line before).
- `user_mouse_input` clicks land a few seconds after a tool call: cards that hide on a timer (7 s) can be gone by then - test the handler directly with NestTest "act" as well.
- NestTest shortcuts: "boost" (seconds left on 2x Cash), "playtime" (minutes played this visit), "clock" (time of day).

## 2026-10-03 - v66
- **Tap to world:** `InputObject.Position` is below Roblox's top bar (GuiInset 58 px). Use `Camera:ScreenPointToRay`, never `ViewportPointToRay`, for taps/clicks. And raycast with an Include list of only what can be tapped.
- `user_mouse_input` x/y are also below the top bar: to click a point measured with `WorldToViewportPoint` (or a screenshot), subtract 58 from y.
- Under the owner's Bloom 2 any Neon part flares into a white blob: use SmoothPlastic + a PointLight for glows near text.
- Highlights don't show in `screen_capture`; check `Highlight.Enabled` from the Client datamodel.
- Creator Hub new pass: `/passes/create` (image, name, description, "Create pass"), then `/passes/{id}/sales`: click the "Item for sale" switch, set `input[name=price]`, keep managed pricing off, Save Changes.
- The game-passes product-info API returns the Roblox Plus price for the logged-in account (10% off); the base price is on the sales page.
- AdService (2026): client `GetAdAvailabilityNowAsync(Enum.AdFormat.RewardedVideo)` -> `.AdAvailabilityResult == IsAvailable`; server `ShowRewardedVideoAdAsync(player, CreateAdRewardFromDevProductId(id))`; the reward arrives in ProcessReceipt.

## 2026-10-03 - v67
- A shuffle that only swaps between near-identical shapes looks frozen. Change something every swap: outline colour (rarity), a turn, a pop.
- toast() should be menu-aware: write into the open panel's message strip (`panels[name].msg`).
- Chat tags: `TextChatService.OnIncomingMessage` on the client, return a TextChatMessageProperties with PrefixText (rich text font colours).
- Animated rainbow text: a UIGradient whose ColorSequence is rebuilt ~30x a second with shifting hues (Offset alone clamps at the ends).

## 2026-10-03 - v69 performance
- **Never rebuild a whole model for a small change.** Split it into parts you can rebuild alone (one model per stack/cell) and rebuild only what changed, immediately.
- **No "wait then do" debounce on things the player triggers** - it reads as lag. Throttle on the leading edge (do it now, then at most every X s) and rely on the per-action cooldown for spam.
- **Predict on the client:** show the result of a tap at once (same shape code as the server), let the server's update replace it, with a timed cleanup if it's refused.
- **Don't resend / redecode unchanged data:** compare before SetAttribute; cache the raw string before JSONDecode.
- Hidden geometry is wasted parts: inner rings in a stack only need their walls.
- CanTouch on static parts is free to turn off and saves physics work; only keep it where a script listens to Touched.
- Testing timing in Studio: server answers within one frame, so client predictions vanish before you can sample them - measure the server round trip instead (fire, then wait for the new model, print ms).

## 2026-10-03 - v70
- HUD holders positioned with pixel offsets from the centre (e.g. 0.5, -232) must multiply the offset by the HUD scale, or on phones they slide off screen. Do it in fit().
- A half circle of slats: rotate by 0..180 deg around Z then offset along X (subtracting 90 deg gives the side half, not the top).
- Checker textures on short sides (5 studs) show half squares that read as stripes - checker the top only.
- Chest/frame corners: posts that run past a band look like glitches - stop them under the band.
- Lighting transitions: drive both the server Lighting and the client tint from one shared curve in NestConfig so they always match.

## 2026-10-03 - v71 marketing capture
- Recording gameplay: gdigrab the Studio viewport rect (find it from one desktop frame), crop 16:9 to cut Roblox's top-left buttons, scale to 1920x1080. execute_luau starts several seconds after you call it - start ffmpeg first with a long enough -t, then trim to the first moving frame (sample frames with fps=2 tile sheets).
- Thumbnails: stage the scene with test commands (rebirths, give, givebird), hide all ScreenGuis + CoreGui, set noon, screen_capture with a camera, then PIL: 16:9 crop, slight saturation, 2-3 word FredokaOne title with thick ink stroke at the top. Check a phone-size sheet (384x216).
- A server loop that calls a function defined later in the file must be placed after that function (locals are not visible before their line).

## 2026-10-03 - v73
- When a thumbnail needs a big claim ("1 in 1,000,000"), make it true in the game first (a 1-in-a-million item) - honest and it creates a real chase.
- Items outside the tier lists (exclusive/secret) break any code that compares tiers (`C.TierOf[id] > x`): grep every tier lookup and default it (`or 0` / `or math.huge`).
- Bash heredocs with nested `{{...}}` tables + triple quotes broke once; write patch scripts to files.

## 2026-10-03 - v75
- Loading screens must wait for real readiness, not a timer: game:IsLoaded(), the server's "profile loaded" attributes, the player's own world parts, then PreloadAsync on the UI images and sounds. Cap the total wait.
- Pixel-offset positions from the bottom/centre (tip text, toasts, holders) must be multiplied by the HUD scale in fit(), or they end up mid/top-screen on phones.
- BillboardGuis that live near spawn should be sized in studs (UDim2.fromScale) - fixed pixel sizes are huge on phones.
- Creator Hub thumbnails: Upload thumbnails = multi-file input (set via DataTransfer from CDN blobs of Studio-uploaded images); max 5 active; Save Changes opens a "start a new test?" dialog -> Start. Rows re-render while clicking - re-find refs after every click; identify rows by colour signature if screenshots fail.
- The browser pane can't fetch http://127.0.0.1 from create.roblox.com (blocked) - local files (videos) must be uploaded by the owner.

## 2026-10-03 - v78 phone playtest
- Never put a UIScale on a full-screen root (loading screen): it shrinks the whole screen toward a corner. Scale only the content.
- Full-screen GUIs on phones: ScreenInsets = None (loading) / ClipToDeviceSafeArea = false (overlays like the tutorial shade), or the notch strips stay uncovered.
- **Touch + ScrollingFrame: Activated may never fire** (Down + Up do). Always hook buttons with a tap helper (`tapConnect`) - the vault had this from +1 Anime Awakening ("tapConnect") and it bit again.
- Studio device emulator + user_mouse_input: tool coordinates = GUI AbsolutePosition + the left safe inset (47 px on iPhone 14) in x, same y. Hook UserInputService.InputBegan to see where a tap really lands.
- Make the character walk with Humanoid:MoveTo (repeat it - MoveToFinished gives up after 8 s) and press ProximityPrompts with InputHoldBegin/End to play like a player.

## 2026-10-03 - iPad/PC playtest
- Switch test devices from code (Edit mode): `game:GetService("StudioDeviceSimulatorService"):SetDeviceAsync("ipad_9th_generation" / "hd_1080" / "average_laptop" / "iphone_14")`; `GetDeviceListAsync()` lists them.
- user_mouse_input on PC uses GUI coordinates (below the 58 px top bar), same as AbsolutePosition.
- `ProximityPrompt:InputHoldBegin()` from a script may not trigger on desktop; press the real key with user_keyboard_input.
- **Owner rule: interact key stays E** for every prompt - don't change KeyboardKeyCode.
- Tutorial steps that target something in the world should always point the beam at it - the player may be facing away.

## 2026-10-03 - v84
- leaderstats must be IntValue/NumberValue to rank correctly - a StringValue ("$1.5K") sorts as text.
- Touch HUD: keep everything clear of Roblox's jump button (min(screen) <= 500: 70 px at right-95/bottom-90; else 120 px at right-170/bottom-210). Things anchored next to a moved holder must be positioned from it in fit(), not with their own fixed offset.
- Studio emulator reports KeyboardEnabled = true even on phones - use TouchEnabled to hide key hints.
- Every device-specific word: check ALL screens (loading screen too), not just the HUD.
- Studio tool clicks: GUI coordinates (no 58 px top bar); iPhone 14 also +47 x for the notch.

## 2026-10-03 - prices
- **Roblox Plus members get 10% off** game passes/products; GetProductInfoAsync returns the price for the asking player. Read prices from Roblox on the client to show what the player will really pay; keep the config price as fallback.
- Studio (this setup) may not draw the purchase window at all - test grants with the selftest; the owner checks one real purchase.

## 2026-10-03 - creating dev products
- Creator Hub > Developer Products > Create: fill Name/Description/Price with form_input (typing into the hidden pane can miss), turn OFF the "Managed pricing" switch (isRegionalPricingEnabled) to match our other products, then Save Changes. Check the list (newest first) for the new id before retrying, so no duplicates.

## 2026-10-03 - MessagingService
- **Never call a yielding service (SubscribeAsync, PublishAsync, DataStore) at the top of a server script before PlayerAdded is connected** - wrap it in task.spawn. A slow SubscribeAsync made every join miss PlayerAdded (no save, no plot).
- Cross-server chat shout: MessagingService topic -> Fx:FireAllClients -> TextChannels.RBXGeneral:DisplaySystemMessage(rich text). Escape & < > in display names.

## 2026-10-03 - graphify on the vault
- Run graphify on the notes only (`.md`); the 587 screenshots would each need a vision pass. Agents guess IDs for notes in other chunks - after extraction, map every guessed name (`roblox_dev_x`, `x_x`, bare `x`) to the note's real path-based ID, add a document node for every note, and link lonely notes to the ideas taken from them. That cut dangling links from 63 to 0.
- To answer a question about past work: `graphify query "<question>"` in the vault folder before reading many notes.

## 2026-10-03 - custom prompts + lanes
- Studio screen_capture does NOT draw AlwaysOnTop BillboardGuis (real players see them). To check a design, set AlwaysOnTop = false for the shot or copy it into a ScreenGui.
- BillboardGui.MaxDistance counts from the CAMERA, not the character - for prompts leave it 0 (third-person cameras sit 15+ studs back).
- With ProximityPromptStyle.Custom, Roblox's own tap button is gone - the custom UI must trigger the prompt (InputHoldBegin/End on tap).
- PromptShown's inputType can be wrong in Studio (Touch for a mouse player); the phone emulator reports Mouse+Keyboard too. Show TAP only if TouchEnabled and (inputType is Touch or no mouse).
- Conveyor: anchored part + AssemblyLinearVelocity. Texture OffsetStudsV growing slides the image BACKWARD along a part's look direction - scroll with minus.
- Auto Collect players see an empty pad - any "pending" display must handle the pass case.

## 2026-10-03 - v95
- New "first time" rewards change cash inside rolls - the selftest runs on the real player, so mark everything Seen before exact-money checks.
- Effects on many UI cards: one RenderStepped loop over a list, skip cards not on screen, remove when the card is gone.
- A SpawnLocation inside a decorative ring needs an opening, or new players must jump out.

- SurfaceGui text on small boards: TextScaled + margins + ClipsDescendants, never fixed TextSize (2026-10-03, FREE 2x sign). Studio screen_capture can show a stale SurfaceGui render - re-shoot before trusting it.

## 2026-10-03 - deep playtest
- Any reward that scales with income ("minutes of your cash") compounds when it is paid on every new tier - pay a share of the item's PRICE instead.
- Test economy with a scripted bot on the SERVER (NestTest act ...): client bots get blocked by distance checks; and test as a FREE player (passes off) - the owner's test account owns every pass.
- A "full" inventory/nest must never block upgrades: swap the weakest out, and give an Equip Best button.
- Every money path needs a "can a new player get stuck here?" check (spending start cash on things that earn nothing).

## 2026-10-03 - v120
- **StreamingEnabled + client animation:** models built by the server can stream in part by part. Anything the client animates from a remembered pose must be `ModelStreamingMode = Atomic` and/or wait until all parts arrived (store the part count as an attribute).
- HUD ScreenGuis: `IgnoreGuiInset = true` puts buttons under Roblox's own top-bar buttons on phones. Buttons: IgnoreGuiInset false + ScreenInsets CoreUISafeInsets; full-screen shades: their own ScreenGui or extend past the edges.
- Touch devices fire fake MouseEnter/MouseLeave - tap tooltips must hide on a timer, not on MouseLeave.
- Leaderboard names must say what they rank in kid words ("TALLEST NEST", not "TOP NEST"); show units ("studs").
- Writing Luau through Python: "
" inside a Luau string must stay escaped - a real newline breaks the string (compile check caught it).
- graphify --update: re-extract only changed .md notes (skip images/code), map guessed IDs to real note IDs, drop stub nodes for notes outside the chunk, then build_merge (it replaces the changed notes' old nodes).
- After switching a ScreenGui's `IgnoreGuiInset`, remove every manual `GetGuiInset()` offset in it. For overlays in the same ScreenGui, position with `target.AbsolutePosition - root.AbsolutePosition` (works with any inset / safe area). v120 forgot this and the tutorial highlight sat 58px low.
- A UI that should sit in Roblox's top bar row: own ScreenGui with `ScreenInsets = Enum.ScreenInsets.TopbarSafeInsets` (the free top bar area, right of Roblox's buttons; 58 px tall on PC and phone) + a UIScale from its AbsoluteSize. No guessing button widths per device.
- A thin progress fill with UICorner sticks out of a rounded bar at the start: put the fill inside a CanvasGroup with the bar's UICorner (clips to the round shape).
- Variants of an item (weather mutations) without touching every lookup: a `__index` metatable on `C.BirdById` that builds "Base:Mutation" entries on demand (cached in a side table, never rawset, so `pairs` over the real list is unchanged); shape code reads `b.Base or b.Id`.
- Studio `screen_capture` doesn't show AlwaysOnTop BillboardGuis - to check one's look, clone its children into a temporary ScreenGui and capture that.
- `user_mouse_input` by `instance_path` is more reliable than coordinates for HUD buttons (coordinates missed the GIFT tile).
- Weather looks on the client: tween Atmosphere / Clouds / Lighting.Brightness / ExposureCompensation (things the server never sets). Never touch Ambient / OutdoorAmbient - the day/night loop sets them every frame and would fight it.
- Mutation chance: store the chance for a WHOLE event and derive the per-tick chance `1 - (1 - P)^(tick / length)` - easy to balance and stays right if the tick or length changes.
- Studio `screen_capture` uses its own camera: pass `camera_position` + `look_at_position` to frame a model (setting CurrentCamera does nothing for the capture).
- Creating developer products from Claude's browser can be blocked by the auto-mode safety check (real-money items): build the feature with Id 0 (Studio grants free, live hides it) and ask the owner to make the products.
- Rain particles: `Orientation = FacingCameraWorldUp` with a vertical streak texture and no Squash. `VelocityParallel` + `Squash` drew the streaks sideways.
- A rainbow arc from Beams: thick bands (Width 32) whose radii step by the same width so they touch, and a Transparency sequence that fades the ends.
- Colour-cycling a block model looks clean only when neighbouring parts are close in hue: small hue change per stud (0.07) + time, not a big step per part.
- Studio test hooks into a LocalScript: `_G` is NOT shared with the MCP's execute_luau; use a Studio-only BindableFunction in PlayerGui instead.
- Clicking HUD/window buttons by coordinates in Studio is slow and breaks when a window refreshes (and the Daily popup can steal focus) - prefer a test hook.
- "Centred" means centred on the SCREEN: a ScreenGui with TopbarSafeInsets starts after Roblox's buttons, so centring inside it is off to the right. Position from `ViewportSize.X / 2 - gui.AbsolutePosition.X`, clamped so it never goes under the buttons.
- fancyCard rays must be centred on the icon they belong to; on a multi-item banner, put them behind one item only or they cover the others.
- The owner's account has Roblox Plus: the shop shows 10% off (249 -> 225, 15 -> 14). Players see the real price.
- Creating dev products from Claude's browser works when the owner asks for it directly in chat (an earlier unprompted try was blocked). Fill with the native value setter, set the icon via DataTransfer from the CDN, turn `#isRegionalPricingEnabled` off, click "Save Changes", then confirm with GetProductInfoAsync (price, icon, IsForSale).
- Studio Script.Source max is 200,000 characters (bytes). NestClient passed it in v134: install a comment-stripped copy (`.tools/BuildANest/strip_comments.py NestClient.luau NestClient.min.luau`). Next big client feature: move code into ModuleScripts.
- Item ids must be unique across rings AND birds (Place checks BirdById first). Check `C.PieceById[x] and C.BirdById[x]` before adding an id.
- Paid timed effects must never overwrite each other: extend the same one, queue a different one.
- Inserting a new window section "before `elseif name == X`" can land in the wrong window when windows were added in between - anchor on the section's own start.
- Play-mode execute_luau can't loadstring or HttpGet: paste bot code inline. PaceBot reference copy: `.tools/BuildANest/PaceBot.luau`.
- Phone windows: don't scale menus with the HUD (0.5 on phones = unreadable). Scale by width (~90% of the screen) and shorten the window (scrolling list), inside the area below the top bar. Any open animation must tween to that same scale.
- Big vault builds: parallel writers with a shared brief + a fixed list of ANCHOR note names (each owned by one writer) gives a dense, connected graph. Afterwards check duplicate filenames (two writers picked "PolicyService" and "Network Ownership of Parts") and merge.
- MemoryStoreService and MessagingService in Studio talk to the LIVE experience. Any admin/event channel must use a different name in Studio (`Run:IsStudio() and "X_Studio" or "X"`), like the DataStores already did.
- tile()/card() studs: the Studs image takes the tile's ZIndex at creation; set it again after applying props, or a card with a higher ZIndex hides its own studs.
- fancyCard() is a global defined mid-script: anything above it must call it later (end-of-file IIFE) or it is nil.
- Obsidian keeps graph settings in memory and rewrites .obsidian/graph.json - change it only while Obsidian is closed (.tools/obsidian_theme/apply_when_obsidian_closed.py).
- Allow HTTP Requests got left ON by the install routine at some point: check `HttpService.HttpEnabled == false` before every publish.
- Window contents with task loops (rainbow text, timers) keep running while the window is merely hidden - destroy the list contents on close.
- Local helpers defined further down the client (e.g. `clear`) are nil inside functions defined above them - inline or move.
- Icon-pack arrows are drawn at an angle: test the Rotation in a screenshot (Downgrade arrow = 22 deg to point straight down).
- A spotlight over a window must live in the windows' ScreenGui (NestWindows), not in NestHUD (lower DisplayOrder, drawn under the window).
- tapConnect must reject swipes (track InputBegan/InputChanged/InputEnded movement); MouseButton1Up fires after a swipe too. Make window bodies Active so touches don't fall through to the dim background button.
- Studio has an "iphone_16_pro_max" device preset (iphone_15/14_pro_max don't exist) - viewport about 832x419.
- Phone HUD: base scale on height/700 for touch screens; short phones get a 3x2 tile block in the top-left instead of a tall 2x3 column (which hit Roblox's menu and the joystick).
- Never cache "already sent" on the client for a request the server can refuse - check the server's state (attribute) instead, and allow a retry.
- Test tutorials the way a player actually plays (collecting/buying during earlier steps), not by jumping straight to the end.
- tapConnect (swipe-safe taps via InputBegan/Ended) must still listen to Activated for gamepad / keyboard presses - those never send mouse/touch InputEnded.
- "Someone is already buying this" locks must be released on PromptProductPurchaseFinished(not bought), on delivery and on PlayerRemoving - a 60 s timer alone blocks real buyers.
- Studio MCP user_mouse_input with a phone device preset sends a Touch at the wrong spot (x was -5): virtual-click tests only on hd_1080. Also check for an auto-opened window (Daily) before blaming a button.
- A global function defined after its first caller must be global (or declared earlier) - a later `local function` is nil at the call site.
- New Roblox games start at "Audience Reach: Ages 16+ and trusted friends" until they get 250 highly engaged players (owner, 2026-10-04) - not a setting to change; early ad plays from under-16s are limited until then.
- Scrolling a ScrollingFrame to a child inside a window with a UIScale: CanvasPosition AND AbsolutePosition are both on-screen (scaled) pixels - add the AbsolutePosition difference directly (scale only your own margin), and wait for the pop-open tween (~0.3 s). (v152 divided by the UIScale: right on PC, wrong on phones - test scroll math on a phone preset.)
- NestWindows uses Global ZIndex: a popup frame at ZIndex 30 hides helper buttons made at ZIndex 3-6 - bump every descendant above the popup.
- Experience notifications from Luau: no API key; insert Roblox's "Open Cloud" package (Creator Store asset 16584168800) into ServerScriptService as "OpenCloud", make the string on Creator Hub > Engagement > Notifications, then OpenCloud.V2.UserNotification.createUserNotification(userId, {payload = {messageId = id, type = "MOMENT"}}). 1 per user per day, 13+ opted-in only. Studio search_asset can't find it - use the toolbox-service v2 assets:search API from the signed-in browser.
- Before adding a "new cheap offer", check the shop: Build a Nest already had a 15 R$ Daily Deal - showing it at the right moment beat making a new product.
- Studio MCP user_mouse_input x/y didn't land on a popup button; instance_path (rename the button first) did.
- Rewarded video ads need the experience to be ELIGIBLE (Monetization > Ads > Eligibility): owner ID-verified 13+, 2-Step Verification, Public, questionnaire done, and 2,000 monthly active users. Until then AdService never has an ad and the in-game "watch" button stays hidden (Studio console: "Rewarded video ads are not enabled for this universe").
- What's New lines must stay short (~28 characters) - longer ones get cut off; the \u{2600} sun emoji doesn't render in Roblox text, \u{1F31E} does. Bump C.NewsVersion with every news change.
- Two chats running graphify --update on the same vault at once clash (shared temp files in graphify-out/). Run it only when no other chat is updating; batch notes and update later.
- Discord: pinning needs the "Pin Messages" permission on the bot role; a bot can't grant itself a permission via channel overwrites (403 Missing Permissions).

## 2026-10-04 - Catch a Crab stall
- Roblox's onboarding funnel only counts steps in order: something kids can do at any time (buying a bucket) must be a custom event, not an onboarding step, or every later step is skipped.
- Server NPCs that look like friends: `Players:GetFriendsAsync` pages + `GetHumanoidDescriptionFromUserId` (pcall, cache by id) + `CreateHumanoidModelFromDescription(desc:Clone(), R15)`; `SetNetworkOwner(nil)`; Humanoid:MoveTo with a timeout and a hop when stuck. A blank HumanoidDescription with body colours is a quick fallback shopper.
- Patch scripts: a replace block that already contains a later line makes the later replace fail; the whole patch then writes nothing (good) - fix the patch and rerun, never half-apply.
- Popups that aren't windows (first-rebirth card) must: wait while any window is open, close when one opens, dim the screen like a menu, and size to the screen - on short phones they otherwise look crowded and stack on Daily Rewards.
- Run the NestTest selftest in a FRESH play session: forced weather (NestTest "weather") mutates birds mid-check and overrides bought weather, giving 2 false FAILs (Golden Beak cash, weather product).

## 2026-10-04 - Catch a Crab Robux
- `MarketplaceService.ProcessReceipt` can only be set, never read back: keep it in a local function (`processReceipt`) and let the selftest call that.
- The enum is `Enum.ProductPurchaseDecision.NotProcessedYet` (not "NotYetGranted"); a wrong enum name only errors when that line runs - test the failure paths too.
- A selftest that crashes midway leaves its fake profile behind and saves it (Studio store): a later "Starter Pack already bought" was that leftover. Reset the Studio profile after a crashed test.
- In Studio the owner of a group game owns every pass: the selftest must clear `ownsPass` while it runs (test as a free player) and restore it after.
- Creator Hub, many items fast: define the form-filling function once in `localStorage`, then per item `navigate` to `/developer-products/create` (or `/passes/create`) and run `await eval(localStorage.__mk)(...)`. Wait until each image's thumbnail state is `Completed` before using it (fresh uploads are Pending for a minute). Passes need a second step on `/passes/{id}/sales` (first switch = for sale, second = managed pricing). Check base prices with the products / game-passes APIs (`UserBasePriceInRobux`, `userBasePriceInRobux`).
- A Creator Hub configure page shows "Managed pricing Enabled" text before it finishes loading; read the switch's aria-checked after load.
- NestHUD does not ignore the GUI inset: its root starts UNDER Roblox's top bar (iPhone 14: inset 58, root 750x311). Do not subtract the top-bar height again when placing things in it.

## 2026-10-04 - Catch a Crab skill tree
- `execute_luau` on the Client gets its OWN copy of a ModuleScript from `require` - functions the game set on it (U.toggleSkills) are not there. Use a Studio-only attribute hook (`gui:SetAttribute("TestOpen", true)`) to drive UI in tests.
- With a phone device emulated, `user_mouse_input` clicks don't reach the game UI; use the attribute hook. The device can only be set in Edit mode (`StudioDeviceSimulatorService:SetDeviceAsync`), so stop the playtest first.
- `screen_capture` sometimes doesn't show a ScreenGui's dim background; check `BackgroundTransparency` in code before "fixing" it.
- Scale tree/map UIs by the space UNDER the top bar (`vp.Y - GuiInset.Y`) on every touch screen (phones AND iPads), not only when `vp.Y < 600` - a fixed PC-style scale made iPad names tiny.

## 2026-10-04 - Catch a Crab shop
- Text size on phones = TextSize x the window's UIScale ("Fit" attribute: iPhone 14 0.75, 16 Pro Max 0.83, iPad 1.08). For >= 22 px on phones, design text at >= 30 px; check with a loop over TextLabels (TextScaled -> TextBounds.Y).
- A Daily Deal doesn't need its own product: make today's small buy count double once per player per day (server-side, profile DealDay). Real value, real timer, no fake discount.
- Gift locks: lock "targetId:pass" when the gift prompt opens; free it on PromptProductPurchaseFinished(bought = false), on delivery (processReceipt) and in PlayerRemoving - otherwise a cancelled prompt blocks everyone.
- Selftests that buy products must pin the Daily Deal (DealDay = today) first, or a check fails on the day the deal is that product.
- Python patch scripts with many replacements: write them to a file (bash heredocs choke on quotes), assert each anchor occurs once, and only write when all anchors matched.

## 2026-10-04 - Catch a Crab Task 5
- Tinting a zone floor under water barely shows: the water colour wins. For a visible "new beach", recolour things above the water too (roof, awnings, palm leaves) and keep each part's own colour in an attribute (BaseColor) to go back.
- A test mode for the owner = a fresh profile flagged Test: save() returns true without writing, ProcessReceipt returns NotProcessedYet (the purchase waits for a normal join), Robux buttons refuse, analytics skip, gifts to them go to the gift store. The switch lives in its own small DataStore (the real profile isn't loaded in test mode).
- Selftests that check exact cash/luck numbers must clear bonuses that grow with play (Index milestones) while they run.
- The HUD cash label animates: a screenshot right after a reset can show an old number - read the attribute/profile before calling it a bug.

## 2026-10-04 - Catch a Crab pour + friend avatars
- Friend NPCs from GetHumanoidDescriptionFromUserId can be huge (scales, big bundles, giant accessories). Copy only the safe fields into a NEW HumanoidDescription (colours, face, classic clothes, hat/hair/face accessories), set the scales by hand, then check Model:GetExtentsSize() after building and fall back.
- Animate a Motor6D's C0 on the client for "anyone's" actions (swing, pour): the server fires FireAllClients with the player, and delays its own model changes (empty bucket, stall crabs) to match the animation.
- Selftests in owner test mode: ProcessReceipt refuses test profiles on purpose - switch Test off just around the receipt checks (they return before saving).

## 2026-10-04 - Catch a Crab minigame + hair
- Model:GetExtentsSize() on a model from CreateHumanoidModelFromDescription is WRONG until it is parented (accessory welds aren't solved: ~65 studs). Parent it somewhere out of sight (sky, root anchored - not below -500, FallenPartsDestroyHeight deletes it), wait a moment, then measure.
- New avatars keep hair in GetAccessories(true) (often layered); the old HairAccessory string can be empty. Filter by AccessoryType.Name and SetAccessories(list, true).
- A client minigame stays server-authoritative with a timer: the server notes when it started ("Hold") and only accepts the catch after the minimum possible time.
- ProximityPrompt:InputHoldBegin()/InputHoldEnd() from a client exec triggers a prompt when the phone emulator eats key presses and clicks.

- Game icon odds text must be true for the crab shown (owner rule "real odds"): the King Crab is only 1 in 96 inside King's Rock; a bigger honest number comes from the shiny version (x50 at 2%).

## 2026-10-04 - Catch a Crab loading screen + secret crab
- The Free Icon Pack has no crab: a simple drawn silhouette (white body, thick ink outline, eye stalks + pincers) reads far better as a loading icon than a cut-out of the 3D crab (that turned into a blob).
- To make a thumbnail/icon number true, give the item a weight that produces EXACTLY that number: weight = (sum of the zone's other weights) / (N - 1).
- A Studio-only attribute (workspace HoldLoading) that holds a loading screen at the end is the easy way to screenshot it on every device - remove it before publishing.

## 2026-10-04 - Catch a Crab device bug pass
- execute_luau on the Client has no loadstring: put a test script in a temporary ModuleScript (ReplicatedStorage._UIAudit) and require() it - delete it before saving.
- In a playtest, AbsolutePosition of every ScreenGui is measured from below Roblox's top bar (y = 0 just under it) - a "top bar" check is y < 0, not y < inset.
- Creator Hub icon/thumbnails from Studio uploads: fetch the asset's CDN image via the thumbnails API (state Completed), then DataTransfer into the page's file input; thumbnails Save -> "start a new test?" -> Start.
- Roblox's dynamic thumbstick zone = PlayerGui.TouchGui...DynamicThumbstickFrame (Position {0,-100},{1/3,0}, Size {0.4,100},{2/3,100}); any button in it steals move touches. You can move it, but Roblox resets Position on screen-size changes - re-apply on its Position change signal. Measure overlaps with a script (buttons/Active frames vs the zone), not by eye.
- HUD sizes read right after a device switch can be stale - also refit on the HUD root's AbsoluteSize change.

## 2026-10-04 - Catch a Crab Task 6 + pacing
- Customer-capped income makes pacing easy to compute: minutes to a goal = price / (average crab price of the zone before / seconds per customer). Keep it as a config function + a selftest range check so later price changes can't silently make the game 10 minutes long again.
- A server function placed above a local it calls (extend()) fails only when it runs: test every new handler in the selftest.
- New windows: design text at >= 30 px (windows show at ~0.75 on phones) - TextScaled with MinTextSize 18 still reads 20 px on iPhone 14.
- Studio coordinate clicks miss inside windows on PC too; use instance_path for button tests.

## 2026-10-04 - Catch a Crab fences + barrier
- Fences that meet: make the long fence's post spacing divide evenly so a post lands exactly on every join, start the joining fence ON that line and skip its first post (shared). Check with a double-post scan (posts < 1 stud apart).
- A blank (dark grey) Studio screenshot = the Studio window is minimized: restore it with ShowWindow(handle, 4) (no focus steal).

## 2026-10-04 - Catch a Crab Task 7
- user_mouse_input instance_path can't contain a name starting with a digit ("3xLUCK"): rename test targets to letters first.
- One "Base:Kind" variant table (C.Variants) serves shiny + weather mutations: the CrabById __index builds any of them, so every system that already handles shinies (bucket, stall, icons, prices) handles mutations for free.

## 2026-10-04 - Catch a Crab funnels
- LogFunnelStepEvent's funnelSessionId must be unique per RUN of a recurring funnel (e.g. per shop visit). A fixed "userId-name" merges every visit into one, so drop-off rates look wrong. One-time progressions (zones) keep a fixed id.
- Keep recurring funnels at 10 or fewer; move single-step things (codes, index milestones) to custom events.

## 2026-10-04 - Creator Hub description
- Experience descriptions reject Discord links (any form) and long digit strings like "9,342,584" ("New universe name or description has been rejected"). Put Discord in Configure > Social links (Discord type, up to 3 links); test lines one by one to find what the filter refuses.
- Creator Hub funnels / retention lag ~5 hours (and "Data last updated" shows it). For a live wave, use the Error report (analytics/errors, near real time), the games API (visits/playing/votes) and the public server list; read the funnels later.
- Discord/off-platform links go in Creator Hub > Social links (max 3), never in the description (Roblox hashes URLs and it breaks the off-platform-links rule). Use a NEVER-expiring invite for game pages.
- Permanent Discord invite: Nest Bot can make one (POST /channels/{id}/invites {max_age: 0}). Check any invite with GET /invites/{code} (expires_at null = permanent).

## 2026-10-04 - Catch a Crab Task 8
- The owner pulled the catch minigame for young players: test new "challenge" mechanics with kids before building on them; a hold-to-grab is enough friction.
- Creator Hub badges: the first 5 per experience per day are free (then 100 R$) - check the badge list first; image via Studio upload -> thumbnails CDN blob -> file input.
- Toasts and the tutorial line both sit at the bottom: keep toasts above it (-340*s vs -262*s).

## 2026-10-04 - Catch a Crab polish / review
- Run the roblox-reviewer agent before going public: it found 8 real Robux/data risks (lost gifts, receipts granted without a save, a lock left after leaving during load, NaN from a remote making every price free) that playtests never show.
- Robux gifts: the receipt is only granted after the gift is DURABLY stored (target saved or gift store written); claim stored gifts as read -> give -> save -> remove.
- NaN passes math.clamp and `<` checks: guard every remote number with `n == n`.
- Creator Hub > Audience reach shows the real blockers ("Game unplayable - missing a content maturity rating") - check it before telling the owner a game is ready.

- Studio screen_capture leaves out BillboardGuis parented to PlayerGui (custom ProximityPrompt UI, tutorial arrow): check them in code (Enabled + Adornee + distance), not by screenshot.
- DataStores can't save a numbered table with gaps ({[2]=true}) - keep claim lists as fixed-length booleans ({false,true,false,false}). Test claiming items OUT OF ORDER.
- A `local x` declared later in a file shadows the global `x` that earlier code sets - grep both before adding a local (Build A Nest's rebirthSeen kept the rebirth tip on screen forever).
- Run a read-only reviewer agent over the whole game before/after a player wave: it found a save-breaking bug the selftest missed.
- PromptGamePassPurchaseFinished "bought" is not proof - confirm with MarketplaceService:UserOwnsGamePassAsync before granting.
- Per-action cooldowns alone don't stop floods (an exploiter rotates through all actions) - add one per-player request budget.
- Grep for an existing helper before adding one: a second C.OneIn later in NestConfig silently overrode the new one.
- Prove an anti-cheat has no false positives: make Studio log "would ban" for everyone, replay every real request (+ a fast-tap burst), expect 0; then send fake cheat requests and expect each caught. Server-script globals aren't visible from MCP execute_luau - use warn() + get_console_output.
- When the owner describes something ("it has a black screen wipe") it may be a feature request, not a bug report - if it isn't in the code, ask or offer to add it.
- Bird/model z-fighting: scan the part list in code (same-direction faces < 0.025 apart, overlapping, different colour) - Studio screenshots can't be trusted for it. Parts rotated around one axis keep their faces on that axis in the same planes (Peacock tail fan) - stagger them.
- Don't assume which game a screenshot is from - ask or check the title (2026-10-04: a benchmark screenshot was read as Build a Nest and it wasn't).
- An attribute "changed" signal also fires when the profile first loads it on join - for "after a claim" actions, remember the old value and ignore nil -> value (Catch a Crab notification prompt popped up on join).
- Every extra tap in onboarding costs players: a 3-step "open menu -> pick -> tap spot" lost 44% of new players. Do the first one FOR them, teach the menu one step later.
- Prices a new player rolls in the first minutes must be affordable within a few minutes (Robin at $3K lost half the bird buyers).
- "Top pick" is not "sure": say the confidence level plainly, and weigh any similar live game (even ~200 playing) the way the owner does.
- Studio shots for icons: the sky can show in a corner and pass the green-corner check as an "object" blob - crop to the model before make_icons.py.
- Rebirth-only content that changes a zone's weights also changes every advertised odd there - keep it out of zones with a published "1 in N" (Giant King at King's Rock).
- Look at EVERY funnel, not just onboarding: the Roll/Bird funnels showed the placement problem was every purchase (59 of 272 rings placed), not just the first. If players must open a menu to USE what they bought, many never will - put it to use for them.
- A reward that needs something outside the game (join a group) must ask for it INSIDE the game (GroupService:PromptJoinAsync), or nearly everyone fails it.
- Funnel step names: an apostrophe (KING'S ROCK) shows as a blank step in Creator Hub funnels - strip it.
- Check the first zone AFTER the tutorial: a 50x price jump there was the biggest drop (61%) even with a good tutorial. Keep each wait within ~2-2.5x of the last.

## 2026-10-05 - Build A Nest: fixing one tap-wall moves the drop to the next one
- After the rings placed themselves (v168), the 40% drop just moved to the next manual step: putting the free bird on the ring. When you auto-do a step, also auto-do every manual tutorial step right after it, then re-read the funnel per step for the new cohort only (subtract the old totals).
- Creator Hub managed pricing: the per-product switch only saves after a one-time Agree popup AND a "Protect your revenue" popup (both need the owner's OK). Fastest: Monetization > Managed pricing > Manage items > header checkbox > Enable managed pricing (all items at once).
- UIListLayout sorts by Name unless SortOrder = LayoutOrder - a new row put FRIENDS in the middle.
- Adding new collectibles to an Index with % milestones drops existing players' % (and can take rewards away) - add them as bonus entries or grandfather the rewards.
- MeshContentProvider "could not fetch" in the error report with no meshes in the place = avatar items (players / NPC outfits); ignore.
- Client "was the player new?" checks must wait for the save: attributes are nil (= 0) until the profile loads, so read them on change, never once at script start (Catch a Crab "Have fun!" on every join).
- Publish keys to a minimized Studio window do nothing, and Windows still reports it as foreground - restore it (ShowWindow 9) first, then verify the new version on Creator Hub.

## 2026-10-05 - Build A Nest: a guide that stops early is a cliff
- After the guide moved on to the Index at ring 2, 40% of new players never got ring 3. Keep the guide on the core loop until the target count is reached (show "n/3"). Never show a Robux offer before the core loop has been played a few times.
- Ad clicks without plays: check the game page maturity line first - "Ages 16+" blocks most clickers. Target the ad to who can play (Engagement goal / age filter).
- Creator Hub thumbnails: "Home Page" and "Experience Detail Page" are separate lists; a Home personalization test leaves the game page with 1 image. Upload: hook HTMLInputElement.click to grab the file input, set files with DataTransfer (uploads at once, no Save). Reorder: POST develop.roblox.com/v1/universes/{id}/thumbnails/order {thumbnailIds} (ids from games v1 media `id`, not imageId).

- 2026-10-05: When a funnel step is weak, split it by Platform first (Creator Hub funnel "Filter by" > Device > Platform). Phone players were 16% vs computer 58% at first rebirth - invisible in the totals. "Cleared Stage 4" vs "First Rebirth" per platform showed phone players had the Power but didn't finish the rebirth. Studio's device emulator can't be set from scripts (StudioDeviceEmulatorService is locked); don't drive the desktop with mouse clicks to set it - a click landed in another game's Studio window.

## 2026-10-09 - Egg VS Egg effects pass
- ParticleEmitter Size/Color changes apply to particles already alive, so per-use sizes need their own emitter: a round-robin pool of a few anchors (each with the full emitter set) lets every burst set its own size without resizing the last one.
- `ParticleEmitter.TimeScale = 0.04` freezes a burst long enough to screenshot it (reset to 1 after).
- A runtime `Script` made during Play (Source set from execute_luau) can inject fake Snap/Events to a free board to test every effect; loops started with task.spawn inside execute_luau die when the call returns.
- Play-mode screen captures can come back blank grey when the camera is moved by script; verify emitters/parts in code too.
- Egg-egg hits arrive as two Hit events (one per egg): pair them in the batch for ONE contact burst instead of two.
- (2026-10-10 egg meshes) Blender -> Roblox orientation with FBX axis_forward -Z / axis_up Y: build Roblox (x, y, z) at Blender (-x, z, y). (x, -z, y) imports turned 180 degrees - check a FRONT feature (face) in a play-mode screenshot before mass uploading, symmetric eggs hide it.
- EditableMesh vertex positions (AssetService:CreateEditableMeshAsync) did not match the MeshPart's facing - don't use them to verify orientation; look at it.
- Edit-mode `require` of an installed ModuleScript returns the CACHED old module after the installer rewrites its Source: require a `:Clone()` (or run builders with a fresh require) when testing in Edit right after an install.
- Edit-mode screen_capture can come back blank (dark) for a whole session; play-mode captures still work - put test models in front of the play camera.
- Long Studio jobs: refresh studio.lock's timestamp while you work, other agents take a lock that's > 10 min old (mine was taken mid-session).
- A Luau recipe can be exported for Blender by POSTing HttpService:JSONEncode to a tiny local Python receiver (HttpEnabled on only for the call).

## 2026-10-10 - studio.lock must be atomic
- An agent overwrote another agent's live lock (wrote the file instead of creating it exclusively). Take it with `New-Item -ItemType File` / `set -o noclobber; echo x > studio.lock` (fails if it exists); only delete or take over a lock older than 10 min.

- 2026-10-11 (Stack For Eggs): template selftest "fill() is idempotent" compared JSON text, which fails randomly when a dictionary's key order changes. Compare tables deeply instead (fixed in the template GameServer.luau too).
- 2026-10-17 UFO for Eggs: Studio Edit require() caches per ModuleScript instance - setting .Source is not enough for a later require in Edit; replace the instance (new ModuleScript) before running a builder that requires it.
- 2026-10-21 UFO for Eggs: in PowerShell, `git diff FILE > p.patch` writes UTF-16, so `git apply --cached` says 'No valid patches'. Use `git diff --output=p.patch FILE` instead. UI layout: a left text box sized by scale (0.55 W) will collide with a centre column placed at 0.33 W - give every column scale + negative offset edges that stop before the next column (e.g. 0.33W-10 / W-228).
- 2026-10-21 UFO for Eggs: U.loop pools Sounds per key, so any 3D setting (RollOffMode / Min / Max) must be set on EVERY call or a reused Sound keeps the last caller's rolloff. A positional hum should only be started when the player is within its max distance (and stopped on death/respawn), not left playing at every stand forever.
- 2026-10-21 UFO for Eggs: turning on --!strict in a plug-in: type the entry params (ctx / U, P, E) as any like the strict siblings, or the inferred F/profile shapes raise dozens of false errors. luau-lsp follows a require path even through an any-typed local ('Unknown require: game/...') - cast the callee: (require :: any)(inst). pcall(f, ...) on a function that returns nothing gives 'Function only returns 1 value' for 'local ok, err =' - use pcall(f :: any, ...).
- 2026-10-21 UFO for Eggs (analytics): Roblox's analytics cap is 10 FUNNELS (dashboard tabs, onboarding included), not 10 steps (docs funnel-events). A new onboarding step can only be APPENDED if it really happens after the current last step: in-order logging (F.onb) holds it back, and inserting/renumbering breaks the dashboard. Moments between existing steps go to fields on another funnel (e.g. Upgrade 'Bought' FlightTraining:1) or a custom event.
- 2026-10-21 Security: a disguised scheduled task (fake Xbox name) ran an obfuscated PowerShell script every minute with -ep bypass; found while checking why Studio kept minimizing. Owner disabled it and is running a Defender scan. Lesson: when windows misbehave, list running processes + scheduled tasks first; never run, open or quote unknown scripts; pause Studio/Creator Hub/browser-login work until the scan is clean.
