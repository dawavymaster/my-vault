---
title: Animation Editor — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: animation/editor.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/animation/editor.md
license: CC-BY-4.0 prose; MIT code samples
---

# Animation Editor

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/animation/editor.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

The **Animation Editor**, accessible from Studio's **Avatar** tab or **Window**&nbsp;⟩ **Avatar** menu, allows you to design and publish custom animations on rigs. A rig is an object with individual sections connected by joints. You can move these joints to [create poses](#create-poses) and then smoothly animate the rig from pose to pose.

[Upstream media: Animation Editor indicated in Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Toolbar-Animation.png)

## Interface

The Animation Editor's window is divided into three primary sections:



[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/animation-editor/Editor-Sections-Labeled.png)





### Media / Playback Controls


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/animation-editor/Editor-Media-Playback.png)



	
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Box-Label-A-Grey.png)

	

	Animation name.
	





	
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Box-Label-B-Grey.png)

	

	Media and playback options.
	





	
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Box-Label-C-Grey.png)

	

	Position indicator which displays the timeline unit for the position of the scrubber in **seconds:frames**.
	







### Track List


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/animation-editor/Editor-Track-List.png)



	
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Box-Label-A-Grey.png)

	

	Name of rig.
	





	
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Box-Label-B-Grey.png)

	

	Opens the **Manage IK** window.
	





	
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Box-Label-C-Grey.png)

	

	Opens a contextual menu of additional tracks you can add to the track list.
	





	
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Box-Label-D-Grey.png)

	

	Opens a contextual menu with options such as **Add&nbsp;Keyframe** and **Delete&nbsp;Track**.
	







### Timeline


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/animation-editor/Editor-Timeline.png)



	
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Box-Label-A-Grey.png)

	

	Scrubber that marks the current time and/or frame.
	





	
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Box-Label-B-Grey.png)

	

	Time and/or frame units.
	





	
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Box-Label-C-Grey.png)

	

	Opens a contextual menu of options including **Timeline&nbsp;Unit**, **Frame&nbsp;Rate**, toggling [Animation Events](events.md) on/off, and more.
	





	
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Box-Label-D-Grey.png)

	

	Draggers to expand or contract the time/frame unit marks.
	










## Create an animation

You can only create animations using **rigs**.

1. If you don't already have a rig in the workspace, insert a pre-built rig using the [Rig Generator](../studio/rig-builder.md) tool. The pre-built rigs have all of the basic parts and mechanisms to build a character animation.

   [Upstream media: Character button highlighted in Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Toolbar-Character.png)

   

    For a custom rig with [Motor6D](../reference/engine/classes/Motor6D.md) joints, check that [AssemblyRootPart](../reference/engine/classes/BasePart.md) is the part you intend to remain stationary when the joints animate. [PrimaryPart](../reference/engine/classes/Model.md) does not set the assembly root. If another part is selected, see [assembly root part selection](../physics/assemblies.md#assembly-root-part).
   


2. In the 3D viewport or the **Explorer** window, select the rig.

From here, you can begin [creating poses](#create-poses) for your rig and modifying the animation settings, such as [looping the animation](#loop-an-animation) or [setting its priority](#set-a-priority).

## Create poses

An animation consists of different **poses**, or specific positions and orientations of [Bone](../reference/engine/classes/Bone.md) or [MeshPart](../reference/engine/classes/MeshPart.md) objects within a rig. You can create poses by moving or rotating bones or meshes, such as the rig's hands, feet, or torso. After you create multiple poses on different positions of the timeline, the animation editor runs between them with your [easing settings](#easing) to smoothly animate the rig from pose-to-pose.

For example, a simple animation where a humanoid character turns
to look 45° to the left has two poses: The initial position looking forward, and the turned position looking left.



[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/animation-editor/Animation-Poses.mp4)




To create a pose:

1. In the **Explorer** window, select the rig and expand its child instances to access the bones or meshes.

2. In the 3D viewport or the **Explorer** window, select a bone or mesh.

3. In the timeline, click-and-move the **scrubber** to the frame position where you want to set the pose. By default, Roblox represents timeline units as **seconds:frames** and animations run at 30 frames per second. For example, **0:15** indicates ½ second.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/animation-editor/Scrubber-0-15.png)

    

   By default, the timeline displays a duration of 1 second (1:00). To add more time to the timeline, enter a new value in the right-side box of the position indicator.
   


4. Move or rotate the bone or mesh to a new orientation. For bones, you can rotate them to pose the rig along the created bone joints.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/skinned-meshes/Transform-Demo-Skinned.mp4)


   Whenever you adjust a specific bone or mesh, a new track displays in the track list and a new **keyframe** displays on the timeline for that bone or mesh at that specific frame position.

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/animation-editor/Track-Keyframe-Added.png)

   

   When creating poses, you can toggle between **Move** and **Rotate**
   modes by pressing <kbd>R</kbd>. These modes work exactly like moving and rotating base objects, including the snap settings and incremental values located in Studio's toolbar.
   


5. When you're ready to preview the animation, click the **Play** button in the editor's playback controls or press the <kbd>Spacebar</kbd>.

## Keyframes

Once you [create basic poses](#create-poses) for a rig,
fine-tuning individual keyframes can significantly improve the final
animation. You can either:

- Operate on a specific track or keyframe by clicking or right-clicking on that track/keyframe.
- Operate on **all** tracks by clicking or right-clicking in the upper region of the track list.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/animation-editor/Editor-Keyframe-Operations.png)

<table>
	<thead>
	  <tr>
	    <th>Operation</th>
	    <th>Workflow</th>
	  </tr>
  </thead>
	<tbody>
    <tr>
      <td>**Insert keyframe(s)**</td>
      <td>Right-click and select **Add Keyframe Here**. Note that the keyframe(s) insert at the time position closest to where you click, not at the position of the scrubber.</td>
    </tr>
    <tr>
      <td>**Move keyframe(s)**</td>
      <td>Select one or more keyframes and then drag them to a new time position.</td>
    </tr>
    <tr>
      <td>**Duplicate&nbsp;keyframe(s)**</td>
      <td>Select one or more keyframes and copy them (<kbd>Ctrl</kbd><kbd>C</kbd> or <kbd>⌘</kbd><kbd>C</kbd>). Then move the scrubber to the target time position and paste the copied frames (<kbd>Ctrl</kbd><kbd>V</kbd> or <kbd>⌘</kbd><kbd>V</kbd>).</td>
    </tr>
    <tr>
      <td>**Delete keyframe(s)**</td>
      <td>Select one or more keyframes and press <kbd>Delete</kbd> or <kbd>Backspace</kbd>.</td>
    </tr>
  </tbody>
</table>

### Easing

For each keyframe in the animation editor, you can choose both an
[easing style](#easing-style) and an [easing direction](#easing-direction).

#### Easing style

Easing **style** is the rate at which an animation moves between different frame
positions within the animation. By default, a part will move and/or rotate from
one keyframe to the next in an even, steady motion known as **linear easing**.
In the following video, linear easing makes the character's turning animation
appear stiff and robotic.



[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/animation-editor/Easing-Linear.mp4)


Linear easing




While that may look appropriate for some motions, compare the following video
where **cubic easing** makes the animation of the character's motion appear more
natural.



[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/animation-editor/Easing-Cubic.mp4)


Cubic easing




To change the easing style for one or more keyframes:

1. Select one or more keyframes. Every selected keyframe is now surrounded by a blue border.
2. Right-click on a keyframe with a border. A pop-up menu displays.
3. Hover over **Easing Style** and choose from the following options:
   - **Linear** — Moves at a constant speed.
   - **Constant** — Removes interpolation between the selected keyframe and
     next keyframe. The animation will "snap" from keyframe to keyframe.
   - **CubicV2** — Eases in or out with cubic interpolation.
   - **Elastic** — Moves as if the object is attached to a rubber band.
   - **Bounce** — Moves as if the start or end position of the tween is bouncy.

#### Easing direction

Easing **direction** defines which end of the animation movement is affected by
the [easing style](#easing-style). By default, the motion is slower at the
beginning and faster toward the end of the animation.

To change the easing direction for one or more keyframes:

1. Select one or more keyframes. Every selected keyframe is now surrounded by a blue border.
1. Right-click on a keyframe with a border. A pop-up menu displays.
1. Hover over **Easing Direction** and choose from the following options:
   - **In** — The motion will be slower at the beginning and faster toward the
     end.
   - **Out** — The motion will be faster at the beginning and slower toward the
     end.
   - **InOut** — **In** and **Out** on the same tween, with **In** at the
     beginning and **Out** taking effect halfway through.

### Optimize keyframes

Animators can often generate many keyframes during the course of animation, especially when using various animation tools and features. To help reduce the number of unnecessary keyframes and make it easier to animate on the timeline, the animation editor provides tools for [automatic](#automatic) and [on-demand](#on-demand) keyframe optimization.

#### Automatic

The animation editor automatically detects and removes unnecessary keyframes when creating [facial animations](../art/characters/facial-animation/animate-heads.md) and when [promoting a keyframe animation to a curve animation](curve-editor.md#open-the-curve-editor).

If 3 or more consecutive keyframes have the same value in a track, the editor removes the intermediary keyframes and keeps only the first and last keyframes.

If the track only contains keyframes with default values, such as an [identity](../reference/engine/datatypes/CFrame.md) coordinate frame, or a `0` value for a curve animation, the entire track is removed from the animation.

#### On-demand

During animating, you can use the editor's **Keyframe Optimization** tool to quickly reduce the number of unnecessary keyframes. Keyframe Optimization prioritizes the least impactful keyframes first. You can adjust the number of keyframes using the slider.

While using the slider, you can preview the animation and scrub through the timeline to check your animation but you can not perform editing operations, such as changing keyframe values or adding tracks.

To access the **Optimize Keyframes** tool:

1. From the editor's media/playback controls, click the **&ctdot;** button and select **Optimize Keyframes**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/animation-editor/Controls-File-Menu.png)

2. In the popup window, move the slider to the desired number of keyframes. You can preview and play back the animation to verify the optimization.
3. Click **OK** when complete.

## Loop an animation

To make an animation automatically loop, navigate to the media/playback controls and click the **Looping** button.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/animation-editor/Controls-Looping.png)



A looping animation doesn't interpolate between the final keyframes and first keyframes. To make the animation loop smoothly, duplicate the first keyframes and use them as the final keyframes.



## Set a priority

An animation's **priority** ([AnimationPriority](https://create.roblox.com/docs/reference/engine/enums/AnimationPriority.md%29) dictates when it will play in a game. For example, if you play an animation with a higher priority
than another animation that's already playing, the new animation will
override the old. For example, a "jump" animation should take priority over an "idle" animation so that a character doesn't perform both at the same time.

Roblox uses seven levels of priority, ordered here from highest to lowest:



	
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Arrow-Highest.png)

	

	**Action4**
	





	
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Arrow-Higher.png)

	

	**Action3**
	





	
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Arrow-High.png)

	

	**Action2**
	





	
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Arrow-Neutral.png)

	

	**Action**
	





	
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Arrow-Low.png)

	

	**Movement**
	





	
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Arrow-Lower.png)

	

	**Idle**
	





	
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/misc/Arrow-Lowest.png)

	

	**Core**
	






To set an animation to a different priority:

1. Navigate to the editor's media/playback controls and click the **&ctdot;** button.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/animation-editor/Controls-File-Menu.png)

1. Hover over **Set Animation Priority** and choose the desired priority setting.

## Save an animation

When you save an animation, Studio saves it as a
[KeyframeSequence](../reference/engine/classes/KeyframeSequence.md) object in [ServerStorage](../reference/engine/classes/ServerStorage.md) and adds a reference to your rig object. Saving your animation is meant to preserve your animation progress and work. If you intend to use an animation, [export it](#export-an-animation) before referencing the published animation in your game.

To save an animation:

1. Navigate to the editor's media/playback controls and click the **&ctdot;** button.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/animation-editor/Controls-File-Menu.png)

2. Select **Save** or **Save As** to save the animation in [ServerStorage](../reference/engine/classes/ServerStorage.md).

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/animation-editor/Saved-Animation.png)

<BaseAccordion>


Accessing Local Animation Data





Roblox saves animation data locally to [ServerStorage](../reference/engine/classes/ServerStorage.md) to preserve your animation work. In most cases, your game shouldn't directly access this local data and instead should reference a published animation.

In the rare cases that your game requires accessing local data, reference the value of the [ObjectValue](../reference/engine/classes/ObjectValue.md) in your rig's `AnimSaves` folder rather than directly accessing the [ServerStorage](../reference/engine/classes/ServerStorage.md).

```lua title="Correctly Access Local Animation Data"
local rig = workspace.Rig

-- Access your local animation data with the value reference in your rig
local anim = rig.AnimSaves.Value.[SavedAnimation]
```



Since local data is stored in [ServerStorage](../reference/engine/classes/ServerStorage.md), it doesn't replicate and isn't available from clients. If your clients need access to that data, you must move the [KeyframeSequence](../reference/engine/classes/KeyframeSequence.md) or [CurveAnimation](../reference/engine/classes/CurveAnimation.md) objects and their descendants to [ReplicatedStorage](../reference/engine/classes/ReplicatedStorage.md).





</BaseAccordion>

## Export an animation

When you export an animation to Studio, it becomes available for use in
all games. This means that you only need to create an animation
once, then you can reuse it as many times as you want.



 If your animation will be used for a **default** Roblox character animation like jumping or running, ensure that you rename the final keyframe as outlined in the first step below.



To export an animation:

1. <Chip label="IMPORTANT" size="small" variant="outlined" color="warning" /> If the animation will be used to [replace a default character animation](using.md#replace-default-animations) like running or jumping, rename the final keyframe `End` as follows:
   1. Right-click the final keyframe symbol in the upper bar region and choose **Rename&nbsp;Key&nbsp;Keyframe** from the
   contextual menu.

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/animation-editor/Select-Final-Keyframe.png)

   2. Type `End` (**case-sensitive**) into the input field.
   3. Click the **Save** button.

2. Navigate to the editor's media/playback controls and click the **&ctdot;** button.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/animation/animation-editor/Controls-File-Menu.png)

3. Select **Publish to Roblox** from the contextual menu.
4. In the **Asset Configuration** window, enter an animation title and optional description.
5. <Chip label="IMPORTANT" size="small" variant="outlined" color="warning" /> If the animation will be used in any [group-owned](../projects/groups.md) game, select the group from the **Creator** field.
6. Click the **Submit** button.

Once the upload is complete, you can copy the animation's asset ID
from the [Toolbox](../projects/assets/toolbox.md) for scripting custom animations or to replace default character animations, as outlined in [Use animations](using.md).

Related: [Subject index](../../Indexes/animation.md) · [Reference home](../../INDEX.md)
