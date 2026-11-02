---
title: "Blender RNA archive generation recipe"
tags: [blender-api, reproducibility]
license: GPL-3.0-or-later
---

# Blender RNA archive generation recipe

[Archive index](../INDEX.md) · [License and provenance](../LICENSE-AND-PROVENANCE.md)

These scripts are the source recipe used for this archive. They contain local paths for this machine and do not run automatically. Inspect and adapt paths before reuse. Do not run source files from the preserved upstream tree merely because they are present.

1. [blender-api-introspect.py](blender-api-introspect.py) ran with the installed Blender executable using `--background --factory-startup --disable-autoexec --python`. It reads RNA type metadata, writes JSON and invokes no scene-editing operator or file-save operation. Factory-startup is confined to this separate process; the user's live Blender is not connected.
2. [blender-api-acquire-source.py](blender-api-acquire-source.py) resolves the official 4.4.3 tag, checks it against the installed build prefix, fetches a textual source subset and verifies every Git blob hash. It retains licenses and attribution. No installer, model pack or external program is executed.
3. [blender-api-build.py](blender-api-build.py) consumes the saved JSON and source records. It writes a type page only when the type has its own property or function metadata. It adds links for inheritance, pointer/collection types and typed function parameters. It preserves missing descriptions and enum warnings. Its route categories are navigation aids rather than official namespaces.
4. [blender-api-audit.py](blender-api-audit.py) validates source/output hashes, member counts, metadata preservation, local paths, index reachability, uniqueness and notices. It does not run imported examples or behavior-test Blender scenes.

The initial extraction queried ordinary enum defaults for flag fields and emitted additional warnings. The retained final recipe correctly uses `default_flag` for flag enums. The final snapshot still has 29 unique unmapped-value warnings; these are preserved rather than hidden. Output pages label those values and the static-enum scope.

The renderer preserves the original metadata in [rna-snapshot.json](../Records/rna-snapshot.json). Source text is available under [Sources](../LICENSE-AND-PROVENANCE.md), with exact origin and hashes in [source-acquisition.json](../Records/source-acquisition.json). The source subset is not a complete Blender build checkout; the exact complete upstream tree is linked in the license guide.

All generated API notes are imported-unreviewed. Representative conversion review checks that selected descriptions and relationships survived conversion; it does not elevate every page to individually reviewed or tested status.
