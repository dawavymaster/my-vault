---
title: "Scale variants without stretching contact logic"
tags: [development, art, animation-and-rigging]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Scale variants without stretching contact logic

FBX documentation describes exchange caveats including bone orientation and action association. It does not certify compatibility between arbitrary hero rigs. [Blender export context](https://docs.blender.org/manual/en/5.3/files/import_export/fbx_legacy.html).

SMASH's roster contains different body proportions, but sharing an action should be evaluated by contact logic rather than by whether it imports. A taller torso changes shoulder height; longer arms change reach; wider feet change the support footprint. Uniformly scaling a complete paired scene differs from scaling only one participant. Record those cases separately.

Begin with the approved source rig and a small set of supported variants. Compare foot placement, hand reach, head clearance and prop grip at important poses. Decide which differences can be tolerated, which need an authored offset and which require a distinct action. Do not hide a reach mismatch by changing hit distance or forcing the opponent into a new position without gameplay approval.

The failure case is a large hero whose fist passes through a receiver's head while the root spacing remains tuned for a smaller body. Another is a short hero whose feet hover because the root height was copied unchanged. A future validation should use an annotated pose sheet and the same camera scale for every variant. Check both neutral and extreme poses after export. Keep the rig version and costume attachments in the record, since bulky armor can create a collision-looking intersection even when the underlying skeleton matches. Compatibility is a tested list, not a universal label.

Related: [Discipline index](INDEX.md) · [Rest-pose axes as a rig compatibility contract](Rest-pose%20axes%20as%20a%20rig%20compatibility%20contract.md) · [Two-actor contact as a shared spatial solve](Two-actor%20contact%20as%20a%20shared%20spatial%20solve.md) · [A minimal animation round-trip witness scene](A%20minimal%20animation%20round-trip%20witness%20scene.md)

## Sources and evidence scope

- [Blender Manual - FBX Legacy](https://docs.blender.org/manual/en/5.3/files/import_export/fbx_legacy.html)
