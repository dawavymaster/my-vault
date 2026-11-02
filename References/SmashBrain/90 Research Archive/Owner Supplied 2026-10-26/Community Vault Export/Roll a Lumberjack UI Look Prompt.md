> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Roll a Lumberjack UI Look Prompt

Paste into the Roll a Lumberjack chat. This is a look-and-feel pass over ALL the UI (HUD, icons, every menu, pop-ups, loading screen). It is not about gameplay. Written 2026-10-05 from the Build A Nest chat, using the real files in `.tools/RollALumberjack/` and the Roll a Lumberjack section of [[Design Rules]]. Related: [[Roll a Lumberjack]], [[Roll a Lumberjack Shop Prompt]], [[Catch a Crab Polish Prompt]].

```
ROLL A LUMBERJACK - UI LOOK + FEEL PASS (every screen, every menu, every icon). NO gameplay, economy or world changes.
Goal: every screen looks like ONE game, made by a studio: Build A Nest's house style + a lumberjack/wood identity, calm on
phones, and nothing that looks "AI-made".

BEFORE STARTING
1. Use your skills: roblox-dev:roblox-ui, frontend-design / impeccable (critique + polish), superpowers:brainstorming (only for
   the wood-skin choice below), graphify.
2. Read: Design Rules.md (whole file - the "Roll a Lumberjack (owner 2026-10-05)" section wins over everything else),
   Lessons Learned.md, Reference Images/ (Roll a Lumberjack + Build A Nest + Catch a Crab refs), Roll a Lumberjack.md,
   Asset IDs.md. Run `graphify query "Build a Nest UI house style window tile icon"` in C:\Users\<user>\Notes\Roblox.
3. Read the code you'll change: .tools\RollALumberjack\LumberUI.luau (the kit: U.tile, U.window, U.card, U.section, U.txt,
   U.glisten, U.studs, U.ICON, U.fit, U.toast, U.announce), LumberHud.luau, LumberShop.luau, LumberRewards.luau,
   LumberIndex.luau, LumberCodes.luau, LumberAdmin.luau, LumberLoading.luau, LumberClient.luau, LumberWeather.luau.
   Reference (READ ONLY, never edit): .tools\BuildANest\NestClient.luau (tile(), window(), card(), fancyCard(), robuxButton(),
   priceButton(), glisten(), alertBadge(), fit(), the tutorial spotlight).
4. FIRST deliverable: an audit. Screenshot every screen on hd_1080 AND iphone_14 (HUD fresh player, HUD after tutorial, every
   window: Shop, Gift, Rebirth + Rebirth Shop, Index, Daily, Gifts, Quests, Codes, Settings, News, Offline, Admin; the
   thank-you card, toasts, announce, tutorial spotlight, roll reveal, loading screen). List every place that breaks a rule
   below (file:line + what's wrong). Show me the list + screenshots BEFORE changing anything.

THE HOUSE STYLE (already in LumberUI - make EVERY screen use it; no one-off frames)
- Font: FredokaOne for all UI text. Text has an INK (12,10,20) UIStroke, thickness max(2, size/10). Numbers use U.money / C.Short.
- Tiles + buttons: square (NO UICorner), 3-px INK Miter stroke, vertical 3-stop gradient (top = col lerp white 0.4, middle col,
  bottom = col lerp black 0.3), FAINT studs (U.STUDS, tile 46 px, ImageTransparency 0.55) on top of the colour.
  Hover 1.08 + soft tick, press 0.94 + click, release 1.0 (TweenService only, no RenderStepped easing).
- Windows: coloured header tile 70 px (glisten + top shine, no moving shine), icon-pack icon 84 px poking out top-left
  (-22, -18), title 44 px left-aligned, icon-pack red X (62 px) right. Body = dark glass (38,40,48) at 0.1, 4-px Miter stroke,
  faint studs. Content = ScrollingFrame + UIListLayout, padding 10. Scroll bar only when content really doesn't fit.
  Opens with a 0.25 s Back-out pop from 0.85, dimmed screen behind, ONE window at a time, tapping the dim closes it.
  Messages while a window is open go to its bottom strip, never a toast behind the window.
- Section titles: "~ NAME ~" 38 px. Cards: U.card + big icon/viewport + name in GOLD + what it does in one short line.
- Buy buttons: green (110,220,40) tile, Robux icon + price ("ONLY (R) 29" style on cheap buys). Owned = grey "OWNED".
  Prices come from GetProductInfoAsync (managed pricing is ON) - never a hardcoded Robux number on screen.
- Badges: icon-pack Exclamation (Alert) wiggling +-12 deg for "!"; see-through white bubble for numbers. Never a red pill,
  never covering a number.
- Rarity names: rarity colour; Exclusive (Moose Rider) + Secret = sliding rainbow text everywhere they appear.
- Sounds: every tap = click, hover = soft tick (max 1 per 0.08 s), window open = pop, buy = cash sound. Slight pitch
  variation (0.95-1.05). Music + SFX follow the Settings sliders.

ICONS (strict)
- Only the owner's Free Icon Pack v3.1 (C:\Users\<user>\Downloads\Free Icon Pack v3.1 (Basic)), always the 256px
  "1st Outline" file (the Upgrade arrow uses "2nd Outline"). Already uploaded ones are in U.ICON - reuse them.
- Need an icon that isn't uploaded (axe, tree, log, saw, cabin, leaf, snowflake, storm)? Look in the pack first; if it's there,
  upload the see-through PNG (never the white-background jpg) to the Swoozy Games group and add it to U.ICON + Asset IDs.md.
  If the pack has none, use a flat picture with a thick black outline in the same style (like Catch a Crab's crab icons) -
  show it to me first. Lumberjacks + trees in menus = small 3D viewports (U.jackIcon / U.treeIcon); locked = fully black
  silhouette, empty = black R6 + white "?".
- Every icon has a dark outline and is the SAME visual size in its slot (fill the space, no tiny icons in big cards).
- Different things never share an icon (Daily = Calendar, Free Gifts = PurpleGift, Starter Pack = Gift, Quests = Scroll).

LUMBERJACK IDENTITY (owner: "NOT the AI look")
- No big yellow FredokaOne titles. Big words (logo, TIMBER!, RARE reveal names, "REBIRTH!") use carved-wood LuckiestGuy:
  cream (255,240,215) with a deep brown outline, slight tilt - the same recipe as LumberLoading.luau / LumberWorldBuilder.luau.
- Wood skin for windows - DESIGN 2 OPTIONS, screenshot both on ONE window (the Shop) on PC + iPhone, and ask me to pick:
  A) house style as-is, header colours shifted to warm forest tones (pine green, maple red, birch cream, oak brown) and
     LuckiestGuy cream window titles;
  B) A + a thin wood-plank strip under the header (one ImageLabel / gradient, studs stay faint) and warm dark-brown glass
     body (45,36,30) instead of grey.
  Apply the winner to every window through U.window only (one place), never per window.
- Keep it calm: no extra glows, particles or moving shines on the HUD. Animation only where it means something
  (ready-to-claim bounce, "!" wiggle, rebirth % bounce when ready, shop card rays/falling icons while the shop is open).

HUD (same layout on every device, phones = the same thing scaled down - NO separate phone layout)
- Left: 2-column tile grid (SHOP 0, REBIRTH 1, INDEX 2, DAILY 3, GIFTS 4, QUESTS 5 via H.leftTile) under Roblox's top bar
  (ScreenInsets CoreUISafeInsets), labels under icons, one button per thing (Shop only here).
- Cash bottom-left (big, CASH green), NEXT GOAL bar top-middle, boosts/weather/friends bottom-right (icon + timer above +
  multiplier below, tap = small "why" box), cheap buys stacked on the right (max 3, each a living card matching the reward tiles).
- Admin tile only for admins, right of NEXT GOAL, crown icon (the UI is never the security - server locks stay).
- New players (tutorial not done) see only what the tutorial needs; the rest fades in when it ends.
- Touch: NO buttons in the move area. Move Roblox's DynamicThumbstickFrame to start 55% down (Build A Nest fit()) and keep
  every tile above it; re-apply on resize. Check with the thumbstick on screen.

POP-UPS + FEEDBACK
- Pop-ups (offline earnings, deals): small, between the HUD columns on phones, dimmed behind, never stacked, never on top of a
  window. Reward claims = a short line, never a big card. No popup on every purchase (thank-you card + sound only).
- Toasts: one at a time, short, grade-3 words, gold for good / white for info / red only for "can't".
- Big announcements only for rare moments (Legendary+ roll, secret, rebirth, server-wide events).
- Tutorial: dim screen + one lit thing + one big sentence; arrows small (44 px).
- Loading screen: wall dim (icon tiles 0.75 transparent under a 65% black shade), only the logo + the player's best
  lumberjack bright; ends with the diagonal black wipe (Build A Nest NestLoading).

PHONES (most players)
- Windows ~90% of screen width, text >= ~22 px on screen, REBIRTH! / CLAIM / BUY at the TOP of a window (phones see the top
  first), nothing under Roblox's top-bar buttons, tap targets >= 44 px on screen.
- Test on iphone_14, iphone_16_pro_max, ipad_9th_generation, hd_1080 (use instance_path clicks on hd_1080 - phone presets
  misplace MCP clicks). Studio screen_capture can show the 3D world black; judge UI only.

PERFORMANCE
- Closed windows destroy their contents (animations stop). Shop card animation = ONE shared loop, only while the shop is open.
  Viewports: no per-frame re-render of many slots (slow spin on the hovered/selected one only).

DONE WHEN
- Every screen from the audit is fixed and re-screenshotted on the 4 devices (show me before/after, side by side).
- No hardcoded colours/fonts outside LumberUI (grep for Color3.fromRGB / Enum.Font in the other UI files - each one is either
  moved into the kit or explained).
- Selftest still passes (LumberTest selftest) and the PaceBot is unchanged (this pass must not touch gameplay).
- Installed in EDIT mode, Allow HTTP Requests OFF, saved + published, version checked on Creator Hub (Places > Version
  History). Never change the game's privacy.
- Vault: Changelog, Design Rules (every taste rule I give you, one line each), Lessons Learned, Request History/<today>.md,
  Reference Images (save every image I send), then graphify --update only if no other chat is running one.
```
