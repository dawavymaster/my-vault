---

title: Workflows

tags: [workflow, index]

date: 2026-10-10

---

# Workflows



- **Models**: built in headless Blender, exported as FBX, imported with Studio's 3D importer, then resized with Blender's true sizes.

- **Flat art, textures, ad screens**: Figma (PIL as a fallback), always checked against the moderation rules.

- **Big jobs**: split across parallel helper agents, each in its own folder; Claude installs and tests in Studio.

- **Testing cutscenes**: `ServerStorage.QAUlt188` plays any ultimate start to finish in Studio and reports errors.



## Notes

- [Required tools per job](Required%20tools%20per%20job.md): maps = Blender + Figma, animation = Blender + Injustice references, UI = Figma

- [Blender pipeline](../../05%20Models%20and%20Materials/Production%20Guides/Blender%20pipeline.md): headless commands, axes, naming, tri limits, FBX export, tools

- [Importing into Studio](../../13%20Tools%20and%20Plugins/Production%20Guides/Importing%20into%20Studio.md): 100x scale and 180° yaw, truth.json, merging, blank import window, SurfaceAppearance

- [Figma textures and moderation](../../11%20UI%20and%20UX/Production%20Guides/Figma%20textures%20and%20moderation.md): flat art and the text rules after the ToS warning

- [Helper agents](Helper%20agents.md): splitting big jobs and installing their output

- [Testing](../../10%20Optimization%20and%20QA/Production%20Guides/Testing.md): QAUlt188 harness, playtests, MCP limits in play mode

- [Local file servers](../../13%20Tools%20and%20Plugins/Production%20Guides/Local%20file%20servers.md): ports 8193/8194 (PC to Studio) and 8195 (Studio to PC)

- [Backups and naming](Backups%20and%20naming.md): `UltimateBackups/<Name>_preNNN`

- [Version numbering](Version%20numbering.md): the 1xx suffixes



Related: [Rules for Claude](../../99%20Vault%20Administration/Rules/INDEX.md), [History](../../99%20Vault%20Administration/History/INDEX.md)



- [Cinematic master prompt](../../01%20Cutscenes/Production%20Guides/Cinematic%20master%20prompt.md): complete Claude direction prompt for camera work, choreography, effects, integration and review; notes do not authorize live edits.

- [Animation quality workflow](../../02%20R6%20Animation/Production%20Guides/Animation%20quality%20workflow.md): complete owner instructions, efficient gameplay QA and notes-only clarification.



- [Spider-Man cutscene prompt](../../01%20Cutscenes/Production%20Guides/Spider-Man%20cutscene%20prompt.md): detailed 32-second Web of Manhattan production brief with camera/choreography, a dressed service court, Figma textures, Blender animation, VFX sourcing and subagent review. Writing only until implementation is requested.



- [VFX deep dive](../../03%20VFX/Production%20Guides/VFX%20deep%20dive.md): detailed non-mesh, hybrid, VFXForge and production research, with source/version distinctions.

- [Animation deep dive](../../02%20R6%20Animation/Production%20Guides/Animation%20deep%20dive.md): detailed Blender and Roblox animation craft, integration and gameplay QA studies; notes only.



## Quality Expansion — 2026-10-14



- [Production curricula](../../90%20Research%20Archive/Campaigns/Quality%20Expansion/INDEX.md): animation principles, Blender, cutscene directing, VFX/modeling, gameplay quality, UI/Figma and tools.

- [Using the knowledge base](../Quality%20Expansion/Workflows/Using%20this%20knowledge%20base.md): focused retrieval, evidence boundaries and efficient subagent collaboration.

## Arena fighter research archive — 2026-10-14

- [Deep Archive studies](../../90%20Research%20Archive/Campaigns/Deep%20Archive/Studies/INDEX.md): advanced animation, VFX, Blender modeling, arena layout, combat design and UI production.
- [Using this archive with Claude](../../90%20Research%20Archive/Campaigns/Deep%20Archive/How%20to%20use%20this%20archive.md): efficient retrieval, source boundaries and proposed versus tested work.
- [Plugin packages](../../90%20Research%20Archive/Campaigns/Deep%20Archive/Tools/Plugins%20and%20tools.md): downloaded files and remaining access/compatibility limits.

<!-- development:library -->
## Full development library and specialist team

[364 new production studies across 20 disciplines](../Knowledge/Development/INDEX.md) · [20 specialists plus coordinator and reviewer](../Agents/INDEX.md) · [Expansion and validation report](../Knowledge/Development/Expansion%20report.md)
<!-- /development:library -->

<!-- r6-reference-first-20261017 -->
- [Mandatory reference-first creation and visual acceptance](Reference-first%20creation%20and%20visual%20acceptance.md): actual footage/image inspection, R6 support, non-mesh selection and evidence before approval.
- [Focused R6 animation and non-mesh curriculum](../../90%20Research%20Archive/Campaigns/R6%20Animation%20and%20Non-mesh%20VFX%202026-10-17/INDEX.md): research, production prompts and sampled creator showcases.
<!-- /r6-reference-first-20261017 -->

<!-- compliance-checklist-20261017 -->
- [VFX and animation compliance checklist](VFX%20and%20animation%20compliance%20checklist.md) (sources: [Compliance](Compliance/INDEX.md)): one authoritative pass/fail list (190 merged rules: owner hard rules, ANIM, TIMING, CAMERA, VFX, LIGHT, CLEANUP, PROCESS), 43 of them checkable from baked cutscene data, plus hero summaries and superseded rules.
<!-- /compliance-checklist-20261017 -->

<!-- studio-capability-20261017 -->
[Studio playbook](../Studio%20Playbook/INDEX.md) provides task routing, efficient retrieval and development acceptance across design, engineering, physics, content and live operations.
<!-- /studio-capability-20261017 -->

<!-- eclipse-forge-20261017 -->
[Eclipse Animator and VFX Forge training](../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md): owner-selected workflows, R6/contact/curve diagnosis, camera/export contracts, current Forge compatibility, tutorial study and twelve unrun proficiency exercises.
<!-- /eclipse-forge-20261017 -->

<!-- vault-reorg-20261025 -->
## Hero director prompts (2026-10-20)

Full director briefs that the later makeovers and cutscenes copy: [Gojo makeover](../../01%20Cutscenes/Production%20Guides/Gojo%20makeover%20-%20director%20prompt.md) · [Sukuna ultimate](../../01%20Cutscenes/Production%20Guides/Sukuna%20ultimate%20-%20director%20prompt.md) · [Spider-Man makeover (316)](../../01%20Cutscenes/Production%20Guides/Spider-Man%20makeover%20-%20director%20prompt.md).

Start-of-session entry point: [00 START HERE](../../00%20START%20HERE.md) · binding rules in one page: [Rules at a glance](../../99%20Vault%20Administration/Rules/Rules%20at%20a%20glance.md).
<!-- /vault-reorg-20261025 -->
