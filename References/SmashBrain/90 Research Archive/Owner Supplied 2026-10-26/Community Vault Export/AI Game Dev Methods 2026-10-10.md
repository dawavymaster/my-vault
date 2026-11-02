> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# AI Game Dev Methods (research 2026-10-10)

New methods and tools for making Roblox games with Claude and other AI. Only things we **don't already use** (checked against [[Claude Toolbox and Future Games]], AI Roblox Workflow (YouTube transcript) 2026-10-10, [[How Claude Works]]). Ranked by how much they help Swoozy Games, biggest win first.
Research only: nothing was downloaded, installed or run. Third-party claims are marked "(unverified)".

Owner tags: **[free]** = Claude can do it alone · **[owner: key]** = owner makes an API key (no money) · **[owner: click]** = owner approves/clicks in Creator Hub · **[owner: $]** = costs money.

---

## 1. Use the Studio MCP's newer built-in tools: playtest/explore subagents, skills, procedural models, materials [free]
- **What:** Studio's built-in MCP (docs updated 2026-10-08) now has a `subagent` tool (types `explore` = search code/game state, `playtest` = run gameplay scenarios and check the result), a `skill` tool (Roblox's own guides: debugging, device simulation, docs search), `generate_procedural_model` (code-controlled models with sliders like "shelf count"), `generate_material`, `character_navigation` / keyboard / mouse input, and one client can drive several Studios via `studio_id`. Roblox's April 2026 "Studio is going agentic" post calls the playtest agent a beta.
- **Who:** Roblox's own Assistant (Planning Mode + playtest agent); any Claude Code / Cursor / Codex user on the built-in MCP.
- **Cost/licence:** free, part of Studio.
- **How we'd adopt it:** add a "playtest subagent pass" step to `roblox-map-checker`, `roblox-ui-checker` and `swoozy-game-template` (e.g. "walk from spawn to the shop, buy the cheapest item, confirm coins drop") so a whole scenario runs inside Studio and only the result comes back - less Claude context and fewer round trips. Try `generate_procedural_model` for repeat props (fences, shelves, egg stands) instead of hand-built parts.
- **Safety:** Roblox warns MCP clients can read/change open places - keep only the official server connected; procedural/mesh output is Roblox-moderated and owned by the account.
- **Sources:** [Studio MCP docs](https://create.roblox.com/docs/studio/mcp) · [Roblox newsroom: Studio going agentic (2026-04-15)](https://about.roblox.com/newsroom/2026/04/roblox-studio-going-agentic) · [Creator Roadmap 2026 Spring Update](https://devforum.roblox.com/t/creator-roadmap-2026-spring-update/4625473)

## 2. Open Cloud Analytics Query API (beta) - read the dashboard numbers by API [owner: key]
- **What:** `POST apis.roblox.com/analytics-query-api/v1/universes/{id}/metrics` returns DAU, retention, monetization, economy events, funnels, custom events, **thumbnail** and ads metrics (up to ~4 years history; perf metrics 28 days). Limits: 30 queries/min, 3,000 polls/min.
- **Who:** found by a community dev (Kentiq1) in July 2026; official docs exist, rollout may vary by account.
- **Cost:** free.
- **How we'd adopt it:** the daily 10 AM analytics task stops screen-reading the Creator Dashboard in Chrome (breaks when the login times out) and pulls numbers with a small Python script into [[Analytics Log]]; our games already log `LogEconomyEvent` / `LogFunnelStepEvent`, so funnels/economy come straight out.
- **Owner:** create a key with only `universe-analytics` -> `universe.analytics:read` for each game; save it outside the vault like the others. Read-only, low risk.
- **Sources:** [Analytics guide](https://create.roblox.com/docs/cloud/guides/analytics) · [API reference](https://create.roblox.com/docs/cloud/reference/features/analytics) · [Metrics list](https://create.roblox.com/docs/cloud/guides/analytics/metrics) · [DevForum: tested write-up](https://devforum.roblox.com/t/open-cloud-analytics-query-api-is-live-beta-%E2%80%94-tested-documented-with-a-client/4753664)

## 3. Thumbnail personalization - Roblox's built-in thumbnail testing [owner: click]
- **What:** activate 2-5 Home-page thumbnails and press Start; Roblox shows each to random users, measures **qualified play-through rate**, and gives the winner more traffic while still exploring. Results table fills in after a few hours. (Not a classic A/B test with a declared winner; one blog claims a separate native A/B test - unverified.) No text at the bottom (player-count overlay covers it); no "50% off" style claims.
- **Who:** every top game; free on all experiences.
- **How we'd adopt it:** per game, Claude makes 4 variants (Studio `screen_capture` of a staged scene + Cloudflare FLUX background + Pillow compositing, 1920x1080, < 3 MB), owner approves, they go live together; Analytics Query API (#2) reads the thumbnail metrics weekly. Refresh with each big update.
- **Owner:** approve the images and the upload (it's public content).
- **Sources:** [Roblox thumbnails docs](https://create.roblox.com/docs/production/publishing/thumbnails) · [Rowatcher: thumbnail is a conversion ad](https://rowatcher.com/news/the-roblox-thumbnail-is-a-conversion-ad-stop-designing-it-like-art) (unverified claims)

## 4. Claude Code hooks - checks that run automatically [free, owner OKs the settings change]
- **What:** hooks are shell commands Claude Code runs on events (after a file edit, before a tool call, when Claude tries to stop). Skills = know-how, hooks = "must happen every time".
- **Who:** standard Claude Code practice in 2026; a "Claude Code Game Studios" setup runs 12 hooks on commit/asset change/session events (unverified).
- **Cost:** free.
- **How we'd adopt it:** (a) PostToolUse on `*.luau` edits -> run selene + `lune` tests for that game in `.tools\<Game>\local`, show failures to Claude immediately; (b) Stop hook that reminds/blocks "done" if no test ran this turn; (c) PreToolUse guard that refuses any publish-like Studio/Open Cloud call (enforces "publish only on the owner's word" in code, not memory); (d) SessionStart hook that prints [[Design Rules]] + [[Lessons Learned]] headings. Lives in `~/.claude/settings.json`.
- **Safety:** hooks run with full user rights - only our own scripts, no downloaded ones.
- **Sources:** [Claude Code hooks docs](https://docs.anthropic.com/en/docs/claude-code/hooks) · [Skills vs subagents vs hooks guide](https://chudi.dev/blog/claude-code-skills-vs-subagents) · [Claude Code crash course](https://colocodes.substack.com/p/claude-code-crash-course) · [Claude Code Game Studios](https://x-cmd.com/install/claude-code-game-studios)

## 5. ConfigService + Open Cloud Configs API - live balancing / live ops without republishing [owner: key]
- **What:** server scripts read values with `ConfigService:GetConfigAsync()` / `GetValue()`; changes go live in running servers instantly (`GetValueChangedSignal`). Open Cloud Configs API edits drafts, publishes and rolls back by script (`universe:write`). Up to 1,000 configs; string/number/bool/JSON. Same configs power **Experiments** (A/B tests of prices, onboarding, shop) - but those need ~1,000+ DAU and run 14-60 days.
- **Who:** live-ops teams; Roblox's official approach since 2026.
- **Cost:** free.
- **How we'd adopt it:** add a `Config` module to `swoozy-game-template` that wraps ConfigService with our current constant tables as defaults (safe if the service fails). Then event weekends (2x coins, limited egg), price tweaks and boss HP changes become a config publish instead of an owner republish. Experiments later, once a game passes ~1k DAU. Our games log economy/funnels but don't use ConfigService yet.
- **Owner:** key with `universe:write` (or keep Creator Hub edits manual - then no key needed).
- **Sources:** [Experience configs (Open Cloud)](https://create.roblox.com/docs/cloud/guides/configs) · [Configs in production](https://create.roblox.com/docs/production/configs) · [Experiments](https://create.roblox.com/docs/production/experiments)

## 6. Open Cloud Luau Execution - run our selftests on Roblox's servers without opening Studio [owner: key]
- **What:** send a Luau script + universe/place (optionally a specific place version); Roblox loads the place headlessly, runs it (max 5 min, 10 at once per place), returns output/logs. Roblox's reference repo `place-ci-cd-demo` (MIT, Python) pairs it with Rojo.
- **Who:** CI/CD setups, jest-roblox CI, the `rob` template repo.
- **Cost:** free.
- **How we'd adopt it:** run the 340/67/33-check suites against the latest saved version of a game while Studio stays closed - no crashes from too many agents (today's ~3-agent limit), several games tested in parallel. Studio stays for visuals/UI.
- **Owner:** key scope `universe.place.luau-execution-session:write` for each game. Pairs well with Team Create (already on the owner to-do list) so versions are always saved.
- **Safety:** script runs in the real place - read-only test scripts; never DataStore writes to live keys (use `_Studio` stores).
- **Sources:** [Luau Execution docs](https://create.roblox.com/docs/cloud/reference/features/luau-execution) · [Roblox/place-ci-cd-demo](https://github.com/Roblox/place-ci-cd-demo) · [dinoderek/rob (credential-free local checks)](https://github.com/dinoderek/rob)

## 7. Managed Pricing (price optimization + regional pricing) [owner: click]
- **What:** one opt-in in Creator Hub: Roblox tests prices for passes/dev products and lowers them per region (30-100% of base). Roblox reports +4% median earnings (price optimization) and +17-52% more payers in Mexico/Brazil/Philippines (regional) - Roblox's own numbers.
- **Cost:** free.
- **How we'd adopt it:** owner opts in Egg VS Egg (and older games) on the Managed Pricing tab; Claude keeps [[Robux Prices]] as the base and notes which items are excluded (e.g. gifting bundles if prices must match).
- **Sources:** [Managed pricing docs](https://create.roblox.com/docs/production/monetization/managed-pricing) · [Regional pricing launch](https://about.roblox.com/newsroom/2025/04/roblox-launches-regional-pricing-for-in-experience-items)

## 8. Better free image->3D: TRELLIS.2 (Microsoft, MIT) in our Kaggle pipeline [free]; paid fallback Tripo API [owner: $]
- **What:** TRELLIS.2-4B is MIT-licensed (code + weights, no territory limits) and much newer than TripoSR. Tripo API: about $1 per 100 credits, paid outputs carry commercial rights (free tier is CC BY - needs attribution). Meshy: credit-based, Pro ~$20/mo (unverified).
- **How we'd adopt it:** add TRELLIS.2 as a second model option in `roblox-3d-pipeline`'s Kaggle kernel and compare on the same mascot input. **Risk:** 4B model may not fit a 16 GB T4 - check VRAM needs on the model card before spending GPU hours. If quality still isn't hero-grade, a Tripo API key (owner, ~$10-20) is the cheapest upgrade.
- **Avoid:** Hunyuan3D 2.x - its licence excludes the EU, UK and South Korea, and Roblox games are played there.
- **Safety:** pull weights only from the official `microsoft/TRELLIS.2-4B` Hugging Face repo inside the Kaggle kernel (never on this PC); read the kernel code before pushing.
- **Sources:** [TRELLIS.2 model card](https://huggingface.co/microsoft/TRELLIS.2-4B/blob/main/README.md) · [Hunyuan3D 2.0 licence](https://huggingface.co/tencent/Hunyuan3D-2/blob/main/LICENSE) · [Tripo commercial-use blog](https://www.tripo3d.ai/blog/commercial-use-ai-3d-models) · [Meshy API pricing](https://docs.meshy.ai/api/pricing)

## 9. luau-lsp strict type check as a 4th local check [owner: OK to install, free]
- **What:** `luau-lsp analyze --definitions=roblox.d.luau` finds type bugs selene can't (nil Instances, wrong remote args). Open-source (MIT).
- **How we'd adopt it:** add to the `.tools\<Game>\local` check script next to selene/StyLua/Lune (scan the release first per the no-code-injection rule).
- **Sources:** [dinoderek/rob toolchain](https://github.com/dinoderek/rob) · [luau-lsp](https://github.com/JohnnyMorganz/luau-lsp)

## 10. GenerationService:GenerateModelAsync - players generate working models in-game [free]
- **What:** Cube 3D generates static or **functional** models (cars that drive, via schemas like "Car5") from text, in-experience, replicated to everyone, with bounding box + max-triangle options. `GenerateMeshAsync` is deprecated. Third-party: ~10 req/min per experience, 20-40 s each (unverified).
- **How we'd adopt it:** a game-idea hook, not a tool: e.g. "Build a ___ and race it" where players type what they want. Prototype only after checking rate limits and moderation in the official docs.
- **Sources:** [Model generation guide](https://create.roblox.com/docs/parts/model-generation) · [GenerateModelAsync reference](https://create.roblox.com/docs/reference/engine/classes/GenerationService/GenerateModelAsync)

## 11. Rewarded video ads (AdService) [owner: click, later]
- **What:** players opt in to a 6-30 s video for a reward you pick. Was 100K+ DAU only (Aug 2025); looser eligibility reported in 2026 (unverified). Roblox plans a drag-and-drop Studio plug-in + multi-reward rotation in Q4 2026. Third-party estimate $3-15 per 1K DAU/month (unverified).
- **How we'd adopt it:** template gets an "ad reward" slot next to the free-reward buttons (off by default); owner checks eligibility on the Creator Hub monetization page. Wiki page already exists: Rewarded Video Ads.
- **Sources:** [DevForum: more creators can use rewarded video](https://devforum.roblox.com/t/more-creators-can-now-use-rewarded-video-ads/3838678) · [MediaPost: expanded placements](https://www.mediapost.com/publications/article/417959/)

## 12. Text-to-speech for NPC/announcer lines (AudioTextToSpeech, GenerateSpeechAsset) [free, beta]
- **What:** real-time TTS (pitch/speed/voice) or saved speech assets reusable across our games. Throttle: 1 + 6 x CCU requests/min.
- **How we'd adopt it:** announcer lines for fights/boss spawns/tutorial ("Round 2!") saved as assets and added to [[Sound Kit]]. Paid SFX generators (ElevenLabs ~$6+/mo for commercial use) skipped: licence for shipped games unclear and Roblox audio upload limits apply.
- **Sources:** [DevForum TTS beta](https://devforum.roblox.com/t/beta-text-to-speech-api-from-text-to-voice-content-instantly/3792085) · [AudioTextToSpeech reference](https://create.roblox.com/docs/reference/engine/classes/AudioTextToSpeech)

## 13. Animation: Animation Capture (video -> keyframes) and Avatar Auto Setup [free]
- **What:** Studio's Animation Capture turns a recorded/uploaded video into keyframes; Auto Setup rigs a single mesh into an R15 avatar (`AvatarCreationService:AutoSetupAvatarAsync` exists). No official text-to-animation found; third-party "AI animation generators" (Krikey, Pixa) are unverified.
- **How we'd adopt it:** for pet/mascot meshes from `roblox-3d-pipeline`, try Auto Setup to rig them, then owner records a 5-second dance on a phone for Animation Capture (emotes, victory poses). Keeps our "poses as data -> Blender" route for simple loops.
- **Sources:** [Avatar Setup](https://create.roblox.com/docs/avatar-setup) · [Auto Setup requirements](https://create.roblox.com/docs/avatar-setup/auto-setup-requirements)

## Looked at and skipped
- **Community Roblox MCP servers** (weppy-roblox-mcp, robloxstudio-mcp - archiving June 2026, MCPBridge, Ropilot paid): the official built-in MCP already covers this; extra servers need HTTP requests on or a plug-in = more code-injection surface. [weppy](https://mcpservers.org/servers/hope1026/weppy-roblox-mcp) · [robloxstudio-mcp](https://glama.ai/mcp/servers/@boshyxd/robloxstudio-mcp/blob/df5439190b096cbb3066f2bc4687387382ff1677/README.md)
- **Community Roblox skill packs** (nonlooped/roblox-suite: 16 skills incl. open-cloud, vfx, audio, animation): overlap our roblox-dev plugin; could be read for ideas, never installed blind. [skills.sh listing](https://www.skills.sh/nonlooped/roblox-suite)
- **Roblox Assistant Planning Mode**: same idea as our plan -> approve -> build flow with Claude; nothing to add.
- **Community blender-mcp (ahujasid)** with Hyper3D Rodin / Sketchfab / Hunyuan3D: we already run Blender's MCP; Sketchfab model licences vary per model; Hunyuan licence problem above.
- **Jest-Lua / jest-roblox**: needs Studio or Open Cloud anyway; our Lune tests + #6 cover it.

---

## Do next (top 5)
1. ~~**Wire the Studio MCP playtest/explore subagents and `generate_procedural_model` into our skills** (#1).~~ DONE 2026-10-10 (see [[Claude Technical Notes]] "Studio MCP extra tools"; no `playtest` subagent in this build yet).
2. ~~**Claude Code hooks for local checks + a no-publish guard** (#4).~~ DONE 2026-10-10. Free. *Owner: OK the `settings.json` change.*
3. **Analytics Query API for the daily check** (#2). Free. *Owner: create a read-only `universe.analytics:read` key per game.*
4. **Thumbnail personalization on Egg VS Egg with 4 Claude-made thumbnails** (#3). Free. *Owner: approve images + upload.*
5. **ConfigService live-config module in the template, Egg VS Egg first** (#5). Free. *Owner: optional `universe:write` key; plus one-click Managed Pricing opt-in (#7) while in Creator Hub.*
No item needs money. Only paid option: Tripo API (#8) if TRELLIS.2 isn't good enough.
