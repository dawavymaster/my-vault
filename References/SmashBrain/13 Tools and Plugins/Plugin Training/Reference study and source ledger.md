---
title: "Reference study and source ledger"
tags: [plugins, eclipse, vfx-forge, production]
date: 2026-10-17
status: researched-guidance
implementation: false
---

# Reference study and source ledger

Related: [Plugin training](INDEX.md) · [Studio playbook](../../14%20Studio%20Production/Studio%20Playbook/INDEX.md)


## Official Eclipse tutorial

[Eclipse — Official Tutorial, just7](https://www.youtube.com/watch?v=kBKwmw2hcSk), published October 14, 2026; duration 13:11. Its description identifies Seven and riftkuro and links the matching plugin and companion repositories. [Local reference video](Media/Eclipse%20Official%20Tutorial.mp4).

Review mode: metadata and selected auto-caption excerpts read; **18 timestamped still frames inspected**. No continuous viewing, audio review or hands-on Eclipse operation is claimed. Auto-captions mistranscribe technical terms, so they are navigation aids.

| Tutorial location | Study target |
|---|---|
| 0:29–1:43 | Keys, graphs, parenting, IK/FK control |
| 2:53–3:01 | Separate project save and animation export |
| 3:06–4:07 | Camera controls |
| 4:16–5:29 | Paths, onion skin, parenting, layers, pivot |
| 8:51–9:28 | Event categories including VFX |
| 9:38–10:12 | Video companion |
| 10:12–11:42 | Blender rig import |

Sampled observations: a rigid block rig is paired with a purple per-part timeline; project saving and animation export appear as distinct controls; a separate layer panel is visible; the parenting example uses an arm and wand; the event dialog exposes VFX controls. These stills establish interface context, not solver quality or Forge interoperability. Verify current controls rather than blindly applying shortcuts from an earlier build.

![Samples 1](Media/contact-sheet-1.jpg)
![Samples 2](Media/contact-sheet-2.jpg)
![Samples 3](Media/contact-sheet-3.jpg)

## Other evidence

The [identity record](Plugin%20identity%20and%20version%20evidence.md) links primary listings. The [Blender exchange note](Blender%20exchange%20and%20source%20limits.md) cites pinned creator code. The [Forge authoring guide](Forge%20non-mesh%20authoring%20playbook.md) uses official creator documentation and existing research. The [runtime study](Forge%20installed-runtime%20compatibility.md) distinguishes current read-only place inspection from public source.

Two attempted Forge documentation paths, effects/trail and module/api, returned 404. This is a documentation gap, not proof those features are absent. Forge's local source contains a Trail branch. No public plugin editing API or Eclipse-to-Forge turnkey integration was established. [Machine evidence and hashes](Records/evidence.json) · [Source retrieval ledger](Records/sources.json).
