---
title: "Rojo syncback - pull a saved place into files for diffing"
tags: [tools, rojo, syncback, snapshot, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Rojo syncback: pull a saved place into files for diffing

## Purpose
Get a complete, current, file-per-script snapshot of SMASH from a place file the owner saved. It needs no running HTTP servers and no Studio session, and it gives:
- fresh anchors for installers;
- grep and diff across versions;
- offline audits ([30](30%20Offline%20script%20limits%20audit.md)).

## Mechanism
`rojo syncback [PROJECT] --input <file.rbxl|rbxlx>` reads a Roblox file and writes the instances the project file covers into the project's folders, using Rojo's file conventions. Options:
- `--dry-run` writes nothing;
- `--non-interactive` skips prompts;
- normal output goes to stderr, so scripts can parse stdout.

The project file's `syncbackRules` controls the rest:
- `ignoreTrees`: paths in the Roblox file to skip;
- `ignorePaths`: filesystem globs, with gitignore-style negation since 7.7.0;
- `ignoreProperties`: per class, for example `{"BasePart": ["Color"]}`;
- `syncCurrentCamera`: default false;
- `syncUnscriptable`: default true.

## Tested recipe (2026-10-25, scratch lab)
1. Build a fixture place: `rojo build default.project.json -o lab.rbxl`.
2. Make an empty target project with the same `default.project.json` and empty `src/server` and `src/shared`.
3. Run `rojo syncback back/default.project.json --input proj/lab.rbxl --non-interactive`.

Output: "Beginning syncback... Writing to the file system... Finished syncback", exit 0. It created `src/server/Main.server.luau` and `src/shared/Combo.luau`.

## Recipe for SMASH (proposal)
1. **The owner** saves a copy: File > Save to File As > `C:\work\smash_YYYYMMDD.rbxl`. This is an owner action. Claude never saves the place.
2. Claude writes a snapshot project mapping only the script containers:
   ```json
   {
     "name": "smash-snapshot",
     "tree": {
       "$className": "DataModel",
       "ServerScriptService": { "$path": "snap/ServerScriptService" },
       "ReplicatedStorage": { "$path": "snap/ReplicatedStorage" },
       "StarterPlayer": { "$path": "snap/StarterPlayer" },
       "StarterGui": { "$path": "snap/StarterGui" },
       "ServerStorage": { "$path": "snap/ServerStorage" }
     },
     "syncbackRules": {
       "ignoreTrees": ["ServerStorage/UltimateBackups"],
       "syncUnscriptable": false
     }
   }
   ```
3. `rojo syncback smash-snapshot.project.json --input C:\work\smash_YYYYMMDD.rbxl --dry-run` first, then without `--dry-run`.
4. Commit or copy the folder as a dated snapshot. Diff against the previous one (`git diff --no-index snapA snapB`).
5. Use it as the builder's `SNAP` ([18](18%20Generating%20installers%20from%20Python%20build%20scripts.md)) and for the limits audit.

## Applying it to SMASH
- This replaces the error-prone parts of the :8195 receiver export for full snapshots. The receiver is still useful for a quick live read of a few scripts.
- `ignoreTrees` skips backups, so the snapshot shows live code only.
- The snapshot is **read-only evidence**. Never `rojo serve` it back into the live place.

## Failure checklist
- Syncing back into a folder that holds hand-written files. Syncback rewrites what it covers, so use a fresh folder.
- Including model-heavy services (Workspace) and producing gigabytes of `.rbxm`.
- A place copy older than the live game. Always date snapshots.
- Name collisions: Studio allows siblings with the same name, files don't. Watch Rojo's warnings; 7.7.0 matches same-named instances by properties.
- Scripts inside packages, or with unusual classes, may need care.

## Sources
- `rojo syncback --help` (local 7.7.1, read 2026-10-25).
- [Rojo CHANGELOG 7.7.0-rc.1 and 7.7.0](https://github.com/rojo-rbx/rojo/blob/master/CHANGELOG.md): command introduction, syncbackRules fields, negation in ignore paths.
- Local test run in the scratch lab (fixture of 2 scripts).

## Evidence limits
Tested only on a 2-script fixture. Speed and memory use on a 20 GB-class place, and fidelity on 1100+ scripts with unusual names, are unknown.

## Next exercise
When the owner next saves a copy, run the dry run on it. Record the time, the number of files, and any warnings about collisions.

Related: [Track P index](INDEX.md) · [23 Rojo](23%20Rojo%20build%20and%20serve%20for%20a%20partially%20managed%20SMASH.md) · [21 local server](21%20Local%20file%20server%20bridge%20recipe.md) · [30 limits audit](30%20Offline%20script%20limits%20audit.md)
