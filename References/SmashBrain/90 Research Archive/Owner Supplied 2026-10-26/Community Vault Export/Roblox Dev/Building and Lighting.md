> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Building and Lighting

How to build maps, lobbies and props for kid-friendly Roblox simulators, and how to light them. Checked 2026-10-02.

For building map pieces in Studio, also follow the `roblox-world-builder` skill. Owner taste: Studs material, clean and close to the reference, "not over the top", no z-fighting (Design Rules, Game Dev Playbook).

## Scale
- 1 stud is roughly 28 cm. A default R15 character is about 5 studs tall; an **R6** character (what our fighters use) is about 5 studs tall and 4 wide at the shoulders.
- Doors at least 8 studs tall and 6 wide. Paths 12-20 studs wide so a crowd with pets fits. Steps no more than 2 studs (characters walk up ~2 studs without jumping).
- Default walk speed 16 studs/s: a 200-stud walk takes ~12 s. Keep spawn to the first fun thing under ~5 s of walking.
- "A bit bigger" from the owner means about 10-15%.

## Layout for simulators and lobbies
- **Spawn hub in the middle.** From spawn a new player should see: the thing to click/train on, the eggs, the shop, and the way to the next area.
- **Something cool at spawn:** the rarest fighter/pet on a podium (Getting Players).
- **Clear paths:** a different colour or material for the walkway; arrows or a guide beam for the tutorial (the guide arrow must not pass through walls).
- **Landmarks:** one big recognisable thing per area (portal, tree, statue) so kids can say "go to the big tree".
- **Sightlines:** put the locked next-world portal or big boss arena where it's visible from spawn - players want what they can see.
- **Group by job:** eggs together, shops together, training gear together. Don't scatter.
- **Edges:** rounded hills or cliffs plus an invisible wall, not a sudden drop.
- **Stages/worlds:** each area has its own colour theme. Our World 1 route runs +X from the lobby; World 2 is +3000 Z (Worlds and Stages).
- Portals and important props face where players come from (usually spawn):

```lua
local spawnPos = workspace.SpawnLocation.Position
model:PivotTo(CFrame.lookAt(pos, Vector3.new(spawnPos.X, pos.Y, spawnPos.Z)))
```

## The Studs look (MaterialVariant)
"Studs" is **not** a built-in material. It is a `MaterialVariant` in `MaterialService` with `BaseMaterial = Plastic`.

```lua
part.Material = Enum.Material.Plastic
part.MaterialVariant = "Studs" -- name of the MaterialVariant in MaterialService
```

- Setting `Material = Enum.Material.Studs` doesn't exist. Setting only the variant name without Plastic does nothing.
- To make it: MaterialService > insert `MaterialVariant`, name it, set `BaseMaterial`, `ColorMap`/`NormalMap`/`RoughnessMap`, and `StudsPerTile` (texture repeat size).
- You can also set `MaterialService.PlasticName = "Studs"` to make every Plastic part use it by default. We set it per part so Glass and Neon accents stay as they are.
- Keep studs **subtle** (faint normal map, low contrast). Strong studs look bad - same rule as UI.
- Glass or Neon only for small accents (one or two glowing parts per object).
- MaterialVariants are shared across all parts, so they are cheap compared to a SurfaceAppearance per part.
- AI option: Assistant / MCP `generate_material` makes a MaterialVariant from a prompt. Fine for one-off surfaces; check it matches the faint studs look.

## Terrain
- Good for: big natural ground, water, smooth hills, caves. One terrain cell is 4x4x4 studs.
- Costs: terrain memory grows with area and detail; water and grass decoration cost on phones. Turn off `Terrain.Decoration` (animated grass) for phone games.
- For a blocky Studs game, parts look more on-style than terrain. Use terrain only where you need smooth nature (World 2 snowfields could use it).
- Terrain is streamed like parts with StreamingEnabled.

## Meshes from Blender
- **Units:** set the Blender scene `Unit Scale` to 0.01 (the usual Roblox export setting so sizes don't come in 100x off), or fix the size in the 3D Importer preview. Always check the imported size against an R6 character (5 studs tall).
- **Before export:** apply all transforms (Ctrl+A > All Transforms), set the origin where you want the Roblox pivot (usually bottom centre), remove hidden helper objects, triangulate if shading looks wrong.
- **Format:** FBX for anything rigged or animated, OBJ or FBX for static props (glTF also imports). Forward -Z, Up Y.
- **Limits:** 20,000 triangles per mesh; keep props far lower. Textures 1024x1024 max.
- **Textures:** bake a Base Color PNG. A model imported "as one mesh without a texture" comes in plain grey (happened with the Luffy model).
- **Rigged characters:** for R6 export six separate rigid meshes (Head, Torso, Left/Right Arm, Left/Right Leg) in a neutral pose, and keep accessories with the body part they belong to. One single static mesh can't be animated.
- **Our pets:** first made as Blender meshes, then rebuilt as simple cubes by code (`PetBuilder` + `PetRecipes`). Code-built pets were easier to keep in the house style, change in bulk and reject loose parts. Use Blender when the owner asks for a model "through Blender" or the shape can't be made from blocks; use code for blocky style items. Basic UI icons are PNGs, not Blender (Pets).
- **3D Importer** (File > Import 3D): shows a preview, warnings (too many triangles, missing textures), and lets you set scale, anchor, and whether to import as a Model. Read the warnings before you click Import.

## Creator Store models and Packages
- **Creator Store safety:** free models often contain hidden scripts (backdoors that give exploiters admin, or that load outside code with `require(id)`). Before using one:
  - Search the model for any `Script`, `LocalScript`, `ModuleScript` and read or delete them.
  - Search for `require(`, `getfenv`, `loadstring`, `InsertService`, `MarketplaceService` and long strange strings.
  - Prefer verified creators and Roblox's own assets. Check for weld/collision problems and unanchored parts.
  - Re-check the triangle and part count.
- **Packages:** turn a reusable piece (portal, egg stand, shop booth) into a Package so updating one copy updates all. Useful when a lobby is copied (World 2's lobby is a copy of World 1's). Turn on AutoUpdate only when you trust the changes.

## Z-fighting (flickering faces)
Happens when two faces share the same plane and overlap with different colour or material.
- Never put two parts' faces exactly on the same plane. Offset at least 0.02-0.05 studs, or merge them.
- Rings/arches made of blocks: alternate neighbour depth by ~0.05-0.06 (our `PortalBuilder.luau` does this).
- Protruding details (gems, trims) are deeper than the frame, not equal.
- **Fix used on 2026-10-01:** grow the smaller part by 0.04 along the axis of the shared face (keep its CFrame). Fixed cabin roofs, gates, ice crystals, the reward chest, egg pedestal, portals and leaves.
- Bottom faces resting on ground at the same height are hidden; ignore them.
- SurfaceGui panels filling an opening: make them about +0.15 studs bigger on each side than the hole, or a sliver gap shows.

## Map audit
- Run `.tools/MapAudit.luau` from the vault (paste into the Studio command bar / `execute_luau`, read-only) after every map change. It reports:
  1. Props (trees, rocks, bushes, lamps...) cutting into walls or hills.
  2. Z-fighting: coplanar same-direction overlapping faces with a different look.
- Fix clipping props by moving them sideways to the nearest clear spot on the same ground part. Hills built into each other on purpose are fine.
- Copied areas copy their problems: World 2's lobby came from World 1's, so check both.
- After fixing, screenshot from the player's approach angle and close up at joins.

## Barriers, kill bricks, spawns
- **Invisible walls:** `Transparency = 1`, `CanCollide = true`, `Anchored = true`, `CanQuery = false` (so they don't block clicks/raycasts), `CastShadow = false`. Make them tall (50+ studs) so jumping/pets can't get over.
- Our World 1 rule: pad past the seal and use barriers so players can't walk off into unfinished areas.
- **Kill bricks:** server-side, check it's a real character, and don't kill twice:

```lua
local Players = game:GetService("Players")
local function onTouched(hit: BasePart)
	local hum = hit.Parent and hit.Parent:FindFirstChildOfClass("Humanoid")
	if hum and hum.Health > 0 and Players:GetPlayerFromCharacter(hit.Parent) then
		hum.Health = 0
	end
end
for _, brick in game:GetService("CollectionService"):GetTagged("KillBrick") do
	brick.Touched:Connect(onTouched)
end
```

- For kids' games, prefer "fall = teleport back" over "fall = die".
- `FallenPartsDestroyHeight` (Workspace) as a last-resort catch.
- **SpawnLocation:** `Neutral = true` (no teams), `Duration = 0` (no force field) unless you want spawn protection, `AllowTeamChangeOnTouch = false`, `CanCollide` on, put it on flat open ground with nothing on top. Several spawns spread out stop crowding. Delete the default spawn you aren't using - a stray one makes players spawn in odd places.
- Win pads / triggers: big enough that kids can't miss them, checked by the server.

## Lighting
Since 2025, `Lighting.Technology` is replaced by two properties (not scriptable) (checked 2026-10, source: https://devforum.roblox.com/t/let-there-be-unified-light-unified-lighting-is-fully-live/3401512):

| Old Technology | `LightingStyle` | `PrioritizeLightingQuality` |
|---|---|---|
| Future | Realistic | Enabled |
| ShadowMap | Soft | Enabled |
| Voxel | Soft | Disabled |

- **Kid simulators:** `LightingStyle = Soft` looks friendly and bright; `Realistic` gives sharper shadows and better local lights. `PrioritizeLightingQuality = Disabled` lets low-end devices lower lighting first to keep frame rate.
- `Ambient` (indoor/shadow fill) and `OutdoorAmbient` (outdoor shadows): raise them (e.g. 120-150 grey, slightly warm) so shadows are never black.
- `Brightness` 2-3 for daytime. `ExposureCompensation` small tweaks (-0.3 to +0.3) to stop snow or white areas blowing out (World 2 needed a tint for that).
- `EnvironmentDiffuseScale` / `EnvironmentSpecularScale` add sky light and reflections; 0.5-1 looks richer.
- `GlobalShadows` on, but turn off `CastShadow` on decor.
- **Post effects (children of Lighting):**
  - `ColorCorrectionEffect`: small saturation boost (0.1-0.2) and a light tint per world.
  - `BloomEffect`: low Intensity (~0.5), high Threshold (~1.5-2) so only Neon glows. Too much bloom washes out UI-looking builds.
  - `SunRaysEffect`: subtle (Intensity 0.05-0.1).
  - `DepthOfField`: skip (expensive, blurs the view kids need).
- **Atmosphere:** `Density` 0.2-0.35 for soft distance haze that hides streaming edges; set `Color`/`Decay` to match the world (warm for World 1, blue for snow).
- **Sky:** a cartoon skybox; `Clouds` (in Terrain) are cheap and look nice; set `Cover` 0.4-0.6.
- **Day/night:** for simulators, keep a fixed bright time (`ClockTime` ~13-14). A day/night cycle makes UI and builds harder to read at night; if used, keep nights bright (high ambient). Change `ClockTime` slowly on the server, or on the client per world.
- Per-world lighting: switch presets on the client when the player enters a world.

```lua
-- client: per-world lighting preset
local Lighting = game:GetService("Lighting")
local presets = {
	World1 = {Ambient = Color3.fromRGB(140, 130, 120), ExposureCompensation = 0},
	World2 = {Ambient = Color3.fromRGB(120, 135, 160), ExposureCompensation = -0.25},
}
local function applyWorld(name: string)
	for prop, value in presets[name] do Lighting[prop] = value end
end
```

## Colour palettes for kids
- Bright, saturated but not neon: grass greens, sky blues, warm wood, candy pinks, gold for rewards.
- One main colour per area plus one accent. Rarity colours stay consistent everywhere (Common grey, Rare blue, Epic purple, Legendary gold, Mythic red/rainbow).
- Dark outlines and high contrast on things you can click; muted ground so props stand out.
- Snow worlds: tint whites slightly blue and lower exposure so they don't glare.

## Modular kits
- Build reusable pieces on a grid (4- or 8-stud multiples): wall, corner, floor, arch, pillar, fence, lamp.
- Write each piece as one function positioned from a ground CFrame `G`, so it can be rebuilt, resized and turned (our `PortalBuilder.luau`, `StageBuilder`, `StageThemes`, `SnowThemes`). Save builders in the vault `.tools/` folder - Studio-only copies get lost (after a restart the MCP can't create scripts in ServerStorage).

```lua
local function part(name, size, localCF, color, mat, parent, G)
	local p = Instance.new("Part")
	p.Name, p.Size, p.CFrame, p.Color = name, size, G * localCF, color
	p.Material = mat or Enum.Material.Plastic
	p.MaterialVariant = mat and "" or "Studs"
	p.Anchored, p.CanTouch, p.CanQuery, p.CastShadow = true, false, false, false
	p.Parent = parent
	return p
end
```

## Building plugins
- **Building Tools by F3X:** move/resize/rotate in exact steps, also usable in-game. Popular and safe from the official listing.
- **Archimedes Two:** arcs, circles, curved roads and walls.
- **Brushtool 2:** paint trees, rocks and grass randomly over a surface (then run the map audit).
- **Resize Align / Model Resize / ResizeAlign:** snap faces together, scale whole models.
- **GapFill & Extrude, Part to Terrain, Model Reflect:** fill gaps, convert parts to terrain, mirror builds.
- Only install plugins from known creators; plugins can run code in your place.

## AI generation tools in Studio (2026)
- **Assistant** (in Studio and via the Studio MCP): writes code, inserts Creator Store items (`insert_from_creator_store`), generates meshes (`/generate`), materials (`generate_material`), takes screenshots during playtest (`screen_capture`).
- **Mesh generation** (Cube model, Mar 2026 update): textured meshes from text, batch generation, a Part as bounding box, triangle limit (default 10,000; lower for low-poly). Sept 2026: pick one of four image previews first, or give a reference image.
- **Texture generation** (revamped Sept 23 2026): restyle one or more meshes with a new texture (ribbon button, right-click, `/generate_texture`); exportable for touch-up.
- **Segment Any Mesh** (Sept 2026): `/segment_mesh` splits an imported mesh into up to 5 named parts per run, keeping UVs - useful for turning a single-mesh character into R6 limbs.
- **4D generation** (beta, Feb 2026): players generate working objects in-game (`GenerateModelAsync`). Not something our kids' games need; moderation risk.
- **When good enough:** background props, rocks, odd one-off items, first drafts. **Not** good enough for hero items the owner judges by eye (portals, pets, podium fighters) - those must match the reference and house style. Generated assets are templates that need a quality pass: check triangle count, scale, pivot, colours vs palette, and that the Studs look still fits. Community reports: occasional reset normals and changed mesh IDs.

## Checklist
- [ ] Scale checked against an R6 character; paths and doors wide enough.
- [ ] Spawn shows the main activity, eggs, shop and the way forward; something cool at spawn.
- [ ] Every build part: Plastic + MaterialVariant "Studs" (faint), Glass/Neon only as small accents.
- [ ] Decor anchored, CanCollide/CanTouch/CanQuery off where not needed, CastShadow off.
- [ ] No z-fighting; `MapAudit.luau` run on every lobby/world copy; screenshots of joins.
- [ ] Imported meshes: correct scale, pivot, textures, triangle count; free models scanned for scripts.
- [ ] Invisible walls on all edges; no stray SpawnLocation; falling returns the player.
- [ ] Lighting style chosen; no black shadows; snow/white areas not blown out; bloom subtle.
- [ ] Builder functions saved in `.tools/`.
- [ ] Looked at from the player's approach angle, at phone size.

## Mistakes we've made / common mistakes
- First portal pass had crystals, icicles and big bases: "too over the top". Copy the reference's few defining features, keep the size.
- 39 trees, rocks and grass clumps were stuck in cliff walls across both lobbies and stages; found with `MapAudit.luau`.
- Z-fighting on roofs, gates, chests, pedestals, portals and leaves; fixed with the 0.04 grow rule.
- Assumed "Studs" was a material; it's a MaterialVariant on Plastic.
- A copied lobby carried every bug of the original.
- The tutorial arrow passed through things; guide beams must route around walls.
- Studio's 3D view sometimes stops rendering, making screenshots black - check by code and ask the owner to look.
- (Common) Free models with backdoor scripts; meshes imported 100x too big or small; pivots in the wrong place so models rotate oddly; overusing Neon and bloom.

Related: [[Performance and Optimization]], [[Animation, VFX and Audio]], [[Studio Workflow and Tools]], Thumbnails and Icons, Claude Technical Notes, Lessons Learned.

## Sources
- [Unified Lighting is fully live (DevForum, Jul 2025)](https://devforum.roblox.com/t/let-there-be-unified-light-unified-lighting-is-fully-live/3401512)
- [Instance streaming (docs)](https://create.roblox.com/docs/workspace/streaming)
- [Assistant updates: mesh generation, MCP tools, screenshot tool (DevForum, Mar 2026)](https://devforum.roblox.com/t/assistant-updates-mesh-generation-new-mcp-server-tools-screenshot-tool-and-more/4527258)
- [New texture generation tools, Segment Any Mesh, image previews (DevForum, Sept 2026)](https://devforum.roblox.com/t/introducing-new-texture-generation-tools-segment-any-mesh-and-image-previews/4890084)
- [4D Generation beta (DevForum, 2026)](https://devforum.roblox.com/t/beta-4d-generation-unlock-new-types-of-gameplay/4331818)
- [Accelerating creation with the Cube foundation model (Roblox newsroom, Feb 2026)](https://about.roblox.com/newsroom/2026/02/accelerating-creation-powered-roblox-cube-foundation-model)
- [Material Generator beta (DevForum)](https://devforum.roblox.com/t/material-generator-beta/2224446)
- [Mesh Streaming and Improved Cloud LoDs (DevForum, Apr 2026)](https://devforum.roblox.com/t/introducing-mesh-streaming-and-improved-cloud-lods-in-published-experiences-opt-in-phase/4601232)
