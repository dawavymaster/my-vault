---
title: AnimationTrack — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AnimationTrack.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationTrack.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AnimationTrack

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationTrack.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls the playback of an animation on an [Animator](Animator.md).


Controls the playback of an animation on an [Animator](Animator.md). This object
cannot be created, instead it is returned by the
[Animator:LoadAnimation()](Animator.md) method.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Animation

## Properties

### AnimationTrack.Animation

The [Animation](Animation.md) object that was used to create this
[AnimationTrack](AnimationTrack.md).


The [Animation](Animation.md) object that was used to create this
[AnimationTrack](AnimationTrack.md). To create an [AnimationTrack](AnimationTrack.md), you must load
an [Animation](Animation.md) object onto an [Animator](Animator.md) using the
[Animator:LoadAnimation()](Animator.md) method.


**Code Samples:** ["AnimationPlayed"]

**Type:** Animation

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### AnimationTrack.IsPlaying

A read-only property that returns true when the [AnimationTrack](AnimationTrack.md) is
playing.


A read-only property that returns true when the [AnimationTrack](AnimationTrack.md) is
playing.

This property can be used to check if an animation is already playing
before playing it (as that would cause it to restart). If you want to
obtain all playing [AnimationTracks](AnimationTrack.md) on an
[Animator](Animator.md) or a [Humanoid](Humanoid.md), they should use
[Animator:GetPlayingAnimationTracks()](Animator.md)


**Code Samples:** ["AnimationTrack-IsPlaying"]

**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

**Simulationaccess:** true

### AnimationTrack.Length

A read-only property that returns the length (in seconds) of an
[AnimationTrack](AnimationTrack.md). This will return `0` until the animation has fully
loaded and thus may not be immediately available.


A read-only property that returns the length (in seconds) of an
[AnimationTrack](AnimationTrack.md). This will return `0` until the animation has fully
loaded and thus may not be immediately available.

When the [AnimationTrack.Speed](AnimationTrack.md) of an [AnimationTrack](AnimationTrack.md) is
equal to `1`, the animation will take [AnimationTrack.Length](AnimationTrack.md) (in
seconds) to complete.


**Code Samples:** ["Animation-Speed-2"]

**Type:** float

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

### AnimationTrack.Looped

Sets whether the animation will repeat after finishing. If it is changed
while playing the result will take effect after the animation finishes.


This property sets whether the animation will repeat after finishing. If
it is changed while playing the result will take effect after the
animation finishes.

This property defaults to how it was set in the
[Animation Editor](../../../animation/editor.md). However, this property
can be changed, allowing control over the [AnimationTrack](AnimationTrack.md) while it
is running. This property also correctly handles animations played in
reverse (negative [AnimationTrack.Speed](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack.md%29). After the first keyframe
is reached, it will restart at the last keyframe.


**Code Samples:** ["Animation-Looping", "AnimationTrack-DidLoop"]

**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

**Simulationaccess:** true

### AnimationTrack.Priority

Sets the priority of an [AnimationTrack](AnimationTrack.md). Depending on what this is
set to, playing multiple animations at once will look to this property to
figure out which [Keyframe](Keyframe.md) [Poses](Pose.md) should be played over
one another.


This property sets the priority of an [AnimationTrack](AnimationTrack.md). Depending on
what this is set to, playing multiple animations at once will look to this
property to figure out which [Keyframe](Keyframe.md) poses should be played over
one another. It uses [AnimationPriority](../enums/AnimationPriority.md) which has 7 priority levels:

1. [Action4](../enums/AnimationPriority.md) (highest priority)
2. [Action3](../enums/AnimationPriority.md)
3. [Action2](../enums/AnimationPriority.md)
4. [Action](../enums/AnimationPriority.md)
5. [Movement](../enums/AnimationPriority.md)
6. [Idle](../enums/AnimationPriority.md)
7. [Core](../enums/AnimationPriority.md) (lowest priority)

Properly set animation priorities, either through the
[Animation Editor](../../../animation/editor.md) or through this property,
allow multiple animations to be played without them clashing. Where two
playing animations direct the target to move the same limb in different
ways, the [AnimationTrack](AnimationTrack.md) with the highest priority will show. If
both animations have the same priority, the weights of the tracks will be
used to combine the animations.


**Type:** AnimationPriority

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Animation"]

**Simulationaccess:** true

### AnimationTrack.Speed

Read-only property that gives the current playback speed of the
[AnimationTrack](AnimationTrack.md).


This read-only property gives the current playback speed of the
[AnimationTrack](AnimationTrack.md). When equal to `1`, the amount of time an animation
takes to complete is equal to [AnimationTrack.Length](AnimationTrack.md), in seconds.

If the speed is adjusted through [AnimationTrack:AdjustSpeed()](AnimationTrack.md), the
actual time it will take a track to play can be computed by dividing the
length by the speed. Speed is a unitless quantity.


**Code Samples:** ["Animation-Speed", "Animation-Speed-2"]

**Type:** float

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

**Simulationaccess:** true

### AnimationTrack.TimePosition

Returns the position in time in seconds that an [AnimationTrack](AnimationTrack.md) is
through playing its source animation. Can be set to make the track jump to
a specific moment in the animation.


Returns the position in time in seconds that an [AnimationTrack](AnimationTrack.md) is
through playing its source animation. Can be set to make the track jump to
a specific moment in the animation, but the [AnimationTrack](AnimationTrack.md) must be
playing to do so. It can also be used in combination with
[AnimationTrack:AdjustSpeed()](AnimationTrack.md) to freeze the animation at a desired
point by setting speed to `0`.


**Code Samples:** ["Animation-TimePosition"]

**Type:** float

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Animation"]

**Simulationaccess:** true

### AnimationTrack.WeightCurrent

Read-only property that gives the current weight of the
[AnimationTrack](AnimationTrack.md).


When weight is set in an [AnimationTrack](AnimationTrack.md) it does not change
instantaneously but moves from [AnimationTrack.WeightCurrent](AnimationTrack.md) to
[AnimationTrack.WeightTarget](AnimationTrack.md). The time it takes to do this is
determined by the `fadeTime` parameter given when the animation is played,
or the weight is adjusted.

[AnimationTrack.WeightCurrent](AnimationTrack.md) can be checked against
[AnimationTrack.WeightTarget](AnimationTrack.md) to see if the desired weight has been
reached. Note that these values should not be checked for equality with
the `==` operator, as both of these values are floats. To see if
[AnimationTrack.WeightCurrent](AnimationTrack.md) has reached the target weight, it is
recommended to see if the distance between those values is sufficiently
small.


**Code Samples:** ["AnimationWeight"]

**Type:** float

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

**Simulationaccess:** true

### AnimationTrack.WeightTarget

Read-only property that gives the current weight of the
[AnimationTrack](AnimationTrack.md).


This read-only property gives the current weight of the
[AnimationTrack](AnimationTrack.md). It has a default value of `1` and is set when
[AnimationTrack:Play()](AnimationTrack.md), [AnimationTrack:Stop()](AnimationTrack.md) or
[AnimationTrack:AdjustWeight()](AnimationTrack.md) is called. When weight is set in an
[AnimationTrack](AnimationTrack.md) it does not change instantaneously but moves from
[AnimationTrack.WeightCurrent](AnimationTrack.md) to
[AnimationTrack.WeightTarget](AnimationTrack.md). The time it takes to do this is
determined by the `fadeTime` parameter given when the animation is played,
or the weight is adjusted.

[AnimationTrack.WeightCurrent](AnimationTrack.md) can be checked against
[AnimationTrack.WeightTarget](AnimationTrack.md) to see if the desired weight has been
reached. Note that these values should not be checked for equality with
the `==` operator, as both of these values are floats. To see if
[AnimationTrack.WeightCurrent](AnimationTrack.md) has reached the target weight, it is
recommended to see if the distance between those values is sufficiently
small.


**Code Samples:** ["AnimationWeight"]

**Type:** float

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Animation"]

**Simulationaccess:** true

## Methods

### AnimationTrack:AdjustSpeed

Changes the [AnimationTrack.Speed](AnimationTrack.md) of an animation. A positive value
for speed plays the animation forward, a negative one plays it backwards,
and `0` pauses it.


This method changes the [AnimationTrack.Speed](AnimationTrack.md) of an animation. A
positive value for speed plays the animation forward, a negative one plays
it backwards, and `0` pauses it.

A track's initial speed is set as a parameter in
[AnimationTrack:Play()](AnimationTrack.md). However a track's
[AnimationTrack.Speed](AnimationTrack.md) can be changed during playback using this
method. When speed is equal to `1`, the amount of time an animation takes
to complete is equal to [AnimationTrack.Length](AnimationTrack.md) (in seconds).

When is adjusted, then the actual time it will take a track to play can be
computed by dividing the length by the speed. [AnimationTrack.Speed](AnimationTrack.md)
is a unitless quantity.


**Code Samples:** ["Animation-Speed-2", "Animation-Speed"]

**Parameters**

- speed (`float`): The playback speed the animation is to be changed to.


**Returns**

- result (`()`): 

**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

**Simulationaccess:** true

### AnimationTrack:AdjustWeight

Changes the weight of an animation, with the optional `fadeTime` parameter
determining how long it takes for [AnimationTrack.WeightCurrent](AnimationTrack.md) to
reach [AnimationTrack.WeightTarget](AnimationTrack.md).


Changes the weight of an animation, with the optional `fadeTime` parameter
determining how long it takes for [AnimationTrack.WeightCurrent](AnimationTrack.md) to
reach [AnimationTrack.WeightTarget](AnimationTrack.md).

When weight is set in an [AnimationTrack](AnimationTrack.md) it does not change
instantaneously but moves from [AnimationTrack.WeightCurrent](AnimationTrack.md) to
[AnimationTrack.WeightTarget](AnimationTrack.md). The time it takes to do this is
determined by the `fadeTime` parameter given when the animation is played,
or the weight is adjusted.

The animation weighting system is used to determine how
[AnimationTracks](AnimationTrack.md) playing at the same priority are
blended together. The default weight is `1`, and no movement will be
visible on an [AnimationTrack](AnimationTrack.md) with a weight of `0`. The pose that
is shown at any point in time is determined by the weighted average of all
the [Poses](Pose.md) and the [AnimationTrack.WeightCurrent](AnimationTrack.md) of
each [AnimationTrack](AnimationTrack.md). See below for an example of animation
blending in practice. In most cases blending animations is not required
and using [AnimationTrack.Priority](AnimationTrack.md) is more suitable.


**Code Samples:** ["AnimationTrack-Change-Weight"]

**Parameters**

- weight (`float`): The weight the animation is to be changed to.


- fadeTime (`float`): The duration of time that the animation will fade between the old
weight and the new weight for.


**Returns**

- result (`()`): 

**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

**Simulationaccess:** true

### AnimationTrack:GetMarkerReachedSignal

Returns an [RBXScriptSignal](../datatypes/RBXScriptSignal.md) (event) that fires when a specified
[KeyframeMarker](KeyframeMarker.md) has been hit in an [animation](Animation.md).


This method returns an [RBXScriptSignal](../datatypes/RBXScriptSignal.md) (event) similar to the
[AnimationTrack.KeyframeReached](AnimationTrack.md) event, except it only fires when a
specified [KeyframeMarker](KeyframeMarker.md) has been hit in an
[animation](Animation.md). The difference allows for greater control of
when the event will fire.

To learn more about using this method, see
[here](../../../animation/events.md).

#### See Also

- [KeyframeMarker](KeyframeMarker.md)
- [AnimationTrack](AnimationTrack.md), controls the playback of an animation on a
  [Humanoid](Humanoid.md) or [AnimationController](AnimationController.md)
- [Keyframe](Keyframe.md), holds the [Poses](Pose.md) applied to joints in a
  [Model](Model.md) at a given point of time in an animation
- [Keyframe:AddMarker()](Keyframe.md)
- [Keyframe:RemoveMarker()](Keyframe.md)
- [Keyframe:GetMarkers()](Keyframe.md)


**Code Samples:** ["listening-to-keyframemarkers"]

**Parameters**

- name (`string`): The name of the [KeyframeMarker](KeyframeMarker.md) the signal is being created
for. Not to be confused with the name of the [Keyframe](Keyframe.md).


**Returns**

- result (`RBXScriptSignal`): The signal created and fired when the animation reaches the created
[KeyframeMarker](KeyframeMarker.md).


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### AnimationTrack:GetParameter

Returns the value of a parameter on the animation graph by key. Returns
nil if the parameter has not been set.


Returns the value of a parameter on the animation graph by key. If the
parameter has not been set via [AnimationTrack:SetParameter()](AnimationTrack.md), this
method returns nil.

Parameters are used to drive inputs on animation graph nodes. Use this
method to read back the current value of a parameter that was previously
set with [AnimationTrack:SetParameter()](AnimationTrack.md).


**Parameters**

- key (`string`): The name of the parameter to retrieve.


**Returns**

- result (`Variant`): The current value of the parameter, or nil if not set.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

**Simulationaccess:** true

### AnimationTrack:GetParameterDefaults

Returns a dictionary of parameter values initially set as instance
attributes on the `AnimationGraphDefinition` instance used to build
the animation graph inside this track.


Returns a dictionary of default parameter values defined by the animation
graph. This can be used to discover what parameters are available on an
animation graph and their initial values.

If the underlying [Animation](Animation.md) is not an animation graph, this method
returns an empty dictionary.


**Returns**

- result (`Dictionary`): A dictionary mapping parameter names to their default values. Returns
an empty dictionary if the animation is not an animation graph.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### AnimationTrack:GetTimeOfKeyframe

Returns the time position of the first [Keyframe](Keyframe.md) of the given name
in an [AnimationTrack](AnimationTrack.md).


Returns the time position of the first [Keyframe](Keyframe.md) of the given name
in an [AnimationTrack](AnimationTrack.md). If multiple [Keyframes](Keyframe.md) share
the same name, it will return the earliest one in the animation.

This method will return an error if it is uses with an invalid keyframe
name (one that does not exist for example) or if the underlying
[Animation](Animation.md) has not yet loaded. To address this make sure only
correct keyframe names are used and the animation has loaded before
calling this method.

To check if the animation has loaded, verify that the
[AnimationTrack.Length](AnimationTrack.md) is greater than zero.


**Code Samples:** ["Animation-GetTimeOfKeyframe"]

**Parameters**

- keyframeName (`string`): The name associated with the [Keyframe](Keyframe.md) to be found.


**Returns**

- result (`double`): The time, in seconds, the [Keyframe](Keyframe.md) occurs at normal playback
speed.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

### AnimationTrack:Play

Plays the [AnimationTrack](AnimationTrack.md). Once called an [AnimationTrack](AnimationTrack.md)
will play with the specified `fadeTime`, weight and speed.


When [AnimationTrack:Play()](AnimationTrack.md) is called the track's animation will
begin playing and the weight of the animation will increase from `0` to
the specified `weight` (defaults to `1`) over the specified `fadeTime`.

The speed the [AnimationTrack](AnimationTrack.md) will play at is determined by the
speed parameter (defaults to `1`). When the speed is equal to `1` the
number of seconds the track will take to complete is equal to the track's
[AnimationTrack.Length](AnimationTrack.md) property. For example, a speed of `2` will
cause the track to play twice as fast.

The weight and speed of the animation can also be changed after the
animation has begun playing by using the
[AnimationTrack:AdjustWeight()](AnimationTrack.md) and
[AnimationTrack:AdjustSpeed()](AnimationTrack.md) methods.

If you want to start the animation at a specific point using
[AnimationTrack.TimePosition](AnimationTrack.md), it's important the animation is
played before this is done.


**Code Samples:** ["Animation-Speed-2", "Animation-TimePosition"]

**Parameters**

- fadeTime (`float`): The duration of time that the animation's weight should be faded in
for.


- weight (`float`): The weight the animation is to be played at.


- speed (`float`): The playback speed of the animation.


**Returns**

- result (`()`): 

**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

**Simulationaccess:** true

### AnimationTrack:SetParameter

Sets a parameter value on the animation graph, driving animation graph
node inputs.


Sets a parameter value on the animation graph, driving animation graph
node inputs. Parameters can be set before or during playback. If set
before the animation graph has loaded, the value is stored and applied
once the graph is ready.

Non-finite numeric values (NaN, Inf) are sanitized to 0 and produce a
warning. Use [AnimationTrack:GetParameterDefaults()](AnimationTrack.md) to discover
what parameters are available and their default values.


**Parameters**

- key (`string`): The name of the parameter to set.


- value (`Variant`): The value to assign to the parameter. Non-finite numeric values are
sanitized to 0.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

**Simulationaccess:** true

### AnimationTrack:Stop

Stops the [AnimationTrack](AnimationTrack.md).


Stops the [AnimationTrack](AnimationTrack.md). Once called, the weight of the animation
will move towards zero over a length of time specified by the optional
`fadeTime` parameter. For example, if `Stop()` is called with a `fadeTime`
of `2`, it will take two seconds for the weight of the track to reach zero
and its effects completely end. Please note this will be the case
regardless of the initial weight of the animation.

#### Usage Notes

After calling `Stop()`, subsequent calls to `Stop()` and
[AdjustWeight()](AnimationTrack.md) will not work as
expected. To adjust a track that's fading out, you must first call
[Play()](AnimationTrack.md) to reset the
[IsPlaying](AnimationTrack.md) property to `true`.

It is not recommended to use a `fadeTime` of `0` in an attempt to override
this effect and end the animation immediately for [Motor6Ds](Motor6D.md)
that have their [Motor.MaxVelocity](Motor.md) set to zero, as this causes the
joints to freeze in place. If it must end immediately, ensure the
[Motor.MaxVelocity](Motor.md) of [Motor6Ds](Motor6D.md) in your rig are high
enough for them to snap properly.


**Code Samples:** ["AnimationTrack-Stop"]

**Parameters**

- fadeTime (`float`): The time, in seconds, for which animation weight is to be faded out
over.


**Returns**

- result (`()`): 

**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Animation"]

**Simulationaccess:** true

## Events

### AnimationTrack.DidLoop

Fires when an [AnimationTrack](AnimationTrack.md) loops on the next update following
the end of the previous animation loop.


This event fires whenever a looped [AnimationTrack](AnimationTrack.md) completes a
loop, on the next update.

Currently it may also fire at the exact end of a non looped animation
track but this behavior should not be relied upon.


**Code Samples:** ["AnimationTrack-DidLoop"]

**Security:** None

**Capabilities:** ["Animation"]

### AnimationTrack.Ended

Fires when the [AnimationTrack](AnimationTrack.md) is completely done moving anything
in the world.


Fires when the [AnimationTrack](AnimationTrack.md) is completely done moving anything
in the world, meaning the animation has finished playing, the "fade out"
is finished, and the subject is in a neutral pose.

You can use this to take action when the animation track's subject is back
in a neutral pose that's unaffected by the [AnimationTrack](AnimationTrack.md) or to
clean up the [AnimationTrack](AnimationTrack.md).


**Code Samples:** ["AnimationTrack-Ended"]

**Security:** None

**Capabilities:** ["Animation"]

### AnimationTrack.KeyframeReached

Fires every time playback of an [AnimationTrack](AnimationTrack.md) reaches a
[Keyframe](Keyframe.md) that does not have the default name of `Keyframe`.


Fires every time playback of an [AnimationTrack](AnimationTrack.md) reaches a
[Keyframe](Keyframe.md) that does not have the default name of `Keyframe`. This
event lets you run code at predefined points in an animation (set by
[Keyframe](Keyframe.md) names).

[Keyframe](Keyframe.md) names do not need to be unique. For example, if an
animation has three keyframes named `Particles`, this event will fire each
time one of these keyframes is reached.

[Keyframe](Keyframe.md) names can be set in the
[Animation Editor](../../../animation/editor.md) when creating or editing
an animation. They cannot however be set by a [Script](Script.md) on an
existing animation prior to playing it.


**Parameters**

- keyframeName (`string`): The name of the [Keyframe](Keyframe.md) reached.


**Deprecation Message:** This event has been superseded by the
`Class.AnimationTrack:GetMarkerReachedSignal()` method.


**Security:** None

**Capabilities:** ["Animation"]

### AnimationTrack.Stopped

Fires when the [AnimationTrack](AnimationTrack.md) finishes playing. The AnimationTrack
might still animate the subject while the animation "fades out". To catch
when the AnimationTrack is completely done moving anything in the world,
use the [AnimationTrack.Ended](AnimationTrack.md) event.


Fires whenever the [AnimationTrack](AnimationTrack.md) finishes playing.

This event has a number of uses. It can be used to wait until an
[AnimationTrack](AnimationTrack.md) has stopped before continuing (for example, if
chaining a series of animations to play after each other). It can also be
used to clean up any [Instances](Instance.md) created during the
animation playback.


**Code Samples:** ["AnimationTrack-Stopped"]

**Security:** None

**Capabilities:** ["Animation"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#animationtrack) — 22 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
