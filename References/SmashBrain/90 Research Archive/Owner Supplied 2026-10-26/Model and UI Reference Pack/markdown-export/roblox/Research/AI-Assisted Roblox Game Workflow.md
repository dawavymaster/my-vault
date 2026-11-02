> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: New WinRAR ZIP archive.zip.

# AI-Assisted Roblox Game Workflow

Research and workflow notes saved October 20, 2026. Goal: build a Roblox experience with AI doing most scripting, blockout, model generation, UI scaffolding, and iteration, while the creator directs the design and reviews the result.

## What “fully made by AI” usually means in practice

AI can generate scripts, arrange objects, create procedural models/meshes, draft UI, and iterate in Studio. A person still defines the target, supplies references, chooses outputs, tests the experience, and fixes quality problems. A one-prompt result may be a playable prototype, but a coherent release normally comes from repeated plan → build → playtest → revise cycles.

## Tools and options

### Easiest: Roblox Studio Assistant

The built-in Assistant can answer development questions, create/edit objects and scripts in the DataModel, insert Creator Store assets, generate materials, and generate 3D meshes/procedural models. It can act on the open place directly.

### Direct AI control: Roblox Studio MCP

Roblox Studio has a built-in MCP server. Roblox documents connecting it to clients including Codex and Claude Code. A connected AI client can explore the open DataModel, read/write scripts, run Luau, and test the game in play mode. In this Codex task, Roblox Studio MCP tools are available, so work can be done against the connected Studio session when requested.

### Model generation

Studio tools can generate procedural models from primitive parts for adjustable, Roblox-like builds; AI mesh generation can create more detailed textured objects. Roblox's documented GenerationService supports prompt-conditioned 3D generation and allows triangle limits. For a consistent blocky style, use simple procedural parts for machines, stalls, and props, then reserve mesh generation for standout creatures or themed objects. Keep generated meshes optimized and check collision/rig needs.

## Suggested workflow for this project

1. **Write a compact design spec.** One sentence, core loop, first-session goal, progression ladder, and a small prototype scope. Use the accumulated UI and model references in `UI References/` and `Model References/` as visual inputs.
2. **Ask AI for a build plan before implementation.** Break it into discrete, reviewable pieces: world blockout, player stats, treadmill training, egg/relic pickup, hatch/earn, upgrade gates, inventory UI, saving, and monetization.
3. **Build a playable vertical slice in Studio.** Start with one training station, one egg/pet or relic, one upgrade, one safe route, and one return-to-base reward. Use placeholder geometry and primitive scripts first.
4. **Generate art in batches.** Use procedural models for repeatable stations and environmental props. Use AI meshes or a modeling tool for hero pets, then import and inspect scale, texture, collisions, and performance. Keep one style guide prompt so models share proportions and palette.
5. **Build UI with native Roblox GuiObjects.** Treat saved screenshots as references for hierarchy and color, not pixel-perfect images. Make the shop, inventory, prompts, and HUD readable on touch, gamepad, and keyboard.
6. **Playtest each mechanic immediately.** Use Studio play mode and the AI bridge to inspect errors, test the user flow, adjust speeds/rewards, and check the model in scene. Human playtesters are still useful for whether it feels fun and understandable.
7. **Add persistent data and server validation carefully.** Player currency, purchases, pet ownership, theft, and rewards should be server-validated and saved reliably; AI-generated code should be reviewed for exploit paths.
8. **Tune from actual funnels.** Track whether new players hatch their first pet, buy an upgrade, reach the next zone, return on D1/D7, and where they stop. Use those drop-offs to adjust early goals and difficulty.
9. **Polish and publish only after review.** Check mobile controls, performance, errors, economy exploits, icon/thumbnail clarity, and policy compliance.

## Prompting pattern

Give the AI one bounded task at a time, with the hierarchy/path, expected behavior, constraints, and how to verify it. Example:

> In the connected Roblox Studio place, create a blocky low-poly treadmill model in Workspace.TrainingArea. Use anchored Parts only, name the model Treadmill_Basic, add a floating +2/step BillboardGui, and do not add gameplay scripts yet. Keep the footprint within 10x6 studs. Then report the instances created.

Then request a separate behavior task, such as a server-validated training interaction with a cooldown and stat increment. Avoid asking for the entire game in one prompt; smaller tasks are easier to inspect and repair.

## Suggested first prototype for our current concept

Use one plot and the references already collected: the basic treadmill (`Model References/Training Treadmill.md`), a hatch-ready egg, one pet with a visible $/s label, a sell stall, and a simple upgrade/fusion interaction. First prove the loop:

**train → reach a route gate → retrieve an egg → hatch a pet → earn money → upgrade → repeat.**

Keep all paid products out of this first fun test. Once the free loop is enjoyable and data is safe, add optional cosmetics, convenience, and clearly priced products.

## Official sources

- [Roblox Assistant for Studio](https://create.roblox.com/docs/assistant/guide) — direct content and DataModel editing, scripting, material and 3D generation.
- [Roblox AI accelerated workflows](https://create.roblox.com/docs/ai/accelerated-workflows) — current AI tooling overview.
- [Roblox Studio MCP setup](https://create.roblox.com/docs/studio/mcp) — connect Studio to supported AI clients such as Codex and Claude Code.
- [Roblox model generation](https://create.roblox.com/docs/parts/model-generation) — prompt-conditioned 3D generation.
- [Roblox prompt guide for Assistant](https://create.roblox.com/docs/assistant/prompt-engineering) — prompting examples and iteration guidance.
- [Roblox retention analytics](https://create.roblox.com/docs/production/analytics/retention) — measure early retention and progression goals.

*Tool availability and APIs can change. Use the latest Creator Hub documentation and verify generated content in Studio before publishing.*

## Recommended Claude Opus 5.5 + Astra Workflow

Assumption: “Astra” means GPT-6 Astra in Codex. If it is a different tool/model, use the same division of work: one builder, one independent reviewer.

### Split the roles

- **Claude Opus 5.5 / Claude Code: lead implementer.** Give it the Roblox Studio MCP connection. Ask it to inspect the open place, implement one bounded feature, and report changed instances/scripts plus how it playtested. Opus 5.5 is positioned by Anthropic for capable long-running agents and coding work.
- **GPT-6 Astra / Codex: design reviewer and QA partner.** Use it to pressure-test the game loop, review the implementation plan, inspect screenshots and Studio logs, look for exploit/economy edge cases, and write the next concise task. It can also make changes through Studio MCP, but avoid both models editing the same live place simultaneously. If Astra implements, make it a separate sequential task or work on a separate copy/branch.
- **Blender MCP: asset specialist, only when useful.** Use Blender for hero creatures or polished props whose silhouette/materials need custom art. For simple blocky treadmills, stalls, fences, and machines, Roblox Parts or procedural models are faster and easier to tune. Export approved Blender assets and import into Studio; maintain a consistent low-poly/studded style.

### A practical sequence

1. Have Opus draft a one-page GDD and a vertical-slice plan. Ask Astra to critique scope, unclear rules, and what might make the first session fun. Resolve the feedback before building.
2. In Roblox Studio, enable the built-in Studio MCP server and connect Claude Code through Studio's documented Quick connect flow. Confirm the client is connected before letting it edit.
3. Ask Opus to inspect the open place and create only the first blockout: one plot, basic treadmill, one route gate, one egg/pet pickup, and a return point. Use the saved vault references as visual input.
4. Build the gameplay loop in separate tasks: training, expedition, pickup/drop logic, hatch/income, upgrades, save data, then UI. Keep rewards and theft server-validated.
5. Use Roblox procedural models for repeatable environment pieces. Use Blender MCP on one hero pet at a time, then render front/side/three-quarter previews and approve before import. Use a shared palette and size guide for consistency.
6. After each feature, have Opus run a short Studio playtest and fix console errors. Have Astra review the results from screenshots, logs, and explicit acceptance criteria. Change one system at a time.
7. Before extending content, test the loop with real players. Use Creator Hub retention and funnel analytics to see whether new players train, complete an expedition, hatch a pet, and return.

### Example task prompt for Claude Code

> Connect to the currently open Roblox Studio place and inspect its hierarchy first. Implement only the basic treadmill interaction in the TrainingArea: server-validated interaction, one-second cooldown, +2 Speed per valid use, clear floating +2/step label, mobile-friendly prompt, and no monetization. Do not alter other systems. After implementation, run a Studio playtest, report changed instances/scripts, console errors, and any behavior you could not verify.

### Example independent review prompt for Astra

> Review this vertical-slice spec and the attached Studio screenshot/logs. Do not edit the live place. Identify the three highest-risk gameplay or exploit issues, any confusing first-session step, and one scope reduction. Return actionable findings only.

### Cautions

- Don’t ask either model to “finish the whole game” in one giant prompt. Large tasks hide missing systems and make it hard to know what broke.
- Don’t run two editors against the same live Studio session at once; they can overwrite or misread each other’s changes.
- Back up or use a versioned copy before live code/model edits.
- Blender MCP can execute model-generated code inside Blender. Follow the official tool's security guidance, keep backups, and connect only clients/tools you trust.

### Current official docs

- [Anthropic: Claude Opus 5.5](https://www.anthropic.com/claude/opus) — current model overview and availability.
- [Roblox: Studio MCP](https://create.roblox.com/docs/studio/mcp) — connect Claude Code and other supported clients to an open Studio session.
- [Roblox: AI accelerated workflows](https://create.roblox.com/docs/ai/accelerated-workflows) — Studio Assistant, MCP, generation, and playtesting workflow.
- [Roblox: Assistant](https://create.roblox.com/docs/assistant/guide) — directly edit game objects/scripts and generate content.
- [Roblox: model generation](https://create.roblox.com/docs/parts/model-generation) — prompt-driven meshes and functional multi-part models.
- [Blender Lab: MCP Server](https://www.blender.org/lab/mcp-server/) — Blender integration, setup, and its security warning.
