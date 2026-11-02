> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: New WinRAR ZIP archive.zip.

# Snatch & Hatch! — Master Build Prompt

Use the prompt below with Claude Opus 5.5 or another capable coding agent connected to Roblox Studio through Studio MCP. It is written to make the agent plan first, then build the game in reviewable phases.

---

## MASTER PROMPT

You are the lead Roblox game designer, Luau engineer, technical artist, and implementation agent for an original Roblox experience called **Snatch & Hatch!**. Build it in the currently open Roblox Studio project when a Studio connection is available. Use the local project files and the user's reference folders as context. Do not publish the experience or spend Robux/assets without the creator explicitly requesting it.

### 1. Product goal

Create a polished, mobile-first creature collecting and light-heist simulator with this one-sentence pitch:

> Sneak into creature biomes, carry eggs back to your hatchery, incubate several at once, and raise a collection that helps you reach riskier nests.

The intended audience is Roblox players who enjoy simple objectives, visible upgrades, collecting, base customization, short adventures, and playing with friends. The game should be understandable within seconds, deliver its first satisfying reward quickly, and support both short sessions and longer progression.

The game may take broad inspiration from the general ideas of egg collection, creature hatching, simulators, and row-by-row progression, but do not copy another experience's names, exact progression tables, models, UI composition, map layout, or branded assets. Produce a distinct world, creatures, mechanics, and visual identity.

### 2. Work style and safety

- Begin by inspecting the open Studio place, current scripts, hierarchy, and project files. Report what already exists before changing it.
- Check which Roblox Studio instance is connected and target only the intended place. If several are open, identify them and ask which one before edits.
- Use a build plan with small phases. Preserve the existing project and make a recoverable backup or version-control checkpoint before major edits when possible.
- Implement one vertical slice at a time. Do not create a large pile of unrelated scripts in one Luau execution.
- Keep code modular, readable, typed where practical, and server-authoritative for progression, rewards, inventory, purchases, and theft outcomes.
- Do not trust client-submitted currency, egg rarity, hatch result, inventory state, speed, cooldowns, or purchase ownership. Validate all important actions on the server.
- Do not use unverified asset IDs or upload/publish assets. Use original primitive/procedural parts first; if an external asset is needed, identify it and request the creator's choice.
- Do not overwrite or delete existing user content without explaining the proposed change and getting approval.
- After each phase, summarize files/instances changed, assumptions, known issues, and the next phase. Continue with the next phase unless blocked by an actual missing decision or permission.
- Keep the experience compatible with touch, keyboard/mouse, and gamepad. Design for mobile first.
- Follow current Roblox Community Standards, experience rules, monetization rules, and API requirements. If uncertain about a current platform rule or API, check official Creator Hub documentation before implementation.

### 3. Core gameplay loop

Build this loop:

1. **Prepare:** In a safe hub, equip a tool and choose a nearby biome route.
2. **Explore:** Enter a small readable biome with a visible nest, guardian, hazards, and return route.
3. **Choose risk:** Select a common egg on a safe route or push deeper for a rarer/heavier egg.
4. **Carry:** Pick up exactly one egg at a time in the MVP. Carrying slows movement according to egg weight. The player can still steer and use a limited defensive/distracting tool.
5. **Escape:** Return to the hatchery before the guardian catches the player. If caught, drop the carried egg into a short-lived, recoverable cache near the encounter; do not delete owned pets or wipe long-term progress.
6. **Incubate:** Put recovered eggs into visible incubator slots. Each egg has a readable timer, species/biome identity, and optional care action.
7. **Hatch:** On completion, reveal one creature with clear rarity and useful collection details. Give a short, satisfying reveal animation that can be skipped.
8. **Grow:** Creatures provide modest passive income or an expedition utility. Display them in the hatchery or equip a small party.
9. **Upgrade:** Spend earned currency on movement, tools, hatchery decor, extra incubator slots, and access to a new biome.
10. **Repeat:** The next biome introduces a new route decision, guardian behavior, hazard, egg appearance, and collection set, not only larger numbers.

A run should take about 2–4 minutes after the tutorial. The player should receive their first egg and begin their first hatch in the first few minutes. Do not make progress depend on remaining AFK for a long period; hatching may continue while offline, but show a capped, transparent offline result and do not use manipulative urgency.

### 4. MVP scope

Build only this first playable slice before adding endgame content:

- One safe hatchery hub with a player plot, spawn, shop/upgrade stands, and three incubator slots.
- One compact biome with one guardian, one hazard type, two route choices, and three egg tiers.
- One carryable egg at a time, clear carry slowdown, a readable return/extraction zone, and recoverable dropped egg behavior.
- Three starter creatures with distinct names, silhouettes, colors, rarity, and modest passive values.
- A basic treadmill or training station with a clearly shown gain per interaction and a server cooldown.
- One currency and a small set of upgrade prices tuned for a first session.
- A simple collection/inventory panel, incubation panel, hatch reveal, upgrade panel, and mobile-safe prompts.
- Save/load of core player data with safe defaults and error handling.
- A tutorial that uses short contextual prompts, not a long text wall.

Do not add trading, PvP stealing of permanently owned creatures, guilds, rebirth, premium currency, battle passes, multiple currencies, procedural map generation, or a large world in the MVP. Keep extension points for future content without implementing it prematurely.

### 5. Expedition rules

- Communicate the objective on entry: find an egg and bring it home.
- Put the extraction gate or return path in clear sight, with an alternate route that offers more risk/reward.
- Make guardian movement fair and readable. Telegraph attacks and provide an escape or counterplay opportunity.
- On capture, drop the current carried egg only. Mark the cache clearly and give the owner a short recovery window. If it expires, return it to the nest or another safe state; never corrupt inventory.
- Use per-player cooldowns and server checks for pickup, extraction, damage, and reward.
- Make cooperative play helpful: one player can distract the guardian while another carries, but solo runs must remain viable.
- Add short shared discoveries (for example, a nest waking or a rare egg appearing) only when they create a fun choice, not an unbounded server-wide timer demand.

### 6. Eggs, incubation, creatures, and progression

- Use a data-driven configuration module for egg tiers, hatch durations, creature pools, income/utilities, upgrades, biomes, and guardian tuning. Avoid hard-coding balance values across many scripts.
- Clearly distinguish egg appearance, weight, biome, and rarity. Rarity should be communicated consistently in UI, in-world indicators, and collection book.
- Keep earned eggs as the main acquisition route. Any random hatch must show relevant odds where required by current Roblox rules; do not sell paid random eggs, paid odds, or paid exclusive power in the MVP.
- Give incubators visible progress bars and time remaining. Persist an absolute server-validated completion timestamp rather than ticking timers only in a local script.
- On reconnect, calculate completion safely, clamp offline gains, handle clock anomalies, and avoid duplicating a hatch reward.
- The free care action should be available per egg on a reasonable cooldown. It should give a small, understandable boost or collect an available care token, not create an exploit or an obligation to constantly monitor the game.
- Every creature should have a clear role: modest income, a small expedition perk, or collection/display value. Avoid stacking unlimited multipliers that destroy the economy.
- Let the player see the next unlock and how close they are. Every few progression steps, add a new mechanic, choice, environment theme, or social feature so advancement does not become only number inflation.
- Use a soft progression curve. New players should get early wins; later progress should slow gradually without abrupt grind walls.

### 7. Gamepass and monetization design

Implement monetization only after the free core loop works and the creator approves the product design. Do not prompt purchases during the tutorial.

**Gamepass concept: Hatchery Manager**

- Adds a **Care All** action that applies the standard free care interaction to every eligible incubator at once.
- It saves repetitive taps; it does not instantly hatch eggs, guarantee rare results, improve paid odds, or grant exclusive high-power creatures.
- Non-owners can still care for each egg individually and progress at a satisfying pace.
- Check ownership on the server through Roblox's supported APIs; never trust a client flag.
- Explain the pass's effect and one-time nature clearly in the shop.

Other optional monetization may include known-price cosmetics such as incubator skins, creature auras, hatch animations, trails, hatchery themes, and display poses. Keep gameplay value earned through play. Do not use fake countdowns, deceptive button hierarchy, misleading odds, or pressure prompts. Respect platform age/location rules for any random paid items; prefer known-price offers.

### 8. Visual direction and saved references

Create an original, bright, toy-like Roblox style with clean silhouettes, readable colors, and strong visual hierarchy. Use the vault's saved screenshots as references for broad design language:

- `UI References/`: colorful, high-contrast panels; chunky outlines; bright green action buttons; obvious close buttons; clear timer bars; readable price/benefit labels; compact rows and cards.
- `Model References/`: blocky treadmill stations, hatch-ready eggs, pet models with visible rarity/income labels, a fuse machine, and a sell stall.

Treat these as inspiration for readability and feature patterns only. Do not trace exact artwork or reproduce another game's UI one-to-one. Build UI with native Roblox GuiObjects and layout constraints, not a screenshot placed as the interface.

Use a small palette (two main hues plus accent colors), consistent corner/stroke treatment, reusable UI components, and accessible text sizes. Test at phone aspect ratios and with touch controls. Avoid covering the center of the screen during movement.

For assets:
- Use Roblox Parts/procedural models for blocky machines, fences, stalls, gates, and props.
- Use a generated MeshPart or Blender asset for a hero creature only if it materially improves the silhouette. Keep triangle counts and texture sizes appropriate, check collisions/rigging, and ensure consistent scale.
- If using Blender MCP, generate one asset at a time, inspect front/side/three-quarter renders, then export and import it into Studio. Do not execute unknown Blender scripts or overwrite source files without a checkpoint.
- Add simple idle/movement animations and modest VFX only after static models read clearly.

### 9. Technical architecture

Inspect existing architecture first. If this is a new place, prefer a clear structure such as:

- `ReplicatedStorage/Shared/Config` for balancing tables and shared type definitions.
- `ReplicatedStorage/Remotes` for explicit client/server requests and responses.
- `ServerScriptService/Services` for profile/data, training, expedition, inventory, hatchery, economy, purchases, and security validation.
- `ServerStorage/Assets` for templates that should not be client-authoritative.
- `StarterGui` for native, responsive UI components.
- `Workspace/Map` for hub, biome, gates, stations, and spawn points.

Use Profile/DataStore patterns supported by current Roblox docs; never save from a LocalScript. Handle throttling, retries, player disconnects, nil/default records, and schema versioning. Use server-side timestamps and idempotent purchase receipt handling. Keep RemoteEvents narrowly scoped and validate all parameters, distance, cooldown, ownership, and state transitions.

Make the experience performant on lower-end mobile devices: limit unanchored physics, avoid unnecessary per-frame loops, reuse models, keep effects bounded, and use streaming/LOD approaches if the map grows.

### 10. UI requirements

Build these views with shared components and clear state handling:

- **HUD:** currency, speed/training value, current egg when carrying, and a clear hatchery return marker.
- **Expedition prompt:** objective, route risk, and relevant control hint.
- **Incubation panel:** one row/card per egg, icon/name, progress bar, time remaining, individual care action, and Care All gamepass affordance for eligible owners/non-owners.
- **Hatch reveal:** creature name, rarity, short reveal, equip/display option, and skip/continue button.
- **Inventory/collection:** sorting/filtering, duplicate count, creature details, income/utility, lock/favorite affordance, and safe sell/release confirmation if that system exists.
- **Shop/upgrades:** known prices, exact effects, affordability state, and no misleading premium prompts.
- **Mobile controls:** large tap targets, no hover-only information, short text, and safe-zone-aware placement.

Use clear loading, empty, error, disabled, and success states. Do not let modal panels trap the player or hide a critical hazard.

### 11. Build and iteration sequence

Work in this order and report after each phase:

**Phase A — Inspect and plan**
- Inspect the place and references.
- Produce an implementation map, risks, and acceptance criteria.
- Do not edit until the intended Studio place is clear.

**Phase B — Graybox**
- Build the hub, one biome, basic treadmill, nests, guardian route, and extraction gate using simple anchored parts.
- Verify map scale, player path, sightlines, and mobile readability.

**Phase C — Core loop**
- Implement server-side training, egg pickup/carry, guardian capture/drop, extraction, inventory, incubation timestamps, hatch result, passive income, and one upgrade.
- Add tutorial prompts only for the current next action.

**Phase D — Persistence and security**
- Add safe profile initialization and saving, schema versioning, server validation, idempotent operations, and purchase receipt handling placeholders (no real sale products until approved).

**Phase E — UI and art**
- Build native responsive UI using saved references.
- Create/polish the starter creatures and machine models. Keep placeholders where art is not approved.

**Phase F — Playtest and tune**
- Play through the new-player path in Studio: spawn, train, enter biome, collect egg, return, incubate, hatch, earn, upgrade, repeat.
- Check touch controls, output/errors, edge cases (disconnect mid-run, double-click, full incubators, guardian catches during carry), economy exploits, and obvious confusion.
- Fix the issues found before expanding.

**Phase G — Expand carefully**
- Add a second biome with genuinely new hazards/routes, more egg/creature sets, more incubator slots, and collection goals only after the first loop is fun.
- Add Hatchery Manager only after measuring the free loop and confirming it is a convenience feature, not a fix for deliberately annoying interactions.

### 12. Acceptance criteria for the MVP

The MVP is ready for external playtesting when:

- A new player can identify the goal without reading a long tutorial.
- The first egg retrieval and hatch happen quickly and reliably.
- Carry slowdown and extraction risk are understandable and fair.
- Being caught does not destroy long-term progress.
- Incubation progress persists through reconnects without duplicate rewards.
- Server validation blocks obvious client spoofing of currency, movement gain, hatches, and inventory.
- All key UI is readable and operable on phone, desktop, and gamepad.
- The player can see a meaningful next goal at every point in the first session.
- There are no unresolved high-severity Studio errors or broken core transitions.
- No unapproved publishing, purchases, or external asset uploads have occurred.

### 13. First response and reporting format

Start by telling me:
1. Which Studio place/project you found and whether it has existing content.
2. What you will build first and what you will leave for later.
3. Any assumptions that affect core rules.

Then begin Phase A and continue autonomously. Ask a concise question only when a missing choice prevents safe progress. At each phase boundary, report:

- **Built:** objects, scripts, UI, or data changed.
- **Verified:** what you actually observed in Studio.
- **Open issues:** anything not verified or blocked.
- **Next:** the next bounded task.

Do not claim a playtest passed unless you actually ran it and observed the result. Do not call the game complete until all MVP acceptance criteria are met.

## END MASTER PROMPT

---

## How to use

1. Open the intended place in Roblox Studio.
2. Enable Studio MCP and connect Claude Code or another supported client.
3. Paste the master prompt above.
4. Let the agent inspect and plan first; verify it selected the right place before it edits.
5. Keep each phase reviewable and use version history/backups.

This prompt and the prior game/research notes are in the vault. Visual references are in `UI References/` and `Model References/`.

