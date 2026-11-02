> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-building-parts
source: "Google Drive folder 'aihivemind' (brain/building_parts), imported 2026-10-23, scrubbed"
---
# ProceduralModel Generators
Skills: [[skill_building_parts]] (+ [[skill_scripting_luau]], [[skill_studio_workflow]])
Source: `creator-docs/content/en-us/parts/procedural-models.md`
- `ProceduralModel` = Model whose children are rebuilt by a generator ModuleScript from `Size` + attributes (stairs by StepSize, table adds chairs as it widens).
- Works at edit time and runtime; plays with undo/redo, Team Create, draggers.
- Generator module returns table: `Attributes = {Name=default}` and `OnGenerate(params, targetContainer)`.
- `params.Size` (normalized scale 1), `params.Attributes`, `params:Pause()` to yield.
- Build content around origin into `targetContainer`; never touch the DataModel directly. Engine then PivotTo's, rescales, parents to `GeneratedFolder`.
- Changes mark model dirty; regen runs later that frame; new change mid-yield restarts it. Failure shows a placeholder.
- "Script Timeout" fix: call `params:Pause()` at loop starts (cheap).
- `Size` change = regenerate; `Scale` change = just ScaleTo.
- Store-inserted ones are Sandboxed (needs RunServerScript, CreateInstances, Basic); view via Workspace.SandboxedInstanceMode = Experimental.
- Limits: not inside Actors, can't be packages, Joint Surfaces welds lost on regen.
- HSP: fence runs, log piles, cabin shelves as parametric generators.
Related: [[i_models_primarypart_pivot]] · [[e_solid_modeling_csg]] · [[f_modular_kit_trim_sheets]] · [[f_core_scripting_patterns]]
