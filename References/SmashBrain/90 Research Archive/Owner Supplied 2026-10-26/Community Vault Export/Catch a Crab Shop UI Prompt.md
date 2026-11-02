> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Catch a Crab Shop UI Prompt

Paste into the Catch a Crab chat to polish its shop so it matches Build A Nest's "Exclusive Shop". Written 2026-10-04 from the Build A Nest chat. Related: [[Catch a Crab]], [[Build a Nest]], [[New Game Starter Prompt]], [[Design Rules]], [[Lessons Learned]].

```
Polish the Catch a Crab SHOP UI (ClientShop.luau / CrabClient.Shop) so it looks and works like Build A Nest's "Exclusive Shop".
Before starting: use your skills (roblox-ui, roblox-dev), read the vault (Design Rules, Lessons Learned, Catch a Crab, Catch a Crab Robux,
Reference Images) and run `graphify query "Build a Nest shop UI store cards robux button"` in C:\Users\<user>\Notes\Roblox.
You may READ .tools\BuildANest\NestClient.luau (the Store section in refreshPanel, card(), fancyCard(), robuxButton(), priceButton(),
glisten(), window()) as the reference - copy the patterns, never edit Build A Nest files.

LOOK (same as Build A Nest):
- Window: coloured studded header with the shop icon poking out top-left, big FredokaOne title, a blue "Gift A Player" button and the
  icon-pack red X on the right. Dark see-through body with faint studs; content in a scrolling list.
- Sections with centred "~ TITLE ~" headings, in this order: FEATURED (Starter Pack / limited pack with a REAL timer, Daily Deal with a
  real "new deal in" timer), then boosts / server luck, then cash packs, then GAMEPASSES. Put the highest-value things at the top.
- Every card: rounded colour card, a big icon from the Free Icon Pack v3.1 "1st Outline 256px" only, turning light rays behind the icon,
  a shine sweeping across, faint copies of the icon drifting down (one shared animation loop, only while the shop is open).
- Buy buttons: green studded button with a big Robux icon + price; owned passes show a grey "OWNED". Charm prices (99/149/199/249),
  lots of cheap 5-36 R$ items, managed pricing OFF.
- Cards grow a little on hover (PC). Text never smaller than ~22 px at phone size.

BEHAVIOUR:
- Buttons use a swipe-safe tap (tapConnect: InputBegan/InputEnded with a 14 px move limit, max 1.5 s, PLUS an Activated path for
  gamepad/keyboard). Window bodies Active = true so taps don't fall through to the dim background.
- Thank-you card after EVERY purchase; global rainbow chat line ONLY for gamepass buys/gifts.
- Gifting: pick a player in the server, the recipient sees "A GIFT! from <name>", the buyer "THANK YOU!"; you can't gift a pass they
  already own; lock target+pass while a gift prompt is open and RELEASE the lock on cancel, on delivery and when the buyer leaves.
- Server validates everything (prices/ids from CrabConfig, never trust the client). Shop funnel steps logged (Opened -> Prompted -> Bought).
- Closing a window destroys its list contents (performance); reopening rebuilds.

PHONES (test iphone_14, iphone_16_pro_max, ipad_9th_generation, hd_1080 with StudioDeviceSimulatorService):
- Same layout as PC, just scaled to fit (owner rule). Windows ~90% of screen width, shorter + scrolling; header never under Roblox's top bar.
- Gotchas from Build A Nest: CanvasPosition and AbsolutePosition are BOTH on-screen (scaled) pixels; a ScreenGui with Global ZIndex hides
  buttons under a higher-ZIndex parent (bump descendants); popups wait until no window is open, dim the screen behind, and never stack;
  Studio virtual clicks land in the wrong place on phone presets - click-test on hd_1080, use instance_path.

DONE WHEN: selftest passes, screenshots on all 4 devices look clean (show me), installed in EDIT mode (stop playtest first), HTTP off,
saved + published with SaveStudio.ps1 "Catch" -Publish, version checked on Creator Hub, and the vault Changelog / Lessons Learned /
Design Rules / Request History updated (graphify --update only when no other chat is running one).
```
