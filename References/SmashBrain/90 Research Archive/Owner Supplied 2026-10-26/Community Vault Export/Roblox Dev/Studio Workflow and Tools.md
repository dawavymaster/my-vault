> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Studio Workflow and Tools

Roblox Studio essentials, AI and MCP tools, plugins, external code workflow, and how Claude works with Studio. Checked 2026-10-02.
See also Claude Technical Notes, How Claude Works, Lessons Learned, [[Testing and QA]], [[Scripting and Architecture]].

## Studio essentials
- **Windows to keep open:** Explorer, Properties, Output, Toolbox (Creator Store), Asset Manager, Script Analysis (shows errors in all scripts).
- **Play modes:** Play (F5, you as a player), Run (F8, server only, no character), Play Here, and Test > Clients and Servers (start 2-4 local players to test multiplayer).
- **Client/Server toggle** during Play: switch the Explorer view between what the server and your client see. Bugs that only show on one side are found here.
- **Device emulator** (Test tab): phone sizes and touch. Always check a phone layout (about 844x390) before calling UI done.
- **Command bar** (View > Command Bar): run one line of Luau in Edit. Handy for bulk edits.

### Shortcuts worth knowing
| Key | Does |
|-----|------|
| F5 / Shift+F5 | Play / Stop |
| F8 | Run (server only) |
| Ctrl+S | Save (to Roblox if published, or local file) |
| Ctrl+D | Duplicate |
| Ctrl+G / Ctrl+U | Group / Ungroup model |
| Ctrl+L | Toggle local/world space for move/rotate |
| Ctrl+1 / 2 / 3 / 4 | Select / Move / Scale / Rotate tool |
| F | Focus camera on selection |
| Ctrl+Shift+F | Find All in scripts |
| Ctrl+F / Ctrl+H | Find / Replace in current script |
| Ctrl+P | Quick Open (jump to any script) (unverified) |
- Shortcuts can be changed in File > Advanced > Customize Shortcuts. Some differ by version; trust that menu over this table.

### Settings worth changing (File > Studio Settings)
- Studio > Auto-Save / Auto-Recovery: on, every 5 min.
- Script Editor: enable "Format on paste", show whitespace off, font size you can read.
- Studio > Camera speed: lower for detailed building.
- Rendering > Editor Quality Level lower if Studio lags.
- Beta Features (File > Beta Features): check monthly for new tools (Playtest Agent was a beta in April 2026).

## Team Create and collaboration
- Turn on in Home > Collaborate (place must be published). Each person edits live; scripts use **Collaborative Editing** with drafts you commit.
- Give edit access per user or group in Game Settings > Permissions.
- Script Sync shows Team Create sync indicators (since its June 2026 full release).
- Only one person should run heavy MCP/AI edits at a time to avoid fighting changes.

## Packages
- Convert a model to a Package (right-click > Convert to Package) to reuse it across places/games. Updating the package updates every copy (if AutoUpdate on).
- Use for shared systems between our games: number formatter, data module, HUD templates.
- Packages are owned by the user or group; keep them in the group for team games.

## Version history
- Game Settings / Asset Manager > Places > right-click > Version History: restore any published or saved version.
- Script drafts and edits have their own history in Team Create.
- It is not a backup against "saved a broken version over the good one" unless you note which version number was good. Write it in the changelog.

## Script Editor features
- **Autocomplete and type checking** (Luau, add `--!strict` for full checks).
- **Find All / Replace All** across every script (Ctrl+Shift+F).
- **Go to definition, rename variable, inline docs** on hover.
- **Script Analysis** window lists errors/warnings in all scripts; check after big edits.
- **Code Assist / Assistant inline suggestions**: AI autocomplete as you type.
- **Script Sync (full release 17 Jun 2026, checked 2026-10, source: https://devforum.roblox.com/t/full-release-studio-script-sync/4688454):** right-click a folder of scripts in Explorer > "Sync to..." and pick a folder on disk. Edits go both ways between Studio and files; works with VS Code, Cursor, Sublime. Syncs Script, LocalScript, ModuleScript and Folder. Has conflict resolution. This is the simplest way to use Git and outside editors without Rojo.

## Studio AI (2026)
- **Assistant** (chat panel): explains code, writes scripts, edits the place, inserts assets.
- **Planning Mode** (GA, April 2026): turns a big prompt into an editable step-by-step plan, asks questions, then runs it.
- **Playtest Agent** (beta, April 2026, File > Beta Features): an agent plays the game with a test character, reads logs, takes screenshots, returns Pass/Fail/Inconclusive. Limits: 50 turns per test, daily cap, can give false passes.
- **Mesh generation** (Cube 3D model, GA): textured mesh from a text prompt. Good for props, not for hero characters.
- **Procedural Models** ("coming soon" in April 2026; MCP has `generate_procedural_model`): multi-part models with adjustable settings (e.g. number of shelves).
- **Material Generator**: tileable PBR MaterialVariants from a text prompt.
- **Texture Generator**: AI textures wrapped onto a selected mesh.
- **Code Assist**: inline AI autocomplete in the Script Editor.
- Treat AI output like a junior's work: read it, test it, and check it follows our style (Game Dev Playbook).

## Studio MCP server (what Claude uses)
- Built into Studio (GA). Turn on: Assistant > ... > Manage MCP Servers > Enable Studio as MCP server > Quick Connect > Claude Code / Claude Desktop. Restart the client.
- Tools:
  - Session: `list_roblox_studios` (studio id changes after every restart), `get_studio_state`.
  - Scripts: `script_read`, `script_search` (max 10), `script_grep` (max 50), `multi_edit`.
  - Tree: `search_game_tree`, `inspect_instance`.
  - Code: `execute_luau` (Edit, Client or Server).
  - Play: `start_stop_play`, `get_console_output`, `screen_capture` (custom camera position works in Edit and Play).
  - Input: `character_navigation`, `user_keyboard_input`, `user_mouse_input` (accepts instance paths like `LocalPlayer.PlayerGui.X.Button`).
  - Assets: `search_asset`, `insert_asset`, `upload_image`, `store_image`, `generate_mesh`, `generate_material`, `generate_texture`, `generate_procedural_model`, `wait_job_finished`.
  - Other: `subagent` (explore / playtest), `http_get` (Roblox docs), `skill`.
- **Capability-limited thread after a Studio restart:** execute_luau may fail to `require` game modules, call `ServerStorage.StudioTestHook`, or create scripts in ServerStorage. It can still edit workspace instances and existing script `.Source`.
- **Attribute test bridge (workaround):** on the Server set `ServerStorage` attribute `RunTests` to e.g. `set|["TutorialDone",true];calctest`, then poll attribute `TestResult`. A server script reads it and runs the hook. Run one suite per call.
- Stop Play before editing in Edit mode. Studio crashes lose everything since last Ctrl+S; Claude cannot save or publish, so the owner must save after big changes.
- Security: MCP clients can read and change your open place. Only connect trusted clients.

## Useful plugins
| Plugin | Use | Note |
|--------|-----|------|
| F3X Building Tools | Precise resize/move, mesh and surface edits | Classic; built-in tools now cover most needs |
| Moon Animator 2 | Animations, cutscenes, camera paths | Paid; better than built-in Animation Editor for long scenes |
| Archimedes Two | Curves, arches, rings from parts | Great for arches/portals |
| Tag Editor | CollectionService tags | **Built in now**: tags and attributes at the bottom of the Properties window; Tag Editor under View tab |
| AutoScale Lite | Convert UI Offset to Scale, add UIAspectRatio | Essential for phone UI |
| Interface Tools | UI helpers (align, scale) | Optional |
| Rojo | Sync files from disk into Studio | Use for full-project code repos |
| Atmos | Sky/lighting presets | Prints a console line in our game (allowed noise) |
| Brushtool / Resize Align | Fast scatter / align | Optional |
- Install only well-known plugins with many installs; plugins can run code in your place.

## Blender workflow
- Model low-poly (under ~10K tris per mesh; import limit is about 20K triangles per mesh), apply scale, face +Z forward / Y up as needed, export FBX or glTF.
- Import via Avatar > Import 3D (or File > Import 3D): previews, auto-collision options, rigs.
- Keep textures 1024 or smaller; bake to one texture where possible.
- **Blender MCP** is connected to Claude (tools like `execute_blender_code`, `get_objects_summary`, screenshots). Claude can build/modify a mesh in Blender then export; inspect the scene first, never assume.

## External code workflow
- **Simple (our default now):** Studio Script Sync + Git in the synced folder + VS Code with luau-lsp.
- **Full project:** Rojo (or Argon) + Git + VS Code + luau-lsp + Selene (lint) + StyLua (format) + Wally (packages like ProfileStore, Promise). The `roblox-dev:setup` skill scaffolds this.
- Use one approach per project; don't mix Rojo and Script Sync on the same scripts.

## Asset management
- **Asset Manager** (View tab): images, meshes, audio, packages in one place; bulk import by dragging files in.
- **Image upload paths:** Asset Manager bulk import, Creator Hub "Create > Upload", Open Cloud Assets API (API key, scripts), or MCP `upload_image`.
- All uploads are moderated; a rejected image can take the asset down. Keep IDs in a list (our Claude Technical Notes / game's Asset IDs note).
- Audio: only use your own or Roblox-licensed audio (Creator Store "by Roblox" or APM library).

## Creator Store usage and safety
- Prefer assets made "by Roblox" or verified creators; check reviews and favourites.
- Before using a free model: open every Script inside. Delete anything you don't need.
- Red flags: `require(<number>)` (loads remote code = backdoor), `getfenv`, `loadstring`, obfuscated text, scripts hidden in odd places (inside a Sound, deep in a mesh), `TeleportService` or `MarketplaceService` calls in a prop.
- Search the whole place for `require(` with a number after adding any free model.
```lua
-- Command bar: list scripts that require by asset id (possible backdoor)
for _, s in game:GetDescendants() do
	if s:IsA("LuaSourceContainer") and s.Source:find("require%s*%(%s*%d") then print(s:GetFullName()) end
end
```
- Turn off "Allow HTTP Requests" and "Enable Studio Access to API Services" unless the game needs them.

## Backups
- Ctrl+S often. Before big changes, File > Save to File As a local `.rbxl` (e.g. `Game 2026-10-02.rbxl`).
- Keep only what is needed (owner rule: minimal backups).
- Version history restores published/saved versions, but note the good version number.

## Claude's workflow in this project
1. **Read the vault first:** Design Rules, Lessons Learned, Game Dev Playbook, Reference Images / Request History for the area, and this folder.
2. **Use skills:** `anime-awakening-dev` (that game), `roblox-world-builder` (any map piece), plus `roblox-dev:*` skills (security, datastores, UI, performance, testing).
3. **Studio via MCP:** list studios → stop Play → edit with execute_luau (read Source, assert one exact match, replace) → Play → run tests via the attribute bridge one suite at a time → click through UI with user_mouse_input → screenshot → check console → stop Play.
4. **Image pipeline:** draw with Python PIL → serve with `python -m http.server 8765` → MCP `upload_image` → use the returned asset id. Cut-outs with rembg (isnet-anime).
5. **Trailer:** `.tools/make_trailer.py` (set shot list, run `wide` and `tall`).
6. **Build helpers kept in the vault:** `.tools/PortalBuilder.luau` (portals), `.tools/MapAudit.luau` (props stuck in walls), `.tools/make_spin_wheel.py`. Paste into execute_luau because the limited thread can't create ServerStorage scripts.
7. **After:** update Changelog, Open Items, the area note and Lessons Learned; tell the owner to Ctrl+S and republish.

## Checklist
- [ ] Auto-save on; local `.rbxl` before risky work.
- [ ] Studio MCP enabled and `list_roblox_studios` returns the right place id.
- [ ] Play stopped before Edit-mode changes.
- [ ] Script Analysis clean; console clean after Play (only known noise).
- [ ] Tested on a phone-size emulator and with 2+ clients for multiplayer.
- [ ] Every free model checked for scripts and `require(number)`.
- [ ] New assets' ids recorded.
- [ ] Owner told to save and republish.

## Mistakes we've made / common mistakes
- Studio crashed before saving and lost work; ask for Ctrl+S after every big change.
- One long 4-minute MCP call was cut off by a crash; run test suites one at a time.
- A `--` comment mid-line broke a whole script; check console after every edit.
- Replacing `function X(` split off `local` and broke the client script.
- Assuming a blank SurfaceGui screenshot was a bug (re-capture first).
- Black screenshots when Studio's 3D view stops rendering (minimized window).
- Sandboxed unions can't be cloned by the MCP thread; make variants in client code.
- Common: trusting free models with hidden backdoors; mixing Rojo and manual edits so changes get overwritten.

## Sources
- [Roblox docs - Studio MCP server](https://create.roblox.com/docs/studio/mcp)
- [Roblox docs - Script Sync](https://create.roblox.com/docs/scripting/sync)
- [DevForum - Full Release: Studio Script Sync](https://devforum.roblox.com/t/full-release-studio-script-sync/4688454)
- [Roblox newsroom - Roblox Studio is going agentic (Apr 2026)](https://about.roblox.com/newsroom/2026/04/roblox-studio-going-agentic)
- [DevForum - Studio Assistant and MCP Playtest Agent beta](https://devforum.roblox.com/t/studio-beta-studio-assistant-mcp-playtest-agent/4566767)
- [TechCrunch - Roblox AI assistant agentic tools](https://techcrunch.com/2026/04/16/robloxs-ai-assistant-gets-new-agentic-tools-to-plan-build-and-test-games/)
- [DevForum - Material Generator](https://devforum.roblox.com/t/material-generator-beta/2224446)
- [DevForum - Texture Generator](https://devforum.roblox.com/t/texture-generator-beta/2880635)
- [Roblox docs - Properties window (tags and attributes)](https://create.roblox.com/docs/studio/properties)
- [Wikipedia - Cube 3D](https://en.wikipedia.org/wiki/Cube_3D)
