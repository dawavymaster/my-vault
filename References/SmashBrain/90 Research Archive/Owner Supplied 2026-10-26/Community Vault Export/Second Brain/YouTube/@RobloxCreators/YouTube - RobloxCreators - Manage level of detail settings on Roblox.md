> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Manage level of detail settings on Roblox"
tags: [source/youtube, type/technique, lesson/video, reference, topic-optimization, topic-map-building, topic-roblox-api]
creator: "Roblox Creators"
channel: "@RobloxCreators"
platform: youtube
url: https://www.youtube.com/watch?v=Wwj8EkMWFhI
video_id: "Wwj8EkMWFhI"
original_title: "Manage level of detail settings on Roblox"
date: 2025-12-11
duration: "6:03"
duration_seconds: 363
views: 86559
likes: 1763
comments: 115
chapters: 9
quality: keep
quality_score: 15.5
stale_risk: true
transcript_source: youtube auto-captions
api_checked: 2026-10-24
reviewed: 2026-10-24
---

# Manage level of detail settings on Roblox

From [[@RobloxCreators Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=Wwj8EkMWFhI) · 2025-12-11 · 6:03 · 86,559 views · 1,763 likes

> [!warning] Staleness check
> This video is 317 days old (older than 6 months). APIs and menus were re-checked against the Creator Docs on 2026-10-24; see **API check** below for anything that has changed.

![[robloxcreators-Wwj8EkMWFhI-02_00024s_the-psychology-of-perception.jpg|480]]

## Summary

Andrew from Roblox explains **level of detail (LOD)** in Roblox. Our brains fill in detail at a distance ("perceptual completion"), so distant models can drop triangles with little visible loss. Slow, stable games want conservative LOD; fast twitch games can be more aggressive.

There are two layers:
- **RenderFidelity** on MeshParts and solid-modeled parts. Automatic steps quality down with distance; Precise and Performance are the overrides.
- With **streaming**, the per-model **LevelOfDetail** setting controls what shows *outside* the streaming radius:
  - **Automatic/Disabled**: nothing;
  - **StreamingMesh**: a crude untextured impostor, best with a target radius of 1,000+ studs;
  - **SLIM**: auto-generated progressive meshes, the newest option and the recommended sweet spot.

**Persistent** streaming mode keeps a model loaded always. Use it for gameplay needs only; it ignores Automatic and StreamingMesh but works with SLIM. Saving on distant objects buys frame rate and quality for nearby ones.

## Key steps

1. Leave `RenderFidelity = Automatic` on most meshes. Use **Precise** only where quality visibly suffers, and **Performance** for unimportant parts. Measure on a target device.
2. Enable **streaming** (`Workspace.StreamingEnabled`) for large worlds.
3. Per model, pick `Model.LevelOfDetail`:
   - small or unimportant props → **Automatic/Disabled** (they vanish outside the radius);
   - big distant shapes with a large radius (≥ 1,000 studs) → **StreamingMesh** impostor;
   - most important visible models → **SLIM**.
4. Use `ModelStreamingMode = Persistent` only when a client script needs the model at all times. Too many persistent models defeats streaming.
5. Remember that impostor and composite meshes have **no physics, collision or raycasts**.
6. Re-test performance after changes. The savings let auto-quality players stay at higher settings.

## Code and settings

| Property | Values | Use |
|---|---|---|
| `MeshPart.RenderFidelity` | Automatic / Precise / Performance | Per-mesh quality vs distance |
| `Model.LevelOfDetail` | Automatic / Disabled / StreamingMesh / SLIM | What renders beyond the streaming radius |
| `Model.ModelStreamingMode` | Default / Atomic / Persistent / PersistentPerPlayer / Nonatomic | How the model streams |

```lua
-- Edit-time helper (Command Bar): set SLIM on every model tagged "Landmark"
for _, m in game:GetService("CollectionService"):GetTagged("Landmark") do
	if m:IsA("Model") then m.LevelOfDetail = Enum.ModelLevelOfDetail.SLIM end
end
```

## API check (Creator Docs, 2026-10-24)

- `Enum.ModelLevelOfDetail` has Automatic, StreamingMesh, Disabled and **SLIM** (Scalable Lightweight Interactive Model).
- `Enum.RenderFidelity` has Automatic, Precise and Performance.
- The `Model.LevelOfDetail` docs note impostor and composite meshes don't support physics, collision or raycasting, and StreamingMesh doesn't support textures.

## Chapters

- [0:00](https://www.youtube.com/watch?v=Wwj8EkMWFhI&t=0s) Introduction to LOD
- [0:16](https://www.youtube.com/watch?v=Wwj8EkMWFhI&t=16s) The psychology of perception
- [1:03](https://www.youtube.com/watch?v=Wwj8EkMWFhI&t=63s) Balancing performance and visuals
- [1:44](https://www.youtube.com/watch?v=Wwj8EkMWFhI&t=104s) Render fidelity properties
- [2:23](https://www.youtube.com/watch?v=Wwj8EkMWFhI&t=143s) Streaming and visibility
- [3:24](https://www.youtube.com/watch?v=Wwj8EkMWFhI&t=204s) Using impostor meshes
- [3:51](https://www.youtube.com/watch?v=Wwj8EkMWFhI&t=231s) Implementing slim meshes
- [4:27](https://www.youtube.com/watch?v=Wwj8EkMWFhI&t=267s) Persistent streaming mode
- [5:08](https://www.youtube.com/watch?v=Wwj8EkMWFhI&t=308s) Maximizing visual quality

## Keyframes

![[robloxcreators-Wwj8EkMWFhI-02_00024s_the-psychology-of-perception.jpg|360]]
[0:24](https://www.youtube.com/watch?v=Wwj8EkMWFhI&t=24s)

![[robloxcreators-Wwj8EkMWFhI-04_00112s_render-fidelity-properties.jpg|360]]
[1:52](https://www.youtube.com/watch?v=Wwj8EkMWFhI&t=112s)

![[robloxcreators-Wwj8EkMWFhI-05_00151s_streaming-and-visibility.jpg|360]]
[2:31](https://www.youtube.com/watch?v=Wwj8EkMWFhI&t=151s)

![[robloxcreators-Wwj8EkMWFhI-06_00212s_using-impostor-meshes.jpg|360]]
[3:32](https://www.youtube.com/watch?v=Wwj8EkMWFhI&t=212s)

![[robloxcreators-Wwj8EkMWFhI-07_00239s_implementing-slim-meshes.jpg|360]]
[3:59](https://www.youtube.com/watch?v=Wwj8EkMWFhI&t=239s)

![[robloxcreators-Wwj8EkMWFhI-08_00275s_persistent-streaming-mode.jpg|360]]
[4:35](https://www.youtube.com/watch?v=Wwj8EkMWFhI&t=275s)

## Related

- Channel: [[@RobloxCreators Profile]]
- Skill - Performance
- Reference - Performance Checklist
- Art - Asset Optimization
- Extras - Optimization
- TikTok - whyitsjohnny - 3 No-Script Optimization Tricks
- [[YouTube - RobloxCreators - Hardware Testing Guide]]

> [!note]- Full transcript
> _YouTube auto-captions, lightly cleaned (repeated caption lines and [music] or speaker markers removed). Expect mis-hearings, e.g. "Lewis"/"Lua" for Luau and "roll.com" for roblox.com._
>
> **[0:00](https://www.youtube.com/watch?v=Wwj8EkMWFhI&t=0s) Introduction to LOD**
>
> This video is about managing level of detail settings in Roblox experiences. And yes, I hope to cover the subject at an appropriate level of detail. I'm so sorry. Let's let's get right into it. Hi everyone, it's Andrew from Roblox. Level of detail refers to
>
> **[0:16](https://www.youtube.com/watch?v=Wwj8EkMWFhI&t=16s) The psychology of perception**
>
> reducing the complexity of a model as it gets farther and farther away from the character or camera, which can have huge performance benefits for your experiences. If you've ever been really close to a painting at an art museum, you might have noticed that what you recognized as a beautiful bushy tree from 5 meters away is actually just a brown blob for the trunk and a few expert taps of the paintbrush for the foliage. Our eyes are helpless without our brains. So at a distance, our brains interpret that blob as a tree in a process called perceptual completion. This process, humans interpreting reality rather than seeing it, is what allows level of detail systems in games to lower the quality of models at a distance while still providing visuals that are comparable to the originals. Ideally, ideally comparable.
>
> **[1:03](https://www.youtube.com/watch?v=Wwj8EkMWFhI&t=63s) Balancing performance and visuals**
>
> I say ideally because it's easy to imagine a game going too far, oversimplifying to the point that our brains can't connect the dots, and we just see an ugly smudge. A slow, methodical game might need to use conservative LOD settings since the image on screen is more stable, whereas a fast Twitch experience might be able to get away with more aggressive settings. If you remember our performance optimization video, link in the description, everything you render has a cost in terms of draw calls and triangles. Even if an object is really far away, that cost is roughly the same. So, level of detail systems take advantage of perception to delete a bunch of triangles as the camera moves away. That now lower cost means higher performance.
>
> **[1:44](https://www.youtube.com/watch?v=Wwj8EkMWFhI&t=104s) Render fidelity properties**
>
> The most rudimentary setting in Roblox is the render fidelity property on mesh and solid modeled parts. At automatic, Roblox renders them at high, medium, and finally low quality as the camera moves away. You can strategically change to precise if visual quality suffers or performance for less important parts. See how these three trees behave as we move back and forth along my 500 stud ruler. I personally can't tell the difference between automatic and precise at this size and resolution and against the skybox, but maybe your mesh is more complex or your background less busy. It's up to you to measure the performance gains in a scene on a target device and decide if the visual trade-off is worth it. The more
>
> **[2:23](https://www.youtube.com/watch?v=Wwj8EkMWFhI&t=143s) Streaming and visibility**
>
> interesting settings come when you enable streaming, particularly level of detail. Rather than just reduced quality, streaming lets you choose between having models outside of the streaming radius not appear at all, using lowresolution impostor meshes, showing lightweight slim meshes, or in rare cases, displaying the original model. Each choice has trade-offs, so streaming lets you choose on a per model basis to achieve the visual outcome you're looking for. First, the automatic or disabled setting. This one is pretty straightforward. The model initially isn't there, and when you enter the streaming radius, it shows up. This setting respects the render fidelity properties, so quality might decrease as you move away. When you eventually leave the radius, the engine can remove the model either opportunistically, which I've enabled here, or when your device needs the memory. In terms of rendering fewer triangles, you can't do much better than zero.
>
> But this setting can be quite the visual cutback. Some models though, you might not care if they disappear, probably because the object is small enough or insignificant enough that it doesn't negatively impact visuals outside of the streaming radius.
>
> **[3:24](https://www.youtube.com/watch?v=Wwj8EkMWFhI&t=204s) Using impostor meshes**
>
> Next, impostor meshes. Choose streaming mesh to get a chunky, lowresolution mesh that looks pretty crude up close, but like our painting from earlier, might look fine at a distance. It depends on the model, its size, and the rest of the scene. Our general guidance is to use these with a streaming target radius of at least 1,000 studs. Any closer and the cracks start to show. Well, not not literal cracks because impostors are smooth meshes, but you get the idea.
>
> **[3:51](https://www.youtube.com/watch?v=Wwj8EkMWFhI&t=231s) Implementing slim meshes**
>
> Slim meshes are our newest option and one that we view as critical to enabling the large highfidelity worlds of the future. When you enable slim on a model, Roblox automatically generates many meshes from high complexity to low complexity and chooses which one to render based on distance from the camera. Here, my character is outside the streaming radius. As the camera moves away from the tree, you can see quality gradually degrading. Or maybe you can't notice at all. If you can't, that's the idea. Broadly speaking, slim meshes offer much better visuals than impostors at a similar performance level. We think they're the sweet spot in many situations.
>
> **[4:27](https://www.youtube.com/watch?v=Wwj8EkMWFhI&t=267s) Persistent streaming mode**
>
> If you absolutely must have a model on the client at all times, likely because a client script relies on it for some gameplay logic, you can set model streaming mode to persistent so that it never streams out. The interaction with the level of detail setting is a bit complex. Automatic is essentially ignored because the model never streams out. Streaming mesh is ignored as well. the model never switches to an impostor mesh. Slim meshes do support this setting, however, so you can have a persistent model with slim enabled. Our overarching advice is to only use this option when absolutely necessary for gameplay purposes, not for visual purposes. Setting too many models to persistent defeats the purpose of streaming.
>
> **[5:08](https://www.youtube.com/watch?v=Wwj8EkMWFhI&t=308s) Maximizing visual quality**
>
> To close things out, I want to talk about visual quality. While it's true that level of detail settings render distant objects at lower quality levels, appropriate use of this feature can actually increase overall visual quality. When you save performance on distant objects, you have more processing power to devote to nearby objects. Higher frame rates mean that players who have graphics quality set to automatic are more likely to stay at higher quality levels. So rather than thinking about what you're losing, think about what you're gaining. the ability to have denser scenes with higher fidelity assets and an overall better appearance for the things that players are most focused on, all without tanking your frame rate. For more information on working with the various level of detail settings from this video, check out the documentation at create.roll.com. Thanks for watching.
