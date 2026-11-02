> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Moon Animator Workflow

Moon Animator 2 is a popular paid Studio plugin for animation that can animate many objects at once (characters, cameras, parts, lights, particles) on one timeline. Many cutscenes and fancy emotes on Roblox are made with it.

- **Why over the built-in editor**: animate multiple rigs plus camera together, animate any property (Transparency, Color, light Brightness), better onion skinning and easing.
- **Workflow**:
  1. Create a Moon file, add the rigs/objects.
  2. Keyframe on the timeline.
  3. For a character animation: export it as a KeyframeSequence, then publish via the [[Animation Editor]] or right-click > Save to Roblox to get an asset ID.
  4. For cutscenes: export camera/part tracks, or play them with a custom script/TweenService.
- **Gotchas**:
  - Only character (Motor6D) animation becomes a normal Animation asset; property and camera tracks need code to play in game.
  - Animation ownership rules still apply: publish under the group for group games.
  - It's a third-party plugin; review permissions ([[Plugin Security and Permissions]]).
- Blender with a Roblox rig exporter is the other common pro route.

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Animation Editor]] | [[Rig Builder and Dummy Rigs]] | [[Studio Plugins]] | [[Plugin Security and Permissions]] | TweenService
