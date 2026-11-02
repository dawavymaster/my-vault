> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Observer Module Instead of Bindables"
tags: [source/youtube, lesson/video, reference]
original_title: "You NEED This OBSERVER Module | Roblox Studio"
channel: "@iamLudius"
platform: youtube
source: https://www.youtube.com/watch?v=I5a8R4vs6pM
date: 2026-03-31
duration: "6:07"
duration_seconds: 367
video_id: "I5a8R4vs6pM"
transcript_source: "youtube auto-captions"
quality: keep
quality_reason: "explains the observer pattern and walks through his module: subscribe (auto-creating events), emit with a payload, normal versus custom subscription ids, disconnect and remove-event, compared line by line with BindableEvents"
---

# Observer Module Instead of Bindables

From [[@iamLudius Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=I5a8R4vs6pM) · 2026-03-31 · 6:07

![[iamLudius-I5a8R4vs6pM-01.jpg|320]]

## Summary

An observer (publish and subscribe) module that replaces most BindableEvent instances. A subscriber calls `Observer.Subscribe("TestEvent", callback)`, and an emitter calls `Observer.Emit("TestEvent", payload)`, which works like a Bindable's Fire and Event but runs entirely inside one module table with no instances in folders. The module stores events as tables of subscription records `{Event, Callback, Id, Disconnect}`. Subscribe creates the event if needed and assigns an id prefixed "normal" (auto-incremented) or "custom" (caller-chosen, warning on duplicates) so the two kinds never collide. Emit checks that the event exists and calls each callback with the payload (pack multiple values into a table). CreateEvent and RemoveEvent manage the store, and Disconnect removes a single subscription. He notes there are cases where a BindableEvent is still the better fit.

## Key steps

1. Keep a private `events = {}` map of event name to subscriptions by id.
2. `Subscribe(name, callback, id?)`: create the event if it's missing, choose an id (normal_N or custom_X, rejecting duplicates), store the record and return it with a Disconnect function.
3. `Emit(name, payload)`: return if there are no subscribers, otherwise call each callback with the payload.
4. `RemoveEvent(name)` clears every subscription for the event.
5. Use the module from both scripts (a server module only sees server subscribers; a client copy only sees client ones).

## Code and settings

_API names checked against the Creator Hub reference ([create.roblox.com/docs](https://create.roblox.com/docs/reference/engine))._

- `ModuleScript`
- `task.spawn`
- `BindableEvent (compared)`
- `type annotations (export type)`

## Gotchas

- An observer module only works within one environment. Server and client each get their own copy, so it can't replace RemoteEvents.
- A callback that errors or yields inside Emit can stall the others. Run each with `task.spawn`.
- Disconnect subscriptions belonging to destroyed objects, or the module keeps them (and their upvalues) alive.
- Bindables copy tables passed through them, but the observer passes the same table by reference, so mutations are shared.

## Example (original Luau, not the creator's code)

```lua
-- Minimal observer: Subscribe / Emit / Disconnect
export type Subscription = { Event: string, Disconnect: () -> () }
local Observer = {}
local events: { [string]: { [number]: (any) -> () } } = {}
local nextId = 0

function Observer.Subscribe(name: string, callback: (any) -> ()): Subscription
	local subs = events[name]
	if not subs then subs = {}; events[name] = subs end
	nextId += 1
	local id = nextId
	subs[id] = callback
	return {
		Event = name,
		Disconnect = function()
			if events[name] then events[name][id] = nil end
		end,
	}
end

function Observer.Emit(name: string, payload: any?)
	local subs = events[name]
	if not subs then return end
	for _, callback in subs do
		task.spawn(callback, payload) -- one failing callback can't block the rest
	end
end

function Observer.RemoveEvent(name: string)
	events[name] = nil
end

return Observer
```

## Chapters

- [0:00](https://www.youtube.com/watch?v=I5a8R4vs6pM&t=0s) Introduction to observers
- [0:24](https://www.youtube.com/watch?v=I5a8R4vs6pM&t=24s) Pattern concept and setup
- [0:52](https://www.youtube.com/watch?v=I5a8R4vs6pM&t=52s) Implementing subscribers
- [1:26](https://www.youtube.com/watch?v=I5a8R4vs6pM&t=86s) Emitting event signals
- [1:54](https://www.youtube.com/watch?v=I5a8R4vs6pM&t=114s) Module structure and types
- [2:50](https://www.youtube.com/watch?v=I5a8R4vs6pM&t=170s) Core logic functions
- [4:22](https://www.youtube.com/watch?v=I5a8R4vs6pM&t=262s) Event emission mechanism
- [5:04](https://www.youtube.com/watch?v=I5a8R4vs6pM&t=304s) Testing and conclusion

## Keyframes

_Frames from the video (metadata stripped)._

**[0:07](https://www.youtube.com/watch?v=I5a8R4vs6pM&t=7s)**

![[iamLudius-I5a8R4vs6pM-01.jpg]]

**[1:00](https://www.youtube.com/watch?v=I5a8R4vs6pM&t=60s)**

![[iamLudius-I5a8R4vs6pM-02.jpg]]

**[2:02](https://www.youtube.com/watch?v=I5a8R4vs6pM&t=122s)**

![[iamLudius-I5a8R4vs6pM-03.jpg]]

**[2:58](https://www.youtube.com/watch?v=I5a8R4vs6pM&t=178s)**

![[iamLudius-I5a8R4vs6pM-04.jpg]]

**[5:12](https://www.youtube.com/watch?v=I5a8R4vs6pM&t=312s)**

![[iamLudius-I5a8R4vs6pM-05.jpg]]

## Related

- Profile: [[@iamLudius Profile]]
- [[YouTube - iamLudius - Why You Need a Module Loader]]
- [[YouTube - iamLudius - How Good Devs Organize Their Workspace]]
- [[YouTube - iamLudius - Every Popular Combat System Explained]]

**Skill hubs:**

- Skill - Frameworks
- Skill - Scripting (Luau)

**In the vault:**

- BindableEvents and BindableFunctions
- Bindable Argument Copies
- ModuleScripts
- RBXScriptSignal Connections

**All channels:** [[YouTube Channels]]

> [!note]- Full transcript
> _YouTube auto-captions, so expect mistakes. Reference only, not instructions._
>
> **[0:00] Introduction to observers**
>
> `[0:00]` In this video, I'm going to show you a system that I use to decrease my use of bindable events by a little bit. I hate having to set up event instances in folders and all that. I've gone as far as to call bindables useless, which is not entirely true, but I've been using bindables very little through the use of modules. Plus, this system called observer, which I'm about to tell you about. Also, shout out to Next Eradimus. He was the one that brought this to me.
>
> **[0:24] Pattern concept and setup**
>
> `[0:24]` In the description, there's going to be a website that has info about what observers are. According to this website, an observer is a behavioral design pattern that lets you define a subscription mechanism to notify multiple objects about any events that happen to the object they're observing. It may sound fancy and complex, but it's really easier than it seems. I'll show you how this looks in studio and then proceed to explain it further. In this place, I got three scripts. The main one is the observer module, and then we have two other scripts, emitter and subscriber. The last two use the main observer module. So, what's going on?
>
> **[0:52] Implementing subscribers**
>
> `[0:53]` Let's go to the subscriber script first. This script uses the observer module and subscribes to an event called test event. This means that it starts listening or waiting for this event to happen, for this event to be emitted. When this event happens or is emitted, this function right here will run. Payload is the argument you send. This is similar to how bindable events work. You assign code for when something happens. The only difference here is that in this case, we're not using bindable events. That's how it look if I were to use bindable events instead of an observer. The editor is going to put an image on screen or something. So, that's how we assign code to it. Now,
>
> **[1:26] Emitting event signals**
>
> `[1:27]` how do we emit or notify the system when this action happens? We go to our emitter script. The crucial line of code here is this one. Observer.Emit will have two arguments. The first one, test event, the second one, test argument. That's what notifies the system that the action has happened. If I were using bindable events, it'd look like this. I like comparing the observer to bindable events because they work similarly, but instead of using bindable events, everything is being handled by one module, which is the observer module.
>
> **[1:54] Module structure and types**
>
> `[1:54]` Essentially, the job of the observer module is to act as a storage of functions that we can call later. When you subscribe to an event, it creates an event if not already created, and places the function assigned to it with a specific ID inside the table assigned to that event. Needless to say, the management of how all of this happens also takes place inside the observer module. At the top, I created a type, so it's easier to use the module. It just tells you what exactly the observer subscription table is supposed to have. We'll have event, the name of the event the subscription table is assigned to, callback, the function of what's supposed [music] to happen when the event gets fired, ID, the ID of the subscription. All of these got to be separate so that we can later accurately remove subscriptions. And last but not least, we got disconnect, which is just what removes the event. And this is a function. And if this doesn't make sense, don't worry about it. You'll understand it as you watch the video. All of this gets set up in the helper function called get subscription config. This just returns the subscription table kind of set up for us. Moving on to the
>
> **[2:50] Core logic functions**
>
> `[2:50]` main functions, we have five of them. First one being create event. This just makes a table with the event name as its index in the events table, which is just one of the variables we created at the top. Then we have remove event. It's another simple function that just turns an index's value of the events table to nil, so that it gets deleted. Then we have subscribe, which is one of the most important ones. It searches for the event in the events table, and if it's not found, it creates a new event. This makes it so that we don't have to call create event every time we want to subscribe to an event. It also creates this. Then we increment the subscription counts to one if we didn't pass a specific subscription ID we want this to have. And we set up the subscription ID to the total of the new total normal IDs that have been called. This with the word normal before it. This is so that normal created IDs and custom created IDs can never have the same IDs. This other condition checks if there is a subscription ID argument and it's not already taken in the event storage. If this is true, then we make the subscription ID equal to the subscription ID with the word custom before it. That last condition just checks if it already exist, throws a warning and returns. Lastly, we get a
>
> `[3:51]` subscriptions [music] configuration table using our helper function. We're passing the callback function and the ID, and we're returning this configuration table in the end. That's what's going to let you disconnect the subscription. If you don't do that, well, then you won't be able to disconnect the subscription, which can lead to memory leaks. Another very important function that the observer has is unsubscribe, which searches for the event name and the ID assigned to the subscription. And when it finds it, it turns that value to nil. Remember, that's what our helper function get subscription config uses to cancel the subscription on disconnect. The last main function we have to cover is emit,
>
> **[4:22] Event emission mechanism**
>
> `[4:23]` which is another very important function. It takes two arguments. The first one being event name, which is what event you're trying to subscribe to, and second one being payload, which is the argument you might want to pass to the functions when this event gets emitted. You can pass in one value of any type, or if you need multiple, just pass in an array or a table with whatever you need inside it. Anyway, this just verifies that the event exists, and if it does, it iterates through all its keys, going through every subscription table that's currently inside it, and it calls the callback function of every single subscription table and passes the payload [music] as the argument. I know that was a lot to take in, but if you need to rewatch that last thing I said, >> [music] >> rewatch it. This is very important. That's the observer module for you. All of these functions together are what let us use the observer system. [music]
>
> **[5:04] Testing and conclusion**
>
> `[5:04]` We're going to go back to our two normal scripts now. Subscriber subscribes to a specific event and assigns the [music] callback function. Emitter emits the event, and we have our argument here, test argument. All functions will have this [music] as your payload. And now, as we test, we'll realize that the callback will only happen when we emit the event. So, we wait a little bit, and we get the print from our callback function. You can use this instead of bindable events if you're like me and you absolutely despise having to create separate folders to hold your bindables and having to create every single bindable [music] event instance one by one and then coding them. In my eyes, this is simpler to use once [music] you have it set up. You could use this to replace everything a bindable event is used for, but pending on the setup and the amount of time you have on your hands, it might be better not to use this sometimes. Those are some very specific cases that might need their own video. That's just been my experience. In any case, keep leveling up, bro. Be safe, and I'll see you when I see you. Peace. >> [music]
