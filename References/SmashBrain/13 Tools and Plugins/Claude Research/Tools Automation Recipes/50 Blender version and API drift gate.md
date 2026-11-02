---
title: "Blender version and API drift gate"
tags: [tools, blender, versions, compatibility, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Blender version and API drift gate

## Purpose
This PC runs **Blender 4.4**, but some of the documentation and tools Claude reaches for describe newer versions. The bundled Blender MCP API docs mention, for example, a `use_sequencer_scene` render parameter. Several extensions need Blender 5.0 to 5.2. Track C notes a Blender 5 API break for the Roblox plugin. This gate stops code written for the wrong version from failing silently.

## Mechanism
- `bpy.app.version` and `version_string` report the running version. Record them in every receipt.
- **Enums and property names change between versions.** The engine id `scene.render.engine` has had several values for EEVEE across releases, and the Blender MCP server warns that it under-reports. Its advice:
  - read the current value;
  - assign a new one inside `try/except TypeError`, whose message lists the valid values;
  - read enum identifiers from `bl_rna`.
- **Extension manifests** declare `blender_version_min`. The extensions platform index lists it for every add-on.

## Recipe: version-safe helpers
```python
import bpy
def require_version(min_v=(4, 4, 0)):
    assert bpy.app.version >= min_v, f"needs Blender {min_v}, running {bpy.app.version_string}"

def enum_ids(rna_struct, prop):
    return [i.identifier for i in rna_struct.bl_rna.properties[prop].enum_items]

def set_engine(preferred=("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE", "BLENDER_WORKBENCH")):
    sc = bpy.context.scene
    for e in preferred:
        try:
            sc.render.engine = e
            return e
        except TypeError:
            continue
    raise RuntimeError("no preferred engine available")

def has_param(op, name):  # e.g. has_param(bpy.ops.render.render, "use_sequencer_scene")
    return name in op.get_rna_type().properties.keys()
```

## Gate checklist before running any script
1. Print `bpy.app.version_string` first, and stop if it isn't what the script was written for.
2. Fetch API facts **for that version**:
   - the Blender MCP `get_python_api_docs` and `search_api_docs` tools (check which version they describe);
   - or the versioned online docs, e.g. `docs.blender.org/api/4.4/`.
3. Check optional parameters with `has_param` before passing them.
4. Check that an extension's `blender_version_min` is at or below the installed version before proposing it ([61](61%20Blender%20extensions%20candidates%20with%20version%20gates.md)).

## Applying it to SMASH
- **The toolkit README records tests in 4.4.3.** Keep 4.4 as the pinned version for all Skins327 and toolkit scripts until a deliberate, owner-approved upgrade, which needs regression runs (`tests/run_regression.py`).
- **Before any Blender 5 upgrade, check:**
  - the Roblox Blender plugin compatibility (track C note 45);
  - the kit's shader-node usage (the Mix node data types);
  - FBX export parameters.

## Failure checklist
- Copying an example from 5.x docs into a 4.4 run.
- Hard-coded engine ids.
- Recommending extensions that need a newer Blender.
- Not recording the version, so a later regression can't be explained.
- An upgrade that breaks the E-core affinity launcher ([43](43%20Blender%20headless%20invocation%20recipe.md)).

## Sources
- Bundled Blender MCP API docs (`bpy.ops.render.rst` shows `render(..., use_sequencer_scene=False, ...)`), read 2026-10-25.
- Blender MCP server instructions (this session): `scene.render.engine` under-reports, assign inside try/except TypeError, read enums from `bl_rna`.
- [Blender extensions index](https://extensions.blender.org/api/v1/extensions/): `blender_version_min` per add-on, fetched 2026-10-25.
- SmashProductionToolkit README (`Blender/SmashProductionToolkit/README.md`): tested in 4.4.3.
- [Track C note 45](../Tools%20Plugins%20Integrations/45%20Roblox%20Blender%20plugin%20and%20community%20R6%20rigs%20-%20and%20the%20Blender%205%20API%20break.md).

## Evidence limits
It wasn't established which exact Blender version the bundled docs describe. `use_sequencer_scene` points to 5.x, but this wasn't confirmed. `get_rna_type()` on operators is general knowledge, not re-verified.

## Next exercise
In the next headless run, print the version and `enum_ids(bpy.types.RenderSettings, "engine")`. Record the 4.4 engine ids here.

Related: [Track P index](INDEX.md) · [43 headless](43%20Blender%20headless%20invocation%20recipe.md) · [61 extensions](61%20Blender%20extensions%20candidates%20with%20version%20gates.md) · [C03 Blender MCP](../Tools%20Plugins%20Integrations/03%20Blender%20MCP%20pinning,%20telemetry%20and%20the%20official%20Blender%20Lab%20server.md)
