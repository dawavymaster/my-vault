> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "How Server Authority works on Roblox"
tags: [source/youtube, type/system, lesson/video, reference, topic-roblox-api, topic-physics, topic-scripting-luau]
creator: "Roblox Creators"
channel: "@RobloxCreators"
platform: youtube
url: https://www.youtube.com/watch?v=hb14MxhZiOU
video_id: "hb14MxhZiOU"
original_title: "How Server Authority works on Roblox"
date: 2026-07-08
duration: "14:21"
duration_seconds: 861
views: 59985
likes: 2839
comments: 645
chapters: 6
quality: keep
quality_score: 19.2
stale_risk: false
transcript_source: youtube auto-captions
api_checked: 2026-10-24
reviewed: 2026-10-24
---

# How Server Authority works on Roblox

From [[@RobloxCreators Profile]] · [Watch on YouTube](https://www.youtube.com/watch?v=hb14MxhZiOU) · 2026-07-08 · 14:21 · 59,985 views · 2,839 likes

> Reviewed 2026-10-24: recent (under 6 months old). APIs checked against the Creator Docs; see **API check** below.

![[robloxcreators-hb14MxhZiOU-02_00034s_what-is-it.jpg|480]]

## Summary

Duck interviews Jason, a senior engineer at Roblox, about **server authority**, Roblox's version of the AAA rollback / client-side-prediction netcode.

- **Classic Roblox:** clients own their character's position and velocity (and physics via network ownership), so speed, fly and super-jump hacks work.
- **Server authority:** the server runs the real simulation from players' **inputs only**. It ignores claimed positions, and your client **predicts** your own actions instantly so there's no 100 ms input lag.
- Other players are always slightly in the past. When a remote action arrives late (another player kicking a ball), the jump is hidden with a simple **lerp smoothing**.

The demos show:
- hacks that silently do nothing;
- two players smoothly sharing a seesaw and pushing a block (impossible under network ownership);
- a ball kicked server-side with noticeable lag;
- the same ball with prediction, with smoothing on and off.

The open-source templates include city, racing and FPS.

## Key steps

1. Understand the trade-off: plain server-side logic is secure but laggy, and client-owned logic is responsive but hackable. Prediction plus server authority gives both.
2. Turn it on with **Workspace.AuthorityMode = Server**. See [[YouTube - RobloxCreators - How to start using Server Authority on Roblox]] for the scripting side.
3. Expect **mispredictions**. When the server disagrees, the client rolls back and re-simulates, so the core logic must be deterministic and live in simulation-bound code.
4. Accept that remote players are shown in the past. Use smoothing (interpolation) rather than fighting latency.
5. Network ownership tricks for shared physics objects become unnecessary under server authority.

## Code and settings

| Concept | What it means in practice |
|---|---|
| Client-side prediction | Your client simulates your input immediately, and the server confirms it |
| Rollback / resimulation | On mismatch, rewind to the server frame and replay inputs |
| Smoothing | Lerp from the shown position to the corrected one to hide pops |
| Network ownership (legacy) | Client-owned physics, responsive but trustable only for cosmetics |

## API check (Creator Docs, 2026-10-24)

- `Workspace.AuthorityMode` is current. The docs describe prediction, rollback/resimulation and mispredictions, and list `RunService:BindToSimulation()` and `RunService:SetPredictionMode()` for control.
- `BasePart:SetNetworkOwner()` still exists for the classic model.

## Chapters

- [0:00](https://www.youtube.com/watch?v=hb14MxhZiOU&t=0s) Introduction
- [0:26](https://www.youtube.com/watch?v=hb14MxhZiOU&t=26s) What is it
- [2:06](https://www.youtube.com/watch?v=hb14MxhZiOU&t=126s) Before Server Authority
- [5:15](https://www.youtube.com/watch?v=hb14MxhZiOU&t=315s) After Server Authority
- [7:31](https://www.youtube.com/watch?v=hb14MxhZiOU&t=451s) How prediction works
- [11:06](https://www.youtube.com/watch?v=hb14MxhZiOU&t=666s) Smoothing

## Keyframes

![[robloxcreators-hb14MxhZiOU-02_00034s_what-is-it.jpg|360]]
[0:34](https://www.youtube.com/watch?v=hb14MxhZiOU&t=34s)

![[robloxcreators-hb14MxhZiOU-03_00134s_before-server-authority.jpg|360]]
[2:14](https://www.youtube.com/watch?v=hb14MxhZiOU&t=134s)

![[robloxcreators-hb14MxhZiOU-04_00323s_after-server-authority.jpg|360]]
[5:23](https://www.youtube.com/watch?v=hb14MxhZiOU&t=323s)

![[robloxcreators-hb14MxhZiOU-05_00459s_how-prediction-works.jpg|360]]
[7:39](https://www.youtube.com/watch?v=hb14MxhZiOU&t=459s)

![[robloxcreators-hb14MxhZiOU-06_00674s_smoothing.jpg|360]]
[11:14](https://www.youtube.com/watch?v=hb14MxhZiOU&t=674s)

## Related

- Channel: [[@RobloxCreators Profile]]
- [[YouTube - RobloxCreators - How to start using Server Authority on Roblox]]
- [[YouTube - RobloxCreators - How client-server architecture works on Roblox]]
- Skill - Networking and Client-Server
- Skill - Security and Anti-Exploit
- Guide - RemoteEvent Security and Server Validation

> [!note]- Full transcript
> _YouTube auto-captions, lightly cleaned (repeated caption lines and [music] or speaker markers removed). Expect mis-hearings, e.g. "Lewis"/"Lua" for Luau and "roll.com" for roblox.com._
>
> **[0:00](https://www.youtube.com/watch?v=hb14MxhZiOU&t=0s) Introduction**
>
> Hey there, I'm Ducks Yellow and in this video I'm interviewing Jason, a senior software engineer at Roblox about server authority. We're going to be talking about what it is, how it works, why it's important, and how it impacts the types of games you can make on the platform. So Jason, everyone's experienced lag or hacks to some extent on Roblox, but you've been working on a fix that addresses that specifically called
>
> **[0:26](https://www.youtube.com/watch?v=hb14MxhZiOU&t=26s) What is it**
>
> server authority. What is it like? TLDDR, like simple English. Yeah. Yeah. So, when we say server authority in Roblox, what we're really talking about is being able to run your game purely on the server while hiding all the latency that that usually creates. We've done that using something called client side prediction. Now, this can get pretty complicated, but we can sum it up like this. When you play a Roblox game like this city template, it lives on a Roblox server somewhere, and you're playing a copy of it on your computer. We call your computer the client. Now, depending on a bunch of factors, like how good your internet is, how far you are away from the server, stuff that you do on your client, it's going to take a little while to get to the internet and make it to the Roblox computer. So, for example, if one of the players is sending data that they're flying or they're running too fast or jumping too high, the server totally ignores that.
>
> It only processes their inputs like their joystick, their WD, and then the server authoritatively simulates the next frame of what's happened. Now, normally when you would do that naively, if you just run the character on the server, but you're pressing inputs on your keyboard, you're going to press W and it's going to take 100 milliseconds before your guy moves. That's going to feel horrible. So, we've introduced this thing called client side prediction, which allows your computer to instantaneously simulate the result of your input. So, that's server authority at a high level. And it's not brand new technology. This is kind of the industry standard for AAA competitive gaming. Gamers might know it as like rollback net code, client side prediction. If you ever played a AAA game and your character gets stuck, you know, maybe your Wi-Fi drops out for a second, you can't move. Yeah, that's this system in action.
>
> Like your inputs aren't making it to the server, you can't actually go anywhere. And what's new about this is we're bringing this to Roblox. And the reason that this is so important is that now we can create more competitive games and we can have higher fidelity physics interactions between
>
> **[2:06](https://www.youtube.com/watch?v=hb14MxhZiOU&t=126s) Before Server Authority**
>
> players. So that's awesome. But before this update, like Roblox was still a thing. Roblox existed. What was the old model of Roblox like so that we can have a better perspective of just how transformative this is? Right. So, classic Roblox, we allowed the clients, the the users to tell us where their humanoid was. The the users had full control over their position and velocity. So, they could lie to us. They could say, "Hey, I'm actually over here. I'm a thousand meters in the sky. I'm running too fast. I'm jumping too high." Yeah. We gave the clients a lot of control over their own character and players have been abusing that for a long time. Okay, so check out this demo. I got a game here that we can actually cheat in. [laughter] Everybody loves cheating. This is like classic Roblox and I've actually built cheats into the game. So, if you press C, there's just a little cheat menu in the bottom right and you can turn on speed hack [laughter] and you can just run way too fast.
>
> Speed hack on. Hey, there you go. And now you're zipping around and I can super jump. Okay. Yeah. Hey, there you go. Also, hacking is bad. Don't hack. This is just to show what it's like on our like if you were hacking, this is what it would look like. Don't hack. Okay. Yeah. And in like in like classic Roblox, like creators have been in a cat and mouse game trying to stop people from doing this. Um, you know, at the fundamental level, users can kind of always lie about where their character is, and it's really hard to stop them. And now with server authority, we've totally locked that down. It's like not it's a thing of the past. You can't speed hack or fly hack in Roblox with server authority on. That's a pretty big claim. Like objectively, like you like I hard stop, like it's patched out. You're only telling the server your what keys you're pressing. You're not you're not telling them where you are anymore.
>
> The server is in full control of where your guy is. If we were playing this Roblox game together and we just wanted to have a little foot race from here to the end of the street. I won't hack. I'll turn this off. I'm I'm I'm a good Should I be the hacker? No. Should I be the hacker? I mean, it's it's it's your baby. Like, you've you've shown how you fix this. You can hack, right? Okay. Yeah, I'll do the hacking. Okay. So, let's say we're we're friends or we're we're playing together and we're playing this Roblox game and I'm like, "Hey, let's have a race from here to the end of the street." So, we started this cross crosswalk and we're going to race to the other one. Right. Okay. Okay. 3 2 1 go. Okay. Right. And I'm like, "Oh, maybe maybe you're winning. Maybe I let you think you're winning." But then I go in here, I turn on these speed hacks. Now I can run way faster than you. Yeah. And you're like, "What?
>
> What's going on?" Or maybe maybe you're used to that in Roblox. you players do that before, you know, I was kind of used to it. And as a creator, you know, like, hey, I can't make a a simple racing game. Like there's there's whole classes of games you can't make because people can kind of cheat this kind of thing. Yeah. So, with Server Authority, we've we've eliminated that class of cheats. We've got like control over the players position. They can't do that kind of stuff anymore. So, what would this So, this is this is before server authority. Yeah, this is the the model with server authority. Yeah. You turn this speed hack on, nothing happens. Maybe your hacked version of Roblox is like a little glitchy, but on the server it's perfectly smooth. And for everybody else, you look just perfectly smooth. No, no extra fast running, no high jumping, no fly hacking, none of that. Prove it. Let's check it out.
>
> Okay, you made a
>
> **[5:15](https://www.youtube.com/watch?v=hb14MxhZiOU&t=315s) After Server Authority**
>
> duplicate version of this. That is basically that was the old version, old Roblox. This is new Roblox as of today. As of this video is out, this is now like canonical new Roblox. Yeah, this is live. Um, you toggle one setting on the top of your workspace in Roblox Studio. And now all humanoid movement is going through this server authority system. And if I go into this game, I turn on the same speed hack. Yeah. It's a little I don't even see this the hack menu anymore. Like there's no hacking over here. I'm just playing the game. This is fine. Yeah. Like I I have my speed hacks on right now. Oh, you do? I I literally can't even tell. Yeah. Yeah. I be like, "All right, let's do the race again." And we can talk. And when I jump like I might you might as the hacker you might see like a glitch but you know that's your fault. You you tried to hack you tried to hack the game. You tried to hack the server already saying stop that.
>
> But for uh for everybody else you look crisp smooth. You can't you can't cheat in the foot race. Okay. So can you turn on your cheats and high jump for me? They're uh yeah I'm jumping. I'm high jumping. I'm trying to cheat. You're higher. I can't do it. No no no. The super jump is is huge. This is this is jump. Yeah. Yeah. I lit I literally can't even tell. your screen over here. What does it look like if you Does it like It's It's smooth. It It doesn't even work. Yeah. That's hilarious. Totally nice. Yeah. Okay. I mean, that's huge. Yeah. And there's more. [laughter] Okay. Check out Check out the Seesaw back here. Okay. Okay. So So same thing. Uh this is this is new and improved. This is server authority is on. We're just Hey, look. Physics. Seesaw. This is this is great. Oh my goodness. Okay. Maybe you're heavier than me. Oh, rude. [laughter] It's the inner tube, man. What can I say? Yeah.
>
> Yeah. Actually, let's check out this block, too. If we push this block around, I know it's like a tiny demo, but this is like something that you cannot do in classic Roblox. Two players cannot smoothly interact with one physics object. This looks like totally unimpressive and normal. It looks like what you'd expect. Yeah, this this looks like, yeah, sure, let's just mess around and push in the block. But like the you couldn't do this before. No, because in classic Roblox, creators will know, advanced creators will know, we had this thing called network owner. So, we actually gave people ownership, right? That's a whole section later.
>
> **[7:31](https://www.youtube.com/watch?v=hb14MxhZiOU&t=451s) How prediction works**
>
> Yeah, forgive my ignorance here. But we you can put stuff on the server already. Yeah. Right. So, that whole demo you showed of like, wow, look how great this is. It's you're not nobody can cheat. It's like, can't you already do that? Because it's called server authority. You can just put everything on the server and have it be secure. Yeah, you're right. you you can do that today. But the problem with that is now there's lag between the players, you know, pressing keys on their keyboard and seeing the result. For example, if you have a soccer ball that you can only kick on the server. Yeah. When a player goes and tries to kick it, the kick has to go all the way from their computer to the Roblox server, come all the way back before they see the ball move, that can take like a 100 milliseconds. And you can feel it as a gamer. You can feel that leg. Can we Can we go back to the old like legacy Roblox now and just like show that?
>
> Yeah. So, so which would mean it's technically secure, right? It just doesn't feel good. Yeah. Okay. I can put it on uh network owner server now. If you run up to this, if you run up to this soccer ball and you press E, you can kick it. Okay. Oh my gosh. Yeah. Can you tell? Can you feel the lag? I did feel a little bit. Yeah. So, we're actually in California. We have great internet here. And like gamers will know it as ping. How do you get rid of the lag while keeping it secure? So, we do this by we send your input to the server. And we touched on it earlier. We do something called client side prediction. Okay. What is that? So you press the jump button. Okay. And we also simultaneously the client will predict and show you the result of your jump. Show you your character jump. Got it. So I press jump. The client says you press the jump button. I don't know for sure, but I'm pretty confident I'm going to predict that because you press the jump button, you're going to jump.
>
> So I'm gonna immediately render that for you and have you see it on screen. That's right. And we call that prediction. We call that a predicted jump. Okay. Here's the X factor. The one thing that you can never predict is the other players. We don't know that they've pressed the space bar until, you know, 50, 70, or 100 milliseconds after they've pressed it. It's always slightly in the past. And we got a really cool demo here where I could show you this. Okay, so we're going to do a little jump contest. We're both going to jump at the exact same time and we're going to see what happens inside Roblox when we do that. Okay, you say 3 2 1 jump and we both hit the space bar at the exact same time. Okay, 3 2 1 jump. I win. I thought I won. Three, two, one, jump. I think I should go first. I literally three, two, one, jump. Okay, that was the We pressed it the exact same time and on my screen it looks like I jumped first.
>
> I It looks like I won by like a clear margin, right? So, who actually why who won? Why? It makes perfect sense. Okay, cuz on my computer, I get that spacebar input way before I get yours. So by the time I get the information that you've pressed jump, it's already in the past. It's already old. This is kind of just the core nature of the internet itself. Okay. So that means that every time I see you move and every time you see me move, we're like it's snapshots of the past. Yeah. And this is going to this is going to blow your mind a little bit here. This is also true in reality. Even across this table, [laughter] there is a slight time delay between when you move and when I see it. It's just over the internet. It's just the speed of light. It's just the speed of light speed of electrons or electricity or whatever happens in cables. It's the same thing, but just over the internet that information is going much further than across this table.
>
> That latency is kind of core inherent to the internet. And what we've built with server authority is ways for creators to kind of hide and work around that latency. How? Well, let's check out this
>
> **[11:06](https://www.youtube.com/watch?v=hb14MxhZiOU&t=666s) Smoothing**
>
> next demo. All right, Josh, look around. You see that soccer ball behind you? Go kick it. If you run up to it, you press E. Oh yeah, smooth. Awesome. Great. Like no lag. Now check out when I kick it. And actually, just real quick, press Z and open up this little menu and turn off smoothing so you can see the raw soccer ball when I kick it. Oh, there's a huge gap. You see how it kind of jumps forward there? Yeah. That's the exact same kind of thing as when we jumped. You get the information that I kicked the soccer ball. It's already like 100 milliseconds in the past. But it looks super smooth to you, right? Yeah, it looks super sus for me, but when you see when you see me kick, it kind of jumps 100 milliseconds forward. Yeah. If you kick it, it looks great. And when I kick it, it looks good for me, but you see it kind of jump ahead. Yeah. And that's the, you know, the speed of light. That's the cost of physics and multiplayer, whatever.
>
> Right. You have me turn smoothing off. But how does smoothing Yeah. fix it? So the the smoothing there, what it does is makes it smoother by just averaging it over time when it jumps a long distance. It just kind of smooths it out just with a really basic linear interpolate. Just a real simple just a real simple just a real simple linear. Okay. It's a really simple linear interpolation, alurp as it's known. And are you taking the future prediction of your client predicting what's going to happen when you press an input and then averaging that out from the information that the server had on the past? So you're averaging past server plus future prediction to simulate present smoothness. Yeah, exactly. It's just like, hey, the ball is way over here. We're and we last showed it over here. We're just going to like smoothly lurp as it's known from from the the last position to the new position.
>
> Just just to hide this little thing. It's actually called lurp. It's actually called lurp. If you just a little lurp, guys. Roblox lurp. Just a little Roblox lurp. Yeah. [laughter] So, we can't we can't technically ever be in the present at the same time, but we can look like we're in the present at the same time by alerting. It can feel like it. It can feel like it by averaging the future prediction with the past and future average with past equals smooth. Smooth. Yeah. Which we can call present, but it's really just smooth, right? So, that was really technical, really complicated. Yes. But you don't have to understand it perfectly to see the benefits of it. If you just turn it on in Roblox today, you get anti-cheat for free. And now we can run around. We can hit this soccer ball in this street without having to, you know, fully understand the intricacies of what's happening under the hood.
>
> All right. Hey, that's the video. Jason, any final words of wisdom? Any, you know, oh, hey, this is open source. You can go play this and poke around and see for yourself. Yeah, we've got this template open source. We've got more stuff. There's like a racing tempo temp template. There's a FPS template. If you just check out, if you just Google server 30 Roblox, you can see all the docs. You can start playing with it today. You can make like whole new classes of content in Roblox. And we're just getting started. We got lots of cool stuff coming to give creators the tools to make really cool stuff. Awesome. All right. Thanks everybody. Bye-bye.
