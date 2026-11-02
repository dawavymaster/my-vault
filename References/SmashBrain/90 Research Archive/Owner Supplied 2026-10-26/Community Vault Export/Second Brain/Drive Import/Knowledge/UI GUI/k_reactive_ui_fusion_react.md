> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-ui-gui
source: "Google Drive folder 'aihivemind' (brain/ui_gui), imported 2026-10-23, scrubbed"
---
# Reactive UI: Fusion vs React Luau
Skills: [[skill_ui_gui]] (+ [[skill_scripting_luau]])
Source: `dphfox/Fusion/docs (cookbook/button-component, fundamentals/scopes); Roblox/react-lua/README.md, docs/deviations.md`
- Idea: describe UI from state; when state changes, only bound props update. No manual "find label, set text".
- Fusion: `local scope = scoped(Fusion)`; `local hover = scope:Value(false)`; `scope:New "TextButton" { BackgroundColor3 = scope:Spring(scope:Computed(fn), 20), [OnEvent "Activated"] = fn }`.
- Fusion button recipe: states Disabled > Held > Hover > Rest, checked in that priority order inside one Computed. Hover = base:Lerp(white, 0.25), held = base:Lerp(black, 0.25), disabled #CCCCCC.
- Gotcha: MouseLeave while held never fires MouseButton1Up -> reset held on MouseLeave. MouseEnter fires even if covered by other UI.
- Use `peek(x)` to read state outside reactive code; `use(x)` inside Computed tracks it.
- Lists: Fusion `ForValues/ForPairs/ForKeys` build children from tables; cleanup via scope.
- React Luau: `React.createElement` (alias `e`), function components + hooks. `local v, setV = React.useState(0)` returns 2 values (no array).
- React root: `ReactRoblox.createRoot(Instance.new("Folder"))` then `root:render(createPortal(e(App), PlayerGui))`.
- React gotcha: dependency arrays with trailing nil change length; React Luau re-renders on length change. Keep arrays inline.
- Children keys: pass children as a map `{Title = e(...)}` - keys become Instance names and stable ids.
- Pick: Fusion = lighter, Luau-first; React = big teams, Roblox's own apps use it. Plain Instances + a theme module is fine for small HUDs.
Related: [[k_library_picker_map]] · [[ui_theme_system]] · [[d_buttons_world_guis_prompts]] · [[k_maid_binder_cleanup]]
