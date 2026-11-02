> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Testing and QA

How to test a Roblox game properly before every publish: Studio play modes, multi-client, devices, network, data, automated suites and real players. Checked 2026-10-02.

## Studio play modes (Test tab)
- **Play** (F5): spawns you at a SpawnLocation as a client + server in one. Most testing.
- **Play Here**: spawns at the camera. Fast for checking a far stage.
- **Run** (F8): server only, no character. For NPC/physics/boss logic and server-side self-tests.
- Client/Server toggle while playing: switch the Explorer view between what the client and the server see. Bugs that differ between them are replication bugs.
- **Stop** (Shift+F5) resets the place; play-mode edits are lost unless copied out.
- Output window: open it every test. Client and server messages are both there in Play.

## Multiple clients (Test > Clients and Servers)
- Start a local server + 2-8 clients. Needed for: other players seeing animations/pets, trading, bosses, leaderboards, friend boosts, collisions.
- Each client is its own window; the server window shows server Explorer and Output.
- Late 2026 roadmap: "Multiple client views" (several clients beside the server in one playtest). Not shipped yet (unverified).
- `StudioTestService` (2026) lets plugins/scripts start Play/Run sessions with up to 8 simulated clients and add/disconnect players mid-session.

## Devices and screens
- **Device emulator** (Test > Device): phones, tablets, console (10-foot UI), custom resolution. Check: buttons reachable by thumbs, nothing under the notch, text readable.
- Respect safe areas: `ScreenGui.ScreenInsets = Enum.ScreenInsets.CoreUISafeInsets` (default) keeps UI away from Roblox top bar and notches. Use `DeviceSafeInsets` only for backgrounds.
- Test at phone landscape about **844x390** (Lessons Learned).
- `StudioDeviceSimulatorService` (May 2026) makes device switching scriptable (resolution, DPI, orientation).
- Touch: the emulator turns mouse clicks into touches but cannot do multi-touch or real thumb sizes. Real phone testing is still required.
- **Gamepad**: plug in an Xbox/PlayStation controller in Studio. Every menu must be reachable with `GuiService.SelectedObject` / D-pad; ButtonA must press buttons. If not, turn console off in allowed devices.
- On-device testing from Studio is planned for early 2027.

## Network emulation
- File > Studio Settings > Network > **Incoming Replication Lag** (seconds). 0.2-0.3 shows real-world feel. Known to be inaccurate (doubled, not like real lag), so it only finds obvious problems.
- Things to watch with lag: double-click buys, UI that waits for server replies, hit detection, tweens fighting server positions.
- Packet loss simulation: no proper Studio setting (unverified). Test on a real bad Wi-Fi phone.

## DataStores safely
- In Studio, DataStores only work if Experience Settings > Security > **Enable Studio Access to API Services** is on. That hits the **live** data.
- Safer options:
  - Separate **test universe** (copy the place, publish to a new experience) with its own DataStores.
  - Use a different store name in Studio (`RunService:IsStudio() and "PlayerData_Studio" or "PlayerData"`).
  - Mock store in memory for unit tests.
- Never run wipe/migration code in Studio against the live store.
- Test: first join (empty data), rejoin (loads), leave during save, server shutdown (`BindToClose`), two servers (session lock). See [[Data and Saving]].
- Purchases: in Studio, prompts are test purchases (no Robux). Our Purchases module grants free in Studio when the id is 0. Check `ProcessReceipt` returns `PurchaseGranted` only after saving.

## Unit tests
- Keep math in pure ModuleScripts (prices, damage, rebirth cost, formatting) so they can be tested without a game.
- **Jest-Lua** (jsdotlua/jest-lua): Jest-style `describe/it/expect`, runs in Studio or from the command line (run-in-roblox / Lune-based runners). Modern choice for Rojo projects.
- **TestEZ**: older, still works, simpler. Fine for small projects.
- Without a framework, a ModuleScript with `assert`s run from the command bar is enough.

```lua
-- Tiny test runner pattern (no framework)
local failed, total = {}, 0
local function check(name: string, ok: boolean)
	total += 1
	if not ok then table.insert(failed, "FAIL " .. name) end
end
check("rebirth 1 cost", Balance.RebirthCost(1) == 10)
check("format 1.2M", Format.short(1_234_567) == "1.2M")
print(("%d checks, %d failed"):format(total, #failed), table.concat(failed, "\n"))
```

## In-game self-test harness (pattern from this project)
This game uses `ServerStorage.StudioTestHook`, a Studio-only server module with a command interface:
- Commands: `ready, set, get, action, run, clear, boss, hurt, products, grant, feedback`.
- Suites: **selftest** (340 checks: stages, eggs, pets, fighters, items, bosses, revive, purchases, saving), **calctest** (60: power, wins, rebirths, eggs, prices, number display), **systemtest** (33 end-to-end: training, hatching, potions, rebirth, quests, travel, revive, boss queue, all products).
- **Attribute bridge**: when a tool can't call the module directly, set ServerStorage attribute `RunTests` (e.g. `set|["TutorialDone",true];selftest;calctest;systemtest`); the server runs it and writes `TestResult`.
- Reusable rules for any game:
  - Guard with `RunService:IsStudio()` so it can never run live.
  - Drive the **real** server code paths (the same Action handler players use), not copies.
  - Each check: name, expected, actual. Print only failures + totals.
  - Reset state between checks (`clear`), or tests pass/fail by order.
  - Run suites **one at a time** (a 4-minute call was lost when Studio crashed).
  - Add a check every time a bug is fixed (that is the regression list).
- Details: Claude Technical Notes, How Claude Works.

## UI automation
- `VirtualInput` (May 2026) simulates mouse/keyboard/pointer like real hardware. Good for clicking through menus in tests.
- This project: Studio MCP `user_mouse_input` with instance paths, then screenshots. SurfaceGuis may look blank right after creation; screenshot again.

## Smoke test before every publish
1. Ctrl+S (owner). Output clean on Play (no red, no yellow spam).
2. All suites pass.
3. New player: tutorial, first train, first win, first egg, first rebirth.
4. Old player data loads (rejoin with existing save).
5. Every shop button opens a prompt; one test purchase per product type grants.
6. Every menu opens and closes on phone size; joystick off while menus open.
7. Teleports between worlds/stages; return to lobby.
8. 2-client test for anything multiplayer touched.
9. Leave and rejoin: data saved.
10. Check the thing that changed plus its neighbours (a fix in one lobby may break the other).

## Real players and testers
- **Private testing**: make the game private and add testers as collaborators with Play permission, or use a separate test experience.
- **Experience Betas** (Dec 2025): public but hidden from recommendations; beta data does not hurt launch ranking.
- **Early Testing** (late 2026, announced): up to 10 age-checked friends of similar age. Not shipped yet (unverified).
- Ask testers to record the screen. Watch where they get stuck; don't explain the game.
- This project: Claude can't test real touch input or other real players; the owner does that.

## Bug reports
- In-game "Report bug" button: player text (filtered, rate-limited) + auto data (version, device, position, last errors) saved to a DataStore or sent via HttpService to a webhook proxy. Never send personal data.
- Use `game.PlaceVersion` in reports to know which publish it was.
- "Player support requests" tool in Creator Hub was announced for late 2026.

## Error report in Creator Hub
- Creator Hub > game > **Monitoring > Errors** (Error Report): top server and client script errors with counts after publish. Check within an hour of a publish and in the daily analytics check.
- Late 2026: Observability platform with session traces (announced).
- `ScriptContext.Error` on the server can log your own error counts to analytics.

## Console cleanliness
- Aim for zero errors and zero repeating warnings. A noisy Output hides the real error.
- Remove debug prints before publishing or gate them with a `DEBUG` flag.
- Common noise: `Infinite yield possible` (wrong `WaitForChild` path), missing assets, failed animation loads.

## Performance testing
- Test on the oldest phone available (2-3 GB RAM Android). Watch FPS, memory, load time.
- Studio: MicroProfiler (Ctrl+Alt+F6), Developer Console (F9) Memory and Network tabs, Script Performance.
- Stress: 8 clients + all pets out + boss fight. See [[Performance and Optimization]].

## Checklist
- [ ] Output clean in Play and in a 2-client test.
- [ ] Self-test, calc test, system test pass (one at a time).
- [ ] Phone size, tablet, and gamepad checked in the emulator.
- [ ] Data: new player, returning player, rejoin all correct; live store not touched by test code.
- [ ] Purchases grant once, save first.
- [ ] Regression checks added for every bug fixed this update.
- [ ] Error report checked after publish.

## Mistakes we've made / common mistakes
- A mid-line `--` comment broke a whole script; caught only by running tests and reading Output (Lessons Learned).
- Inserting before `function X(` split `local` off and broke the client script.
- Joystick stealing taps over menus and scroll lists eating taps: only found at phone size / on a real phone.
- Long single test call lost when Studio crashed; run suites separately.
- World 2 lobby forgot fighter previews because only World 1 was tested. Test every copy.
- Black screenshots when Studio's 3D view stopped rendering; check by code.
- Using live DataStores in Studio for tests.

## Learned on Build a Nest (2026-10-03)
- Studio MCP `user_mouse_input` x/y are measured below Roblox's top bar (GuiInset, 58 px here): a point from a screenshot or `WorldToViewportPoint` needs y - 58. Prefer `instance_path` for GUI buttons.
- `execute_luau` that changes the camera is reset to Custom afterwards - measure and click in the same state.
- Highlights and AlwaysOnTop BillboardGuis don't show in `screen_capture`: check their properties from the Client datamodel.
- Cards that hide on a timer can be gone before a tool click lands; also test the handler directly (server test hook).
- Studio reports rewarded video ads as available even when the game isn't enabled - don't trust Studio for ad availability.
- In Studio the server answers in about one frame, so client-side predictions are invisible there; real-device tests show them.
- Keep a server test hook (BindableFunction, Studio only) with commands to jump states: cash, give, playtime, clock (time of day), boost.

## Sources
- [New Studio Testing APIs (May 2026)](https://devforum.roblox.com/t/new-studio-testing-apis-and-assistant-improvements/4657854)
- [Introducing StudioTestService](https://devforum.roblox.com/t/introducing-studiotestservice/4116257)
- [Creator Roadmap 2026: Fall Update](https://devforum.roblox.com/t/creator-roadmap-2026-fall-update/4880208)
- [RDC26: What We Announced](https://devforum.roblox.com/t/rdc26-what-we-announced/4865880)
- [Experience Betas](https://devforum.roblox.com/t/a-new-way-to-test-before-launch-experience-betas/4144485)
- [Jest-Lua](https://jsdotlua.github.io/jest-lua/)
- [NetworkSettings.IncomingReplicationLag](https://create.roblox.com/docs/reference/engine/classes/NetworkSettings#IncomingReplicationLag)
- [Replication Lag doesn't match real lag (bug report)](https://devforum.roblox.com/t/replication-lag-setting-does-not-match-real-network-lag-behavior/4533954)
- [Data stores](https://create.roblox.com/docs/cloud-services/data-stores)
