> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Roll a Lumberjack Loading Screen Prompt

Paste into the Roll a Lumberjack chat. Owner 2026-10-05: "it should be like build a nest but with the lumberjack icon in the back and axe emojis". This replaces the earlier version of this prompt, which polished the Roll a Fisher-style screen. Reference to copy: `.tools/BuildANest/NestLoading.luau`. Related: [[Roll a Lumberjack UI Look Prompt]], [[Catch a Crab Screen Wipe Prompt]].

```
ROLL A LUMBERJACK - NEW LOADING SCREEN, BUILT LIKE BUILD A NEST'S (owner: "it should be like build a nest but with the
lumberjack icon in the back and axe emojis"). Rewrite .tools\RollALumberjack\LumberLoading.luau (ReplicatedFirst.LumberLoading).
Before starting: use your skills (roblox-dev:roblox-ui, roblox-dev:roblox-performance), read Design Rules.md (loading-screen
lines), Lessons Learned.md, and run `graphify query "Build a Nest loading screen wallpaper birds wipe"` in C:\Users\<user>\Notes\Roblox.
COPY THIS FILE'S STRUCTURE (READ ONLY, never edit it): .tools\BuildANest\NestLoading.luau - same layout, same timings, same
code shape. Only the pictures change.

LAYOUT (exactly Build A Nest's):
- Dark background (16,18,28), a CanvasGroup root, ScreenInsets None + IgnoreGuiInset so it's edge to edge on phones.
- WALLPAPER: the Roll a Lumberjack GAME ICON (the lumberjack, asset 73553858285706 - an owner-account upload, so load it as
  "rbxthumb://type=Asset&id=73553858285706&w=420&h=420" like the current file does; rbxassetid doesn't load in the group game)
  as ONE ImageLabel with ScaleType.Tile, tiles touching edge to edge (no gaps), TileSize 170 px (x max(k, 0.6) on small
  screens), drifting slowly diagonally (16 px/s, wraps every tile so it's seamless). ImageTransparency 0.6 under a 0.5 black
  shade - calm but clearly visible (owner on Build A Nest: too dark = "you can barely see the icons").
- MIDDLE: the same game icon big and bright, 330 px, UICorner 0.12, at (0.5, 0.42), pops in from 0.85 (0.35 s Back Out).
- UNDER IT: a row of 5 AXE EMOJIS "🪓" (TextLabels, FredokaOne not needed - emoji, TextSize ~64 in 72 px slots, padding 12,
  row at 0.42 + 250 px). They bob in a wave left to right (offset sin(t*5 - i*0.9) * 10 px) exactly like Build A Nest's birds.
  Not loaded yet = dim (TextTransparency 0.65, slightly smaller); a step done = that axe goes fully bright, pops 1.25 -> 1
  (0.2 s Back Out) with the small click sound (rbxassetid://15675032796, the same "pop" Build A Nest uses). Emojis can't be
  tinted grey, so dim = transparency, not colour.
- BOTTOM: "Tap anywhere to skip" (touch) / "Click anywhere to skip" (PC), FredokaOne 28, white 0.25 transparent, ink stroke.
- REMOVE from the old screen: the blur, the LuckiestGuy logo words, the hero lumberjack viewport, the red/green bar, the
  "N/100%" text, the step line and the tips (Build A Nest has none of these). Delete the code - don't just hide it.

REAL LOADING (keep the current file's real checks, mapped onto the 5 axes, like Build A Nest's 5 birds):
  axe 1 the game is loaded > axe 2 your save (LP Loaded + Plot attributes) > axe 3 your camp is in the world (plot, RollStation,
  your lumberjacks streamed in, RequestStreamAroundAsync) > axe 4 every picture on your screen + the lumberjack outfits
  (LumberRigs) preloaded > axe 5 sounds + music + your character (+ TouchGui on phones/tablets) + the HUD sized.
  Tap/click skips only once axes 1-3 are done (the rest keeps loading behind the game). Never more than 25 s in all.
  A fast device is through in ~2.5-3 s; no fake waits beyond Build A Nest's short pauses.

EXIT: the diagonal black wipe, copied from NestLoading: band rotated 25 deg, sized from the real viewport
  (W = vp.X*cos + vp.Y*sin + 60, H = (vp.X + vp.Y)*2, reach = W/2*cos + H/2*sin), 0.35 s Quad In from -reach to the centre,
  destroy the loading gui, wait 0.08 s, 0.4 s Quad Out to vp.X + reach, destroy the wipe. Set LP "LoadingDone" when the
  loading gui is destroyed (other scripts wait for it - grep LoadingDone and keep them working).

PHONES: only the icon, the axe row and the hint shrink (k = clamp(min(vp.X/1300, vp.Y/860), 0.45, 1)) - NEVER a UIScale on
the full-screen root (Build A Nest lesson: it shrank the whole screen into the corner on phones). Re-apply on ViewportSize change.

SAFETY: wrap the steps so ANY error still runs the exit (wipe, destroy gui, disconnect the drift/bob loop + size connection,
set LoadingDone). One RenderStepped loop only (wallpaper drift + axe bob), disconnected at the end.

CHECK THE EMOJI: confirm "🪓" renders on PC, iPhone, Android and tablet emulators in Studio (Roblox draws emoji with its own
font). If it shows as a box anywhere, tell me and use the icon-pack axe or a flat axe picture with a thick black outline instead.

DONE WHEN:
- Screenshots at 2 axes lit, 5 axes lit, and three frames of the wipe on hd_1080, iphone_14 (landscape), iphone_16_pro_max and
  ipad_9th_generation - show me, next to a Build A Nest loading screenshot. Studio screen_capture can show the world black.
- Tested: a normal load, a skip right after axe 3, a slow load (Studio: workspace:SetAttribute("HoldLoading", true)), and a
  forced error inside a step (the screen still wipes away).
- Selftest still passes; nothing outside LumberLoading.luau changed.
- Installed in EDIT mode, Allow HTTP Requests OFF, saved + published, version checked on Creator Hub. Never change privacy.
- Vault: Changelog, Design Rules (replace the old Roll a Lumberjack loading lines with: "Loading screen = Build A Nest's:
  game-icon wallpaper, big icon, 5 axe emojis that light up, skip hint, diagonal wipe - no logo/hero/bar (owner 2026-10-05)"),
  Lessons Learned, Request History/<today>.md; graphify --update only if no other chat is running one.
```
