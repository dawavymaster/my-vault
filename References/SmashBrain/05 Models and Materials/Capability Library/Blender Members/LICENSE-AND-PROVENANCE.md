---
title: "Blender member references — license and provenance"
tags: ["blender-api","symbol-reference","imported-metadata"]
date: "2026-10-17"
status: "reference-metadata"
implementation: false
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
evidence: "imported-rna-metadata-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# License and provenance

Related: [Archive index](INDEX.md)

These cards reorganize the existing installed Blender RNA metadata archive. Attribution remains **Blender Authors and the upstream contributors**. This conversion and its generator are GPL-3.0-or-later; original source files retain their individual SPDX and copyright notices. This is not an official Blender publication, a newly tested implementation, or material licensed under the Blender Manual's Creative Commons terms.

The installed extraction reports version **4.4.3**, build **802179c51ccc**; the previously acquired corresponding source is pinned to **802179c51ccc68b776e7a2fad23503b961577013**. [The prior license/provenance analysis](../../Motion%20Atlas/Blender%20Python%20API%20Reference/LICENSE-AND-PROVENANCE.md) records the individual GPL-2.0-or-later RNA/source notices, overall Blender README, retained source subset and acquisition procedure. That preserved source subset and its notices have not been changed.

## License and corresponding materials

- [GNU GPL version 3](Licenses/GPL3-license.txt)
- [GNU GPL version 2](Licenses/GPL-license.txt)
- [Upstream authors](Licenses/AUTHORS)
- [Upstream COPYING](Licenses/COPYING)
- [Upstream README](Licenses/README.md.txt)
- [Existing preserved source and acquisition manifest](../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/source-acquisition.json)
- [Existing complete RNA snapshot](../../Motion%20Atlas/Blender%20Python%20API%20Reference/Records/rna-snapshot.json)
- [New conversion recipe](Records/blender-members-build.py)
- [Exact original extraction and source-acquisition recipe](../../Motion%20Atlas/Blender%20Python%20API%20Reference/Recipe/README.md)

[Complete pinned upstream revision](https://github.com/blender/blender/tree/802179c51ccc68b776e7a2fad23503b961577013). Preserve these linked materials and notices if redistributing the cards; this folder deliberately reuses the already preserved source instead of claiming its linked subset is a complete buildable Blender distribution.

## Changes made

One independently addressable Markdown card was generated per eligible own-property or own-function record. The renderer preserves the description, available metadata, static enum entries and parameters; it adds kind-qualified identity, source hashes, scope labels and actual type relationships. It omits unavailable values instead of inventing them. Sparse descriptions are excluded by a recorded deterministic rule. Formatting escapes Markdown/HTML metacharacters without rewriting source meaning. The exact data remains in the prior snapshot, with each selected record identified and hashed in the new manifest.

The type-declaration links are explicitly type-level locations. Missing matches use the pinned repository and snapshot; no exact member location is guessed. The published API website was not newly read or verified by this expansion. No new introspection process, Blender operation, live scene edit, asset import or game change occurred.
