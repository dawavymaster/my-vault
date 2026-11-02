> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How to not hate editing your 3D models on Roblox"
tags: [source/youtube, type/tool, lesson/video, guide, art-assets, topic-modeling-blender, topic-studio-workflow]
creator: "Roblox Creators"
channel: "@RobloxCreators"
platform: youtube
url: https://www.youtube.com/watch?v=uElRpN1ZQ-4
video_id: "uElRpN1ZQ-4"
original_title: "How to not hate editing your 3D models on Roblox"
date: 2026-06-17
duration: "4:37"
duration_seconds: 277
views: 78145
likes: 1276
comments: 102
chapters: 4
quality: keep
quality_score: 14.9
stale_risk: false
transcript_source: youtube auto-captions
api_checked: 2026-10-24
reviewed: 2026-10-24
---

# How to not hate editing your 3D models on Roblox

From [[@RobloxCreators Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=uElRpN1ZQ-4) · 2026-06-17 · 4:37 · 78,145 views · 1,276 likes

> Reviewed 2026-10-24: recent (under 6 months old). APIs checked against the Creator Docs; see **API check** below.

![[robloxcreators-uElRpN1ZQ-4-01_00008s_introduction.jpg|480]]

## Summary

Frank, an engineer on Studio's import tools, demos **Reimport**. You can update an imported 3D model in place after changing it in Blender, and Studio keeps all the setup you did in Studio.

In the example he imports a door, then scales it, colours the MeshParts, welds the handle, anchors the wall and adds a hinge. He adds windows in Blender, re-exports and reimports. Only the changed parts update, and colours, WeldConstraints and the HingeConstraint survive. The new window panes just need Glass and a weld. A later bevel change is reimported with the hotkey.

## Key steps

1. Import the model normally. A reimport configuration is saved with the Model automatically.
2. Do your Studio setup: scale, colours/materials, welds, anchoring and constraints.
3. Edit in Blender and export to a file (same or new path).
4. In Studio, right-click the Model, choose **Reimport → Configure**, point the file path at the new export, then **Save and Reimport**.
5. Set up only the newly added pieces (here, material and welds for the new panes).
6. Next time, select the model and press **Alt+Shift+R** to reimport with the saved settings. The configuration persists across Studio sessions.

## Code and settings

| Setting | Where |
|---|---|
| File path, upload target, import presets | Reimport → Configure dialog |
| Quick reimport | Alt+Shift+R (default) |
| No saved config (e.g. imported on another device) | Reimport opens Configure first |

## API check (Creator Docs, 2026-10-24)

- The "Reimport" doc (art/modeling/reimport) confirms the right-click **Reimport → Configure** flow, the **Alt+Shift+R** hotkey and the saved per-model configuration, including file path, upload target and presets. A model with no saved config opens the Configure dialog.

## Chapters

- [0:00](https://www.youtube.com/watch?v=uElRpN1ZQ-4&t=0s) Introduction
- [0:33](https://www.youtube.com/watch?v=uElRpN1ZQ-4&t=33s) Import the model
- [1:47](https://www.youtube.com/watch?v=uElRpN1ZQ-4&t=107s) Change the model
- [2:22](https://www.youtube.com/watch?v=uElRpN1ZQ-4&t=142s) Reimport the model

## Keyframes

![[robloxcreators-uElRpN1ZQ-4-01_00008s_introduction.jpg|360]]
[0:08](https://www.youtube.com/watch?v=uElRpN1ZQ-4&t=8s)

![[robloxcreators-uElRpN1ZQ-4-02_00041s_import-the-model.jpg|360]]
[0:41](https://www.youtube.com/watch?v=uElRpN1ZQ-4&t=41s)

![[robloxcreators-uElRpN1ZQ-4-03_00115s_change-the-model.jpg|360]]
[1:55](https://www.youtube.com/watch?v=uElRpN1ZQ-4&t=115s)

![[robloxcreators-uElRpN1ZQ-4-04_00150s_reimport-the-model.jpg|360]]
[2:30](https://www.youtube.com/watch?v=uElRpN1ZQ-4&t=150s)

## Related

- Channel: [[@RobloxCreators Profile]]
- Skill - Blender and Model Making
- Art - Blender to Roblox Export Workflow
- Skill - Studio Basics
- Video - RoBuilder Blender Is Easier Than You Think

> [!note]- Full transcript
> _YouTube auto-captions, lightly cleaned (repeated caption lines and [music] or speaker markers removed). Expect mis-hearings, e.g. "Lewis"/"Lua" for Luau and "roll.com" for roblox.com._
>
> **[0:00](https://www.youtube.com/watch?v=uElRpN1ZQ-4&t=0s) Introduction**
>
> In today's video, we'll learn how re-import can save us an enormous amount of time when iterating on 3D models. Hi, I'm Frank. I'm an engineer working on import tools in Roblox Studio, and today I'd like to teach you about our newest feature, re-import. I'll be demonstrating re-import using a simple 3D model I made of a door. First, we'll import the model and set it up in Studio so that it looks and behaves like a door. Then, we'll make some changes to our model in Blender and use re-import to update it effortlessly in Studio. So, this is what our model looks like
>
> **[0:33](https://www.youtube.com/watch?v=uElRpN1ZQ-4&t=33s) Import the model**
>
> immediately after importing. The first thing we're going need to do is to scale it up so that it's the right size for a character to go through. Next, we're going to want to color the individual mesh parts. Now, we need to weld the handle to the door so it doesn't fall off. Next, we need to anchor the wall so that it doesn't fall down. Finally, we need to add a hinge between the door and the wall so that it can swing freely. Now, let's test our door and make sure that it works. All right, we have a working door. Now that we have a working door, maybe we'd like to add some windows in the top half of the door. To do this, we'll have to go back to Blender.
>
> **[1:47](https://www.youtube.com/watch?v=uElRpN1ZQ-4&t=107s) Change the model**
>
> In Blender, I've updated the door model so that it has four little windows in the top half. In order to do this, I had to punch out four holes in the door and then put individual window panes inside those holes. Let's export this from Blender and import it in Studio. Without re-import, we would have to import our updated file as a brand new model and then redo all of the work that we just did in order to set our door up. This would be extremely tedious. Instead, by using re-import, we can
>
> **[2:22](https://www.youtube.com/watch?v=uElRpN1ZQ-4&t=142s) Reimport the model**
>
> update this model in place with just the changes from Blender. First, we'll right-click our model, go to the re-import sub menu, and click configure. Here, we'll want to update the file path to pick the new file we just exported. Next, we can click save and re-import and watch it all happen automatically. Notice how re-import updated only the parts of the model that needed to be updated. We've kept the colors and the various constraints that we added, such as the weld constraints between the handle and the door the and the hinge between the door and the wall. All that's left to do is for us to properly set up the new window panes that we created from Blender. First, we'll turn them to glass. Finally, we'll weld them to the door so they don't fall off. Now, let's test our door with our new windows. Our door now has windows and still swings properly without having to redo any of the work we had done originally.
>
> The re-import configuration gets automatically set anytime you import a 3D model. If you made any changes to it like we just did here, those changes are saved with the model and will persist across Studio sessions. So, we now have the ability to make changes and easily update this model from external changes. So, we can now easily make further changes to our door and update them in studio without having to redo any of our existing work. For example, we can add a bevel inset in the bottom of the door, export, and re-import. This time, I'll use the hotkey, which by default is Alt Shift R. And we notice our door automatically update in place from the changes that we just made. I hope you will be able to leverage it to make your 3D modeling experience easier and more fun, and I look forward to seeing the awesome stuff you build with this.
