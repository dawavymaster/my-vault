---
title: "Plugin identity and version evidence"
tags: [plugins, eclipse, vfx-forge, production]
date: 2026-10-17
status: researched-guidance
implementation: false
---

# Plugin identity and version evidence

Related: [Plugin training](INDEX.md) · [Studio playbook](../../14%20Studio%20Production/Studio%20Playbook/INDEX.md)


## Owner tool choice

On October 17, 2026 the owner selected **Eclipse Animator** and **VFX Forge** as the Studio plugins to use for animation and effects. These are the primary authoring routes for their respective tasks. This supersedes the earlier Blender-only animation requirement. Blender remains useful for models and deliberate animation interchange; Figma remains the flat-art/UI tool. Reference study, current R6 standards and visual acceptance still apply. Research does not authorize replacing approved locomotion or silently migrating runtime modules.

## Evidence register

| Component | Evidence obtained in this pass | What it does not establish |
|---|---|---|
| Eclipse Animator | Official asset 86116556258301, publisher riftkuro, description version v1.0966 | The version currently loaded in the owner's Studio |
| Eclipse Blender | Public companion source pinned to 7a55be9f5cd29d6279c1fd65e05ae5777ee18c41; metadata 1.5.15, Blender minimum 4.2 | Installation, enabled status or tested round trip |
| Eclipse Video | Creator's separate companion repository and tutorial link | Installation or a working local reference-preview connection |
| Forge editor package | Local forge-v2.4.0-rc1.rbxm, 1,309,462 bytes; hash retained in Records | That the filename is the active editor build |
| Forge Creator Store | Asset 133927382668067, publisher zilibobi; description labels 2.1.0 and says updates moved off Store | A reason to downgrade the local copy |
| Forge public runtime | Pinned f3faf4f42ce4e87d9748c3ac4763e2cc039a0512; package 2.4.0 | The game's copied module contract |
| SMASH runtime | Read ReplicatedStorage.EmitModule in place 123183928199368; 24,583 source bytes | Executed behavior or end-to-end plugin compatibility |

The Eclipse listing advertises graph editing, IK, layers, dynamic parenting, cameras, reference preview and animation/module export. Those features suggest useful tasks, not automatic professional results. The listing itself describes a new product with bugs. Three similarly named Eclipse websites encountered in search explicitly identify themselves as independent guides; they were not used as authoritative technical documentation. One was used only to discover the creator video, whose description independently links the official asset and creator repositories.

No Eclipse package was located in the narrow known local plugin/account-plugin paths examined. The owner reports it is installed. That limited filesystem result does not prove absence: Store caches, account context and active plugin state differ. Capture the current editor version when actually authoring, without changing unrelated Studio settings.

## Version discipline

Record the editor build, project format, export type and runtime source identity separately. A known UI button is not an API signature. A current GitHub type declaration is not proof that an older place module returns the same object. If two sources disagree, preserve the disagreement and run the smallest relevant compatibility exercise during an authorized implementation task. Never automatically install, update or downgrade a tool just to make a note appear current.

Sources: [Eclipse official asset](https://create.roblox.com/store/asset/86116556258301/Eclipse-Animator), [Roblox product record](https://economy.roblox.com/v2/assets/86116556258301/details), [Forge official asset](https://create.roblox.com/store/asset/133927382668067/VFX-Forge), [Eclipse companion](https://github.com/riftkuro/eclipse-blender), [Forge runtime](https://github.com/zilibobi/forge-vfx). See [evidence records](Records/evidence.json).
