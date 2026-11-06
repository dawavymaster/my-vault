-- 314: the end-of-round MVP cutscene, VFX/cinematic overhaul (owner: "make the MVP cutscene better, create VFX yourself and make
-- non-mesh vfx, use eclipse, vfx forge, moon whatever you need"). Client-only: MatchScoreClient310 owns the camera, input and
-- HUD; this module builds the set and returns the camera for a scene time, so it also builds in Edit mode for previews.
-- (310 v2 kept in ServerStorage.UltimateBackups.MVPStage310_pre314; v1 in ServerStorage.Parked_1019.Rounds310.MVPStage310_v1.)
-- Every effect is spatial NON-MESH: ParticleEmitters (flipbooks), Beams, Trails, Attachments, lights, a Highlight and floor
-- surface graphics (SurfaceGui/Decal). Authored directly in the Forge/Eclipse output format (native instances + per-joint keys);
-- no plugin round-trip. Hidden carrier parts are invisible, CanCollide/CanQuery/CanTouch off. The podium/arena stay geometry
-- (set dressing). Textures: mvp314_* (made in Python/PIL, white on transparent, tinted here; no text), see T314 below.
-- Beats (scene time; the clip clock holds for a hit-stop on the landing, the camera and VFX keep running):
--   0      anticipation: darkness, a charging energy point on the podium (flare card + converging streaks + light),
--          the floor darkens where the hero will land; Flier: thin lightning wisps; the falling hero leaves a streak trail
--   impact arrival: Flier lightning strike (beam chain) / Heavy meteor fall + debris / Agile flip with limb trails; contact
--          flare, a 2-frame hero-tinted flash then a 2-frame impact frame (desaturated world, hero-colour silhouette),
--          energy column, two floor shockwave rings, a radial dust front (flipbook), spark arcs, glowing floor cracks
--          (clear in ~1.5 s), a scorch, one light flash, one camera impulse, bloom pulse; hit-stop 0.08-0.12 s
--   look   hold on the landing, the head lifts to the lens, embers, god rays wake behind the hero
--   coil   streaks converge on the chest, rays dim (the quiet before the release), the rim light builds
--   victory release: rim pop (Highlight), chest flare, radial sparks + stars, a chest-height halo ring, aura wisps start,
--          hand trails on the swing; the name banner wipes in on this beat
--   hold   confetti (flipbook, 2-4 colours), slow camera arc, aura + embers, settle
-- Camera: three shots, all from the hero's front-left (no axis crossing): low wide on the drop and landing -> medium on the
-- look/rise/coil -> low 3/4 hero shot for the release, then one continuous arc to the final hold. Letterbox bars.
-- ReducedFlashes: no flash/impact frame, steady lightning, lights and bloom capped low. EffectsQuality Low: no dust front,
-- debris, aura, haze, stars; fewer particles and confetti colours.
local RS=game:GetService("ReplicatedStorage")
local Lighting=game:GetService("Lighting")
local SC=RS:WaitForChild("SpiderCombat")
local Actors=require(SC:WaitForChild("CinematicActors104"))
local A=require(SC:WaitForChild("Arcade310"))
local Bank=require(SC:WaitForChild("Sound135")).Bank
local Catalog=require(SC:WaitForChild("HeroCatalog084"))
local Clips=require(SC:WaitForChild("MVPClips310"))
local TX=require(SC:WaitForChild("VFXTextures165"))
local S={END=5.6,SKIP_AFTER=1.5,REAL_END=5.9,ORIGIN=CFrame.new(24000,3100,52000)} -- scene time = real time (no slow motion)
-- 314 textures: C:\Users\hayks\AppData\Local\Temp\su310\mvp\mvp314_*.png (mvp314tools\make_textures.py). Beam/Trail strips run down
-- the image's vertical axis (top = Attachment0; measured in Studio), so bolt/ray/column are the transposed *_c files.
local T314={flare="rbxassetid://117221685019574",ring="rbxassetid://131222259915764",dust="rbxassetid://103919104529587",
 bolt={"rbxassetid://77390845059176","rbxassetid://133485022090695","rbxassetid://72994356817321"},
 spark="rbxassetid://133699921462467",ray="rbxassetid://132122818275071",column="rbxassetid://88559692893785",
 crack="rbxassetid://74179689631467",scorch="rbxassetid://90895289126074",confetti="rbxassetid://124425854039711",
 star="rbxassetid://110639079941767",wisp="rbxassetid://80543413871208"}
S.T314=T314
local PT=3.4 -- podium top (stage space)
local V3,rad=Vector3.new,math.rad
local FLIER={Superman=true,IronMan=true,Invincible=true,Homelander=true,Thragg=true,SuperboyPrime=true,GreenLantern=true,Goku=true,
 Vegeta=true,Sentry=true,SilverSurfer=true,Starfire=true,Supergirl=true,Shazam=true,BlackAdam=true,Storm=true,Thor=true,Magneto=true}
local HEAVY={Hulk=true,Thanos=true,Darkseid=true,Doomsday=true,Kratos=true,BattleBeast=true,Bane=true,Godzilla=true,Venom=true,
 Carnage=true,OptimusPrime=true,Bowser=true,DarthVader=true,Predator=true,Terminator=true,Ultron=true}
function S.Family(hero)
 local def=Catalog[hero]
 if HEAVY[hero]then return "Heavy"end
 if FLIER[hero]or def and(def.flight or def.flightToggle097)then return "Flier"end
 return "Agile"
end
function S.HeroName(hero)
 local def=Catalog[hero]
 local name=def and(def.display or def.name)or(hero=="SpiderMan"and "Spider-Man")or tostring(hero):gsub("(%l)(%u)","%1 %2")
 return string.upper(name)
end
function S.Color(data)
 if typeof(data.color)=="Color3"then return data.color end
 local def=Catalog[data.hero or ""];local a=def and def.accent
 if type(a)=="table"and a[1]then return Color3.fromRGB(a[1],a[2],a[3])end
 return A.C.gold
end
-- 314: no slow motion (owner: fast punchy beats with hit-stops). Kept for MatchScoreClient310, which scales dt by it.
function S.Speed()return 1 end
local HITSTOP={Flier=.1,Heavy=.12,Agile=.08}
local SHAKE={Flier=.22,Heavy=.32,Agile=.14}
local function smooth(u)u=math.clamp(u,0,1);return u*u*(3-2*u)end
local function ramp(a,b,t)return smooth((t-a)/(b-a))end
local function lerp(a,b,u)return a+(b-a)*u end
-- RosterMotion's monotone cubic Hermite (valueAt), per axis; "q" = ease-in segment, "l" = linear
local function sampleTrack(track,t)
 local n=#track
 if t<=track[1][1]then local r=track[1];return r[2],r[3],r[4]end
 if t>=track[n][1]then local r=track[n];return r[2],r[3],r[4]end
 local lo,hi=1,n -- binary search (the 314 clips are baked at 30 fps)
 while hi-lo>1 do local mid=(lo+hi)//2;if track[mid][1]<t then lo=mid else hi=mid end end
 local i=lo
 local a,b=track[i],track[i+1];local span=b[1]-a[1];local u=(t-a[1])/span
 local out={0,0,0}
 for axis=2,4 do
  local va,vb=a[axis],b[axis]
  if a[5]=="l"then out[axis-1]=va+(vb-va)*u
  elseif a[5]=="q"then out[axis-1]=va+(vb-va)*u*u
  else
   local slope=(vb-va)/span;local m0,m1=0,0
   if slope~=0 then
    if i>1 then local p=track[i-1];m0=(vb-p[axis])/(b[1]-p[1])end
    if i+1<n then local q=track[i+2];m1=(q[axis]-va)/(q[1]-a[1])end
    m0=m0*slope<=0 and 0 or math.sign(slope)*math.min(math.abs(m0),math.abs(slope)*3)
    m1=m1*slope<=0 and 0 or math.sign(slope)*math.min(math.abs(m1),math.abs(slope)*3)
   end
   local u2,u3=u*u,u*u*u
   out[axis-1]=(2*u3-3*u2+1)*va+(u3-2*u2+u)*span*m0+(-2*u3+3*u2)*vb+(u3-u2)*span*m1
  end
 end
 return out[1],out[2],out[3]
end
local MOTOR={Root="RootJoint",Neck="Neck",Right="Right Shoulder",Left="Left Shoulder",RLeg="Right Hip",LLeg="Left Hip"}
local GAP={Right=V3(.12,0,0),Left=V3(-.12,0,0)} -- the house shoulder gap (RosterMotion keeps ~.19)
local function clipPose(tracks,t,s,breath)
 local motors={}
 for j,motor in MOTOR do
  local rx,ry,rz=sampleTrack(tracks[j],t)
  local cf=CFrame.Angles(rad(rx),rad(ry),rad(rz))
  if j=="Root"then local x,y,z=sampleTrack(tracks.Pos,t);cf=CFrame.new(x*s,(y+breath*.02)*s,z*s)*cf*CFrame.Angles(rad(breath*1.2),0,0)
  elseif GAP[j]then cf=CFrame.new(GAP[j]*s)*cf end
  motors[motor]=cf
 end
 return motors
end
S.SampleTrack=sampleTrack
local function new(class,props,parent)local o=Instance.new(class);for k,v in props do o[k]=v end;o.Parent=parent;return o end
local function part(props,parent)
 local p=new("Part",{Anchored=true,CanCollide=false,CanQuery=false,CanTouch=false,CastShadow=false,Material=Enum.Material.SmoothPlastic,
  TopSurface=Enum.SurfaceType.Smooth,BottomSurface=Enum.SurfaceType.Smooth},nil)
 for k,v in props do p[k]=v end;p.Parent=parent;return p
end
local function kp(t,v)return NumberSequenceKeypoint.new(t,v)end
local NS,CS,NR=NumberSequence.new,ColorSequence.new,NumberRange.new
local E=Enum
local Scene={};Scene.__index=Scene
-- data = the MVP310 payload {model, name, username, hero, points, kos, assists, bot, team, color}
-- opts = {gui = ScreenGui for the banner, reduced = ReducedFlashes, low = low effects, shake = camera shake, silent = no sound}
function S.new(data,opts)
 opts=opts or {}
 local self=setmetatable({data=data,opts=opts,fired={}},Scene)
 local ok,err=xpcall(function()self:_build()end,debug.traceback)
 if not ok then self:Destroy();error(err)end
 return self
end
function Scene:_set(o,k,v) -- write a property only when it changes (Update runs every frame)
 if o[k]~=v then o[k]=v end
end
function Scene:_build()
 local data,opts=self.data,self.opts
 local O=S.ORIGIN;self.O=O
 local C=A.C
 local low,reduced=opts.low,opts.reduced
 self.family=S.Family(data.hero or "");self.tracks=Clips.tracks[self.family];self.ev=Clips.events[self.family]
 self.hs=HITSTOP[self.family]or .1
 local col=S.Color(data);self.col=col
 local hot=col:Lerp(Color3.new(1,1,1),.45);self.hot=hot -- bright core tint, never pure white
 local f=new("Folder",{Name="MVPStage310"},workspace);self.folder=f
 -- set dressing (geometry): glossy floor, 18 wall panels with thin light strips, ceiling, a three-tier podium with trims
 part({Name="Floor",Shape=E.PartType.Cylinder,Size=V3(1,152,152),CFrame=O*CFrame.new(0,-.5,0)*CFrame.Angles(0,0,math.pi/2),Color=C.ink},f)
 for i=0,17 do
  local a=rad(i*20);local pos=V3(math.sin(a)*72,30,math.cos(a)*72)
  local cf=O*CFrame.lookAt(pos,V3(0,30,0))
  part({Name="Wall",Size=V3(26.2,62,2),CFrame=cf,Color=C.ink,Material=E.Material.Metal},f)
  if i%2==0 then part({Name="Strip",Size=V3(.25,56,.25),CFrame=cf*CFrame.new(0,0,-1.2),Color=i%6==0 and col or C.cyan,Material=E.Material.Neon,Transparency=.62},f)end
 end
 part({Name="Ceiling",Size=V3(160,2,160),CFrame=O*CFrame.new(0,62,0),Color=C.deeper},f)
 local function disc(name,r,h,y,color,mat,tr)
  return part({Name=name,Shape=E.PartType.Cylinder,Size=V3(h,r*2,r*2),CFrame=O*CFrame.new(0,y,0)*CFrame.Angles(0,0,math.pi/2),
   Color=color,Material=mat or E.Material.SmoothPlastic,Transparency=tr or 0},f)
 end
 disc("PodiumBase",7.5,1.6,.8,C.deeper,E.Material.Metal)
 disc("PodiumTrim1",7.56,.12,1.55,C.cyan,E.Material.Neon)
 disc("PodiumMid",6,1.4,2.3,C.frame,E.Material.Metal)
 disc("PodiumTrim2",6.05,.1,2.95,col,E.Material.Neon)
 local top=disc("PodiumTop",5,.4,3.2,C.stripe,E.Material.Metal)
 -- floor graphics (non-mesh glow, LightInfluence 0): two light rings around the podium + a soft pool under the hero
 local function floorGfx(name,size,y,img,color,tr,bright)
  local p=part({Name=name,Size=V3(size,.05,size),Transparency=1,CFrame=O*CFrame.new(0,y,0)},f)
  local g=new("SurfaceGui",{Face=E.NormalId.Top,LightInfluence=0,Brightness=bright or 1,SizingMode=E.SurfaceGuiSizingMode.PixelsPerStud,PixelsPerStud=16},p)
  return new("ImageLabel",{BackgroundTransparency=1,Size=UDim2.fromScale(1,1),Image=img,ImageColor3=color,ImageTransparency=tr},g),g
 end
 floorGfx("FloorRing",58,.03,T314.ring,C.cyan,.8)
 self.pool=floorGfx("TopPool",10,PT+.02,T314.flare,col,.82,1)
 -- actor: double of the server's copy, measured at rest for its feet and height
 self.base=O*CFrame.new(0,PT+3,0) -- faces -Z (the camera side)
 self.s,self.H=1,5.2
 if typeof(data.model)=="Instance"and data.model:FindFirstChild("HumanoidRootPart")then self.actor=Actors.new(data.model,f)end
 if self.actor then
  local m=self.actor.model
  self.actor:Pose(self.base,{})
  local lo,hi=math.huge,-math.huge
  for _,n in {"Right Leg","Left Leg"}do local leg=m:FindFirstChild(n);if leg then lo=math.min(lo,leg.Position.Y-leg.Size.Y/2)end end
  local head=m:FindFirstChild("Head");if head then hi=head.Position.Y+head.Size.Y/2 end
  if lo<math.huge then
   local ground=self.base.Position.Y-lo
   self.s=math.clamp(ground/3,.4,3);self.base=O*CFrame.new(0,PT+ground,0)
   if hi>-math.huge then self.H=math.clamp(hi-lo,3,18)end
  end
  self.torso=m:FindFirstChild("Torso");self.head=m:FindFirstChild("Head")
 end
 local H,s=self.H,self.s
 -- lights: warm key spot from the front, rim behind in the signature colour, cool fill
 local key=part({Name="Key",Size=Vector3.one,Transparency=1,CFrame=O*CFrame.lookAt(V3(0,34,-12),V3(0,PT+H*.6,0))},f)
 self.key=new("SpotLight",{Face=E.NormalId.Front,Angle=30,Range=70,Brightness=1.2,Color=Color3.fromRGB(255,238,210),Shadows=true},key)
 local hubP=part({Name="RayHub",Size=Vector3.one,Transparency=1,CFrame=O*CFrame.new(0,PT+H*.68,7)},f);self.rayHub=hubP
 self.rim=new("PointLight",{Color=col,Range=18,Brightness=1.2},hubP)
 local fill=part({Name="Fill",Size=Vector3.one,Transparency=1,CFrame=O*CFrame.new(0,PT+H*.7,-9)},f)
 new("PointLight",{Color=Color3.fromRGB(190,215,255),Range=14,Brightness=.9},fill)
 -- god rays behind the winner (Beams, textured cards, camera-facing), wake at the landing, flare on the release
 local a0=new("Attachment",{Name="Hub"},hubP)
 self.rays={}
 for i=1,low and 8 or 12 do
  local a1=new("Attachment",{Name="Ray"..i},hubP)
  local b=new("Beam",{Attachment0=a0,Attachment1=a1,FaceCamera=true,Segments=1,Width0=.8,Width1=i%2==0 and 9 or 14,LightEmission=1,LightInfluence=0,
   Texture=T314.ray,TextureMode=E.TextureMode.Stretch,Color=CS(i%3==0 and C.cyan or col),Brightness=1.6,Transparency=NS(1),Enabled=false},hubP)
  table.insert(self.rays,{a=a1,b=b,angle=rad(i*(360/(low and 8 or 12))+(i%2)*9),len=i%2==0 and 52 or 70})
 end
 -- carriers: one invisible anchored hub on the landing spot; every effect hangs off Attachments
 local land=O*CFrame.new(0,PT,0)
 local hub=part({Name="FX314",Size=Vector3.one,Transparency=1,CFrame=land},f);self.hub=hub
 local function att(name,pos,parent)return new("Attachment",{Name=name,Position=pos or V3()},parent or hub)end
 local function emitter(parent,props)
  local e=new("ParticleEmitter",{Rate=0,LightInfluence=0,Enabled=true},parent)
  for k,v in props do e[k]=v end;return e
 end
 local function carrier(name,cf,size)return part({Name=name,Size=size or Vector3.one,Transparency=1,CFrame=cf},f)end
 -- anticipation: charging point (a camera-facing flare card on two attachments), converging streaks, light
 self.cardA=att("Card0",V3(0,1.4,0));self.cardB=att("Card1",V3(0,1.4,0))
 self.card=new("Beam",{Attachment0=self.cardA,Attachment1=self.cardB,FaceCamera=true,Segments=1,Width0=0,Width1=0,Texture=T314.flare,
  TextureMode=E.TextureMode.Stretch,LightEmission=1,LightInfluence=0,Brightness=reduced and 1.5 or 3,Color=CS(hot),Transparency=NS(0)},hub)
 self.shell=carrier("Gather",land*CFrame.new(0,1.4,0),V3(9,9,9))
 self.gather=emitter(self.shell,{Texture=T314.spark,Shape=E.ParticleEmitterShape.Sphere,ShapeStyle=E.ParticleEmitterShapeStyle.Surface,
  ShapeInOut=E.ParticleEmitterShapeInOut.Inward,Speed=NR(9,13),Lifetime=NR(.36,.44),Orientation=E.ParticleOrientation.VelocityParallel,
  LightEmission=1,Color=CS(col,hot),Size=NS({kp(0,.15),kp(.5,.35),kp(1,.06)}),Squash=NS(1.2),Transparency=NS({kp(0,1),kp(.25,.15),kp(1,.7)})})
 self.chargeLight=new("PointLight",{Color=col,Range=12,Brightness=0},self.shell)
 -- lightning (Flier): a 4-beam trunk sky -> landing with seeded mid points, two thin dimmer branches
 self.boltAtt={}
 local sky=V3(3,60,2)
 for i=0,4 do self.boltAtt[i]=att("Bolt"..i,sky:Lerp(V3(0,1.1,0),i/4))end
 self.bolts={}
 for i=1,4 do
  self.bolts[i]=new("Beam",{Attachment0=self.boltAtt[i-1],Attachment1=self.boltAtt[i],Texture=T314.bolt[(i-1)%3+1],TextureMode=E.TextureMode.Wrap,TextureLength=58,
   FaceCamera=true,Segments=2,Width0=11,Width1=11,LightEmission=1,LightInfluence=0,Brightness=reduced and 2 or 4,Color=CS(hot),Transparency=NS(0),Enabled=false},hub)
 end
 self.brAtt={att("Br1"),att("Br2")};self.branches={}
 for i=1,2 do
  self.branches[i]=new("Beam",{Attachment0=self.boltAtt[i],Attachment1=self.brAtt[i],Texture=T314.bolt[i+1],TextureMode=E.TextureMode.Wrap,TextureLength=40,FaceCamera=true,
   Segments=2,Width0=7,Width1=4,LightEmission=1,LightInfluence=0,Brightness=2,Color=CS(col),Transparency=NS(.35),Enabled=false},hub)
 end
 self.boltSeed=-1
 -- energy column: a scrolling core beam and a soft glow beam, floor -> 46 studs up
 local c0,c1=att("Col0",V3(0,0,0)),att("Col1",V3(0,46,0))
 self.colCore=new("Beam",{Attachment0=c0,Attachment1=c1,Texture=T314.column,TextureMode=E.TextureMode.Wrap,TextureLength=9,TextureSpeed=2.5,FaceCamera=true,
  Segments=4,Width0=0,Width1=0,LightEmission=1,LightInfluence=0,Brightness=2.5,Color=CS(hot,col),Transparency=NS({kp(0,0),kp(.6,.15),kp(1,1)}),Enabled=false},hub)
 self.colGlow=new("Beam",{Attachment0=c0,Attachment1=c1,Texture=T314.ray,TextureMode=E.TextureMode.Stretch,FaceCamera=true,Segments=2,Width0=0,Width1=0,
  LightEmission=1,LightInfluence=0,Brightness=1.5,Color=CS(col),Transparency=NS(.45),Enabled=false},hub)
 -- contact flare, floor shockwave rings (flat particles), a halo ring for the release, sparks, dust front, debris
 self.flare=emitter(att("Flare",V3(0,1.3,0)),{Texture=T314.flare,Lifetime=NR(.2),Speed=NR(0),LightEmission=1,Color=CS(hot),ZOffset=2,
  Size=NS({kp(0,reduced and 3 or 5),kp(.3,reduced and 6 or 10),kp(1,reduced and 7 or 12)}),Transparency=NS({kp(0,reduced and .35 or 0),kp(.4,.3),kp(1,1)}),Rotation=NR(-8,8)})
 local ringA,floorA=att("Ring",V3(0,.15,0)),att("FloorRing",V3(0,-PT+.15,0)) -- podium top / arena floor (rings never hang over an edge)
 local flat={Texture=T314.ring,Orientation=E.ParticleOrientation.VelocityPerpendicular,EmissionDirection=E.NormalId.Top,Speed=NR(.01),LightEmission=1}
 local function ringEmitter(parent,extra)local p={};for k,v in flat do p[k]=v end;for k,v in extra do p[k]=v end;return emitter(parent,p)end
 self.ringFast=ringEmitter(ringA,{Lifetime=NR(.3),Color=CS(hot,col),Size=NS({kp(0,1),kp(.4,5),kp(1,6.2)}),Transparency=NS({kp(0,0),kp(.55,.35),kp(1,1)}),ZOffset=.3})
 self.ringWide=ringEmitter(floorA,{Lifetime=NR(.75),Color=CS(hot,col),Size=NS({kp(0,9.6),kp(.4,20),kp(1,28)}),Transparency=NS({kp(0,.45),kp(.5,.65),kp(1,1)})})
 self.haloA=att("Halo",V3(0,H*.55,0))
 self.halo=ringEmitter(self.haloA,{Lifetime=NR(.45),Color=CS(hot,col),Size=NS({kp(0,1),kp(.4,5),kp(1,7.5)}),Transparency=NS({kp(0,.1),kp(.6,.45),kp(1,1)})})
 self.sparks=emitter(att("Sparks",V3(0,.5,0)),{Texture=T314.spark,Orientation=E.ParticleOrientation.VelocityParallel,EmissionDirection=E.NormalId.Top,
  SpreadAngle=Vector2.new(68,68),Speed=NR(24,46),Drag=2.2,Acceleration=V3(0,-40,0),Lifetime=NR(.35,.75),LightEmission=1,Color=CS(hot,col),
  Size=NS({kp(0,.6),kp(1,.12)}),Squash=NS(1.4),Transparency=NS({kp(0,0),kp(.7,.2),kp(1,1)})})
 self.dustA=att("Dust",V3(0,.5,0))
 self.dust=emitter(self.dustA,{Texture=T314.dust,FlipbookLayout=E.ParticleFlipbookLayout.Grid4x4,FlipbookMode=E.ParticleFlipbookMode.OneShot,
  Lifetime=NR(.8,1.1),Speed=NR(5,8),Drag=4,EmissionDirection=E.NormalId.Front,SpreadAngle=Vector2.new(8,5),Acceleration=V3(0,.6,0),
  LightEmission=.04,LightInfluence=.45,Color=CS(Color3.fromRGB(128,134,150)),Size=NS({kp(0,.8),kp(1,3)}),Transparency=NS({kp(0,.55),kp(1,.75)}),
  Rotation=NR(0,360),RotSpeed=NR(-40,40)})
 self.floorDustA=att("FloorDust",V3(0,-PT+.5,0))
 self.floorDust=self.dust:Clone();self.floorDust.Speed=NR(12,19);self.floorDust.Drag=2.6;self.floorDust.Lifetime=NR(.9,1.4)
 self.floorDust.Size=NS({kp(0,1.8),kp(1,5.4)});self.floorDust.Transparency=NS({kp(0,.15),kp(1,.5)});self.floorDust.Color=CS(Color3.fromRGB(170,176,192));self.floorDust.Parent=self.floorDustA
 self.debris=emitter(att("Debris",V3(0,.4,0)),{Texture=TX.rocks,EmissionDirection=E.NormalId.Top,SpreadAngle=Vector2.new(55,55),Speed=NR(14,26),
  Acceleration=V3(0,-55,0),Lifetime=NR(.7,1.1),LightEmission=0,LightInfluence=1,Color=CS(Color3.fromRGB(70,74,88)),Size=NS({kp(0,.45),kp(1,.3)}),
  Rotation=NR(0,360),RotSpeed=NR(-300,300)})
 -- glowing floor cracks (LightInfluence 0 surface graphic, clears fast) + the scorch it leaves (Decal)
 local crackP=carrier("Crack",land*CFrame.new(0,.03,0),V3(10,.05,10))
 local cg=new("SurfaceGui",{Face=E.NormalId.Top,LightInfluence=0,Brightness=reduced and 1 or 1.6,SizingMode=E.SurfaceGuiSizingMode.PixelsPerStud,PixelsPerStud=40},crackP)
 self.crack=new("ImageLabel",{BackgroundTransparency=1,Size=UDim2.fromScale(1,1),Image=T314.crack,ImageColor3=col,ImageTransparency=1},cg)
 self.scorch=new("Decal",{Face=E.NormalId.Top,Texture=T314.scorch,Transparency=1},crackP)
 self.flashLight=new("PointLight",{Color=col,Range=24,Brightness=0},crackP)
 -- release: radial sparks + stars from the chest, aura wisps (box volume that follows the torso)
 self.burstP=carrier("Burst",land*CFrame.new(0,H*.55,0),V3(2.5,3,2.5)*s)
 self.release=emitter(self.burstP,{Texture=T314.spark,Shape=E.ParticleEmitterShape.Sphere,ShapeInOut=E.ParticleEmitterShapeInOut.Outward,
  Speed=NR(18,30),Drag=4,Orientation=E.ParticleOrientation.VelocityParallel,Lifetime=NR(.3,.55),LightEmission=1,Color=CS(hot,col),
  Size=NS({kp(0,.5),kp(1,.1)}),Squash=NS(1.2),Transparency=NS({kp(0,0),kp(1,1)})})
 self.stars=emitter(self.burstP,{Texture=T314.star,Shape=E.ParticleEmitterShape.Sphere,ShapeStyle=E.ParticleEmitterShapeStyle.Volume,Speed=NR(2,6),Drag=2,
  Lifetime=NR(.6,1.1),LightEmission=1,Color=CS(Color3.new(1,1,1):Lerp(col,.3)),Size=NS({kp(0,0),kp(.15,.75),kp(1,0)}),Rotation=NR(0,360),RotSpeed=NR(-60,60)})
 self.chestFlare=emitter(self.burstP,{Texture=T314.flare,Lifetime=NR(.22),Speed=NR(0),LightEmission=1,Color=CS(hot),ZOffset=1.5,
  Size=NS({kp(0,2),kp(.3,reduced and 3.5 or 6),kp(1,7)}),Transparency=NS({kp(0,reduced and .4 or .05),kp(1,1)})})
 self.auraP=carrier("Aura",land*CFrame.new(0,H*.45,0),V3(2.4*s,H*.75,1.4*s))
 self.aura=emitter(self.auraP,{Texture=T314.wisp,Shape=E.ParticleEmitterShape.Box,ShapeStyle=E.ParticleEmitterShapeStyle.Volume,EmissionDirection=E.NormalId.Top,
  Speed=NR(1.5,3),Acceleration=V3(0,4,0),Lifetime=NR(.55,.85),LightEmission=1,Color=CS(col,hot),Size=NS({kp(0,.7),kp(.5,1.2),kp(1,.35)}),
  Transparency=NS({kp(0,1),kp(.25,reduced and .7 or .55),kp(1,1)}),Rotation=NR(-10,10),ZOffset=-1})
 -- embers rising off the podium after the landing, and low floor haze for depth
 self.embers=emitter(carrier("Embers",land,V3(11,.5,11)),{Texture=TX.embers,Shape=E.ParticleEmitterShape.Box,ShapeStyle=E.ParticleEmitterShapeStyle.Volume,
  Lifetime=NR(1.4,2.4),Speed=NR(2,5),EmissionDirection=E.NormalId.Top,SpreadAngle=Vector2.new(25,25),Acceleration=V3(0,3,0),LightEmission=1,
  Color=CS(col,C.gold),Size=NS({kp(0,.3),kp(1,0)}),Transparency=NS({kp(0,.1),kp(1,1)})})
 if not low then
  emitter(carrier("Haze",O*CFrame.new(0,1,0),V3(40,1,40)),{Texture=T314.dust,Shape=E.ParticleEmitterShape.Box,ShapeStyle=E.ParticleEmitterShapeStyle.Volume,
   Rate=4,Lifetime=NR(5,7),Speed=NR(.3,.8),SpreadAngle=Vector2.new(180,10),LightInfluence=1,Color=CS(Color3.fromRGB(70,90,140)),
   Size=NS({kp(0,8),kp(1,13)}),Transparency=NS({kp(0,1),kp(.4,.9),kp(1,1)}),Rotation=NR(0,360),RotSpeed=NR(-6,6),FlipbookLayout=E.ParticleFlipbookLayout.Grid4x4,
   FlipbookMode=E.ParticleFlipbookMode.Loop,FlipbookFramerate=NR(1,2),FlipbookStartRandom=true})
 end
 -- confetti: flipbook slips (tumbling), up to four colour emitters falling through the frame
 local confP=carrier("Confetti",land*CFrame.new(0,H+10,0),V3(24,1,24))
 self.conf={}
 for i,c in {C.gold,col,Color3.fromRGB(235,240,255),C.cyan}do
  if not(low and i>2)then
   table.insert(self.conf,emitter(confP,{Texture=T314.confetti,FlipbookLayout=E.ParticleFlipbookLayout.Grid4x4,FlipbookMode=E.ParticleFlipbookMode.Loop,
    FlipbookFramerate=NR(14,26),FlipbookStartRandom=true,Shape=E.ParticleEmitterShape.Box,EmissionDirection=E.NormalId.Bottom,SpreadAngle=Vector2.new(25,25),
    Speed=NR(6,10),Acceleration=V3(0,-5,0),Drag=.7,Lifetime=NR(2.6,3.4),LightInfluence=.4,LightEmission=.3,Color=CS(c),Size=NS(.38),
    Rotation=NR(0,360),RotSpeed=NR(-140,140)}))
  end
 end
 -- trails on the actor (residual motion on the swings) + the fall streak on the torso; Highlight for the impact frame / rim pop
 self.trails={}
 if self.actor then
  local m=self.actor.model
  local function trail(partName,key,y0,y1,life,faceCam)
   local p=m:FindFirstChild(partName);if not p then return end
   local t0=new("Attachment",{Name="MVP314_"..key.."0",Position=V3(0,y0,0)*s},p)
   local t1=new("Attachment",{Name="MVP314_"..key.."1",Position=V3(0,y1,0)*s},p)
   self.trails[key]=new("Trail",{Attachment0=t0,Attachment1=t1,Lifetime=life,MinLength=.05,LightEmission=1,LightInfluence=0,Brightness=1.3,FaceCamera=faceCam,
    Texture=T314.column,TextureMode=E.TextureMode.Wrap,TextureLength=3,Color=CS(hot,col),Transparency=NS({kp(0,faceCam and .45 or .15),kp(1,1)}),
    WidthScale=NS({kp(0,1),kp(1,.15)}),Enabled=false},p)
  end
  trail("Right Arm","RHand",-.5,-1,.16,false);trail("Left Arm","LHand",-.5,-1,.16,false)
  trail("Right Leg","RFoot",-.5,-1,.14,false);trail("Left Leg","LFoot",-.5,-1,.14,false)
  local tor=m:FindFirstChild("Torso")
  if tor then -- the fall streak: a 1-stud ribbon across the shoulders, so it shows as a narrow wake behind the drop
   local f0=new("Attachment",{Name="MVP314_Fall0",Position=V3(-.5,.3,0)*s},tor);local f1=new("Attachment",{Name="MVP314_Fall1",Position=V3(.5,.3,0)*s},tor)
   self.trails.Fall=new("Trail",{Attachment0=f0,Attachment1=f1,Lifetime=.2,MinLength=.05,LightEmission=1,LightInfluence=0,Brightness=1.2,
    Texture=T314.column,TextureMode=E.TextureMode.Wrap,TextureLength=4,Color=CS(hot,col),Transparency=NS({kp(0,.5),kp(1,1)}),WidthScale=NS({kp(0,1),kp(1,.3)}),Enabled=false},tor)
  end
  -- Adornee is set on first use: CinematicActors104 deletes overlays that are adorned to its double when they are added
  self.hl=new("Highlight",{Enabled=false,DepthMode=E.HighlightDepthMode.Occluded,FillColor=col,OutlineColor=col,FillTransparency=1,OutlineTransparency=1},f)
 end
 -- post: own bloom + grade (created here, destroyed on every exit path; the place's own effects are untouched)
 self.bloom=new("BloomEffect",{Name="MVPBloom314",Intensity=.3,Size=24,Threshold=1.25},Lighting) -- 315: .92 bloomed white costumes into a white blob
 self.cc=new("ColorCorrectionEffect",{Name="MVPGrade314",Brightness=-.08,Contrast=.08,Saturation=.06},Lighting)
 self:_banner()
end
-- the name card (Arcade310 kit)
function Scene:_banner()
 local gui=self.opts.gui;if not gui then return end
 local d=self.data;local C=A.C
 local ui=new("Frame",{Name="MVP310UI",BackgroundTransparency=1,Size=UDim2.fromScale(1,1),ZIndex=1},gui);self.ui=ui
 self.barT=new("Frame",{Name="BarTop",BackgroundColor3=Color3.new(),BorderSizePixel=0,Size=UDim2.new(1,0,0,0),ZIndex=40},ui)
 self.barB=new("Frame",{Name="BarBottom",BackgroundColor3=Color3.new(),BorderSizePixel=0,AnchorPoint=Vector2.new(0,1),Position=UDim2.fromScale(0,1),Size=UDim2.new(1,0,0,0),ZIndex=40},ui)
 self.tint=new("Frame",{Name="Flash",BackgroundColor3=self.col,BorderSizePixel=0,BackgroundTransparency=1,Size=UDim2.fromScale(1,1),ZIndex=45},ui)
 self.fade=new("Frame",{Name="Fade",BackgroundColor3=Color3.new(),BorderSizePixel=0,BackgroundTransparency=0,Size=UDim2.fromScale(1,1),ZIndex=50},ui)
 -- root (scaled) -> clip (wipe) -> card (A.window); the MVP ribbon sits outside the clip so its spikes never get cut
 local root=new("Frame",{Name="Banner",BackgroundTransparency=1,AnchorPoint=Vector2.new(0,1),Size=UDim2.fromOffset(660,264),ZIndex=20},ui);self.banner=root
 self.scale=new("UIScale",{},root)
 local clip=new("Frame",{Name="Wipe",BackgroundTransparency=1,ClipsDescendants=true,Size=UDim2.fromOffset(0,264),ZIndex=20},root);self.clip=clip
 local card=new("Frame",{Name="Card",Position=UDim2.fromOffset(32,32),Size=UDim2.fromOffset(596,200),ZIndex=21},clip)
 A.window(card,{slice=.8,z=-20})
 self.edge=card:FindFirstChild("CyberFrame310")
 local function label(parent,name,text,x,y,w,h,maxSize,color,font)
  local t=new("TextLabel",{Name=name,BackgroundTransparency=1,Text=text,TextScaled=true,TextXAlignment=E.TextXAlignment.Left,
   Position=UDim2.fromOffset(x,y),Size=UDim2.fromOffset(w,h),ZIndex=26},parent)
  new("UITextSizeConstraint",{MaxTextSize=maxSize,MinTextSize=10},t)
  A.text(t,nil,color or C.white,font);return t
 end
 self.name=label(card,"DisplayName",string.upper(tostring(d.name or "?")),30,20,536,62,60);A.title(self.name)
 self.user=label(card,"Username","@"..tostring(d.username or d.name or "?"):gsub("%s*%[AI%]$",""),32,84,536,24,22,C.muted)
 local tag=d.team and("  ·  "..string.upper(d.team).." TEAM")or(d.bot and "  ·  AI"or "")
 self.hero=label(card,"Hero",S.HeroName(d.hero)..tag,32,110,536,24,22,self.col:Lerp(Color3.new(1,1,1),.25),A.FontHeading)
 -- glint: a light bar that sweeps across the name once
 self.glint=new("Frame",{Name="Glint",BackgroundColor3=Color3.new(1,1,1),BorderSizePixel=0,Size=UDim2.fromOffset(70,62),Position=UDim2.fromOffset(-90,20),
  Rotation=12,ZIndex=27,BackgroundTransparency=1},card)
 new("UIGradient",{Transparency=NS({kp(0,1),kp(.5,.35),kp(1,1)})},self.glint)
 -- stat chips
 local row=new("Frame",{Name="Stats",BackgroundTransparency=1,Position=UDim2.fromOffset(30,146),Size=UDim2.fromOffset(540,38),ZIndex=24},card)
 new("UIListLayout",{FillDirection=E.FillDirection.Horizontal,Padding=UDim.new(0,10),SortOrder=E.SortOrder.LayoutOrder,VerticalAlignment=E.VerticalAlignment.Center},row)
 self.chips={}
 for i,spec in {{"points",C.gold},{"kos",C.cyan},{"assists",C.purple}}do
  local chip=new("Frame",{Name=spec[1],AutomaticSize=E.AutomaticSize.X,Size=UDim2.fromOffset(0,36),LayoutOrder=i,ZIndex=24},row)
  A.chip(chip,spec[2],{radius=6})
  new("UIPadding",{PaddingLeft=UDim.new(0,14),PaddingRight=UDim.new(0,14)},chip)
  local t=new("TextLabel",{Name="Value",BackgroundTransparency=1,AutomaticSize=E.AutomaticSize.X,Size=UDim2.fromOffset(0,36),TextSize=20,Text="",ZIndex=25},chip)
  A.text(t,2,Color3.new(1,1,1),A.FontHeading)
  self.chips[i]={frame=chip,label=t,scale=new("UIScale",{Scale=0},chip)}
 end
 local ribbon=A.ribbon(root,"Ribbon310",30);ribbon.Position=UDim2.fromOffset(-6,-36);ribbon.Size=UDim2.fromOffset(250,80);self.ribbon=ribbon
 self.title=label(root,"MVP","MVP",26,-30,190,68,56);self.title.ZIndex=31;A.title(self.title)
 self.hint=new("TextLabel",{Name="SkipHint",BackgroundTransparency=1,Text="CLICK TO SKIP",TextSize=16,AnchorPoint=Vector2.new(1,1),
  Size=UDim2.fromOffset(220,24),TextXAlignment=E.TextXAlignment.Right,ZIndex=41,Visible=false},ui)
 A.text(self.hint,nil,C.muted)
end
local function fmt(n)return(tostring(math.floor(n)):reverse():gsub("(%d%d%d)","%1,"):reverse():gsub("^,",""))end
function Scene:_sound(key,at,t,vol,pitch)
 if self.opts.silent or self.fired[key..at]or t<at then return end
 self.fired[key..at]=true
 local b=Bank[key];if not b then return end
 local s=new("Sound",{SoundId=b.id,Volume=(vol or 1)*b.vol*1.4,PlaybackSpeed=(pitch or 1)*b.pitch},self.folder)
 s:Play();game:GetService("Debris"):AddItem(s,6)
end
function Scene:_once(key,t,at,fn)if t>=at and not self.fired[key]then self.fired[key]=true;fn()end end
-- lightning: re-seeded every 0.05 s (one stable trunk between fixed endpoints, mid points wander <= 2.6 studs)
function Scene:_bolt(on,t,width,tr)
 for _,b in self.bolts do self:_set(b,"Enabled",on)end
 for _,b in self.branches do self:_set(b,"Enabled",on and width>6)end
 if not on then return end
 local seed=self.opts.reduced and 1 or math.floor(t*20)
 if seed~=self.boltSeed then
  self.boltSeed=seed
  local rng=Random.new(seed*7+314)
  local sky,ground=self.boltAtt[0].Position,self.boltAtt[4].Position
  for i=1,3 do
   local p=sky:Lerp(ground,i/4)
   self.boltAtt[i].Position=p+V3(rng:NextNumber(-2.6,2.6),rng:NextNumber(-1.5,1.5),rng:NextNumber(-1.5,1.5))
  end
  for i=1,2 do self.brAtt[i].Position=self.boltAtt[i].Position+V3(rng:NextNumber(5,9)*(i==1 and 1 or -1),-rng:NextNumber(5,9),rng:NextNumber(-2,2))end
  for i,b in self.bolts do b.Texture=T314.bolt[(i+seed)%3+1]end
 end
 local trn=NS(tr)
 for _,b in self.bolts do b.Width0=width;b.Width1=width;b.Transparency=trn end
end
-- radial dust front: the emitter's attachment is turned between bursts so each puff leaves along its own spoke
-- (podium top: slow puffs that stay on the top; floor: a fast front starting at the podium base)
function Scene:_dustRing(n,floor)
 local rng=Random.new(floor and 37 or 31)
 local a,e=floor and self.floorDustA or self.dustA,floor and self.floorDust or self.dust
 for i=1,n do
  local yaw=(i+rng:NextNumber(-.3,.3))/n*math.pi*2
  a.CFrame=CFrame.new(0,floor and -PT+.5 or .5,0)*CFrame.Angles(0,yaw,0)*CFrame.new(0,0,floor and -7.8 or -.6)
  e:Emit(1)
 end
end
-- returns the camera CFrame and field of view for scene time t; endAt = when the cut back to the game finishes (skip)
function Scene:Update(t,endAt)
 endAt=endAt or S.END
 local O,H,s,ev=self.O,self.H,self.s,self.ev
 local reduced,low=self.opts.reduced,self.opts.low
 local col,fam=self.col,self.family
 local imp,hs=ev.impact,self.hs
 local function sv(x)return x<=imp and x or x+hs end -- clip event -> scene time
 local ta=t<imp and t or(t<imp+hs and imp or t-hs)  -- clip clock, held through the hit-stop
 local vic,coil,hold=sv(ev.victory),sv(ev.coil or ev.victory-.28),sv(ev.hold)
 -- actor
 if self.actor then
  local breath=ta>Clips.length and math.sin((ta-Clips.length)*2.2)or 0
  self.actor:Pose(self.base,clipPose(self.tracks,math.min(ta,Clips.length),s,breath))
 end
 local torso=self.torso and O:PointToObjectSpace(self.torso.Position)or V3(0,PT+H*.55,0)
 local landed=t>=imp
 -- ANTICIPATION ------------------------------------------------------------------------------------------------------
 local pre=t<imp and ramp(0,imp,t)or 0
 local w=t<imp and(.6+3*pre*pre)*(reduced and .7 or 1)*(reduced and 1 or(1+.12*math.sin(t*47)))or 0
 self.cardA.Position=V3(0,1.4-w/2,0);self.cardB.Position=V3(0,1.4+w/2,0)
 self.card.Width0=w;self.card.Width1=w;self:_set(self.card,"Enabled",w>0)
 self.chargeLight.Brightness=t<imp and(reduced and 1 or 2)*pre or 0
 self.scorch.Transparency=landed and(.25+.75*ramp(endAt-.4,endAt,t))or 1-.4*pre
 -- the shell gathers on the landing spot before the strike, then on the chest through the coil
 if t>=coil-.05 then self.shell.CFrame=O*CFrame.new(torso+V3(0,.3*s,0))end
 local gatherRate=(t<imp and(20+60*pre))or(t>=coil and t<vic and 70)or 0
 self.gather.Rate=gatherRate*(reduced and .5 or 1)*(low and .5 or 1)
 -- ARRIVAL ------------------------------------------------------------------------------------------------------------
 if fam=="Flier"then
  if t<imp-.07 then -- thin wisps first (~0.3 s), flickering two frames on, one off
   local on=t>=imp-.32 and(reduced or math.floor(t*30)%3~=2)
   self:_bolt(on,t,4,.55)
  elseif t<imp+(reduced and .08 or .12)then self:_bolt(true,t,11,reduced and .25 or 0)
  else self:_bolt(false,t,0,1)end
 elseif self.boltOn~=false then self.boltOn=false;self:_bolt(false,t,0,1)end
 -- trails: the fall streak (Flier/Heavy), limb smears on the Agile flip, hands on the release swing
 local tr=self.trails
 local function trail(key,on)if tr[key]then self:_set(tr[key],"Enabled",on==true)end end
 trail("Fall",fam~="Agile"and t>=.12 and t<imp)
 local flip=fam=="Agile"and t<imp
 local swingA,swingB=sv(ev.coil or ev.victory-.25),vic+.14
 trail("RHand",flip or(t>=swingA and t<swingB and fam~="Agile")or(fam=="Agile"and t>=sv(3.45)and t<sv(3.95)))
 trail("LHand",flip or(t>=swingA and t<swingB and fam~="Flier"))
 trail("RFoot",flip);trail("LFoot",flip)
 -- the contact stack (fires once on the landing frame)
 self:_once("impact",t,imp,function()
  self.flare:Emit(1)
  self.ringFast:Emit(1)
  self.sparks:Emit(math.floor((fam=="Heavy"and 46 or fam=="Agile"and 26 or 38)*(reduced and .5 or 1)*(low and .5 or 1)))
  if not low then self:_dustRing(fam=="Heavy"and 8 or 6,false)
   if fam=="Heavy"then self.debris:Emit(reduced and 8 or 16)end
  end
 end)
 self:_once("ring2",t,imp+.06,function()self.ringWide:Emit(1);if not low then self:_dustRing(fam=="Heavy"and 22 or 16,true)end end)
 if fam=="Heavy"then self:_once("ring3",t,imp+.16,function()self.ringWide:Emit(1)end)end
 local k=(t-imp)/.5
 local colW=(fam=="Heavy"and 7 or fam=="Flier"and 5.5 or 3.6)*(reduced and .7 or 1)
 if k>=0 and k<=1 then
  local wc=colW*(1-k)^1.6
  self.colCore.Width0=wc;self.colCore.Width1=wc*.7;self.colGlow.Width0=wc*2.6;self.colGlow.Width1=wc*1.6
  self:_set(self.colCore,"Enabled",true);self:_set(self.colGlow,"Enabled",true)
 else self:_set(self.colCore,"Enabled",false);self:_set(self.colGlow,"Enabled",false)end
 local q=(t-imp)/.3
 self.flashLight.Brightness=(q>=0 and q<1)and(reduced and 1.5 or 3)*(1-q)^2 or 0
 self.crack.ImageTransparency=landed and(.05+.95*ramp(imp+.35,imp+1.5,t))or 1
 -- flash (2 frames, hero tint) then impact frame (2 frames: grey world, hero-colour silhouette); none with ReducedFlashes
 local fl,frame=0,false
 if not reduced and landed then
  if t<imp+.034 then fl=.24 elseif t<imp+.1 then frame=true end
 end
 if self.tint then self.tint.BackgroundTransparency=1-fl end
 local cc=self.cc
 if frame then cc.Saturation=-1;cc.Contrast=.55;cc.Brightness=-.28
 else
  local pop=(t>=vic and t<vic+.25)and(1-(t-vic)/.25)or 0
  cc.Saturation=.06+.1*pop;cc.Contrast=.08+(reduced and .04 or .1)*pop;cc.Brightness=t<imp and -.08*(1-pre)or 0
 end
 -- bloom: base .3, short pulses (Intensity <= .9, Threshold .92), none with ReducedFlashes
 local pulse=reduced and 0 or((landed and .55*math.exp(-(t-imp)*7)or 0)+(t>=vic and .35*math.exp(-(t-vic)*6)or 0))
 self.bloom.Intensity=.3+pulse
 -- shake: one decaying vertical impulse on the landing
 -- LOOK / COIL / RELEASE ----------------------------------------------------------------------------------------------
 local rays=ramp(imp,imp+.6,t)*.6
 if t>=coil and t<vic then rays*=.6 end
 if t>=vic then rays=.55+.6*math.exp(-(t-vic)*4)end
 rays*=reduced and .6 or 1
 -- (a Beam at Brightness 0 still draws its texture, so the rays are switched off and faded through Transparency)
 local rq=math.floor(rays*40+.5)/40
 for _,r in self.rays do
  local a=r.angle+t*(reduced and .05 or .12)
  r.a.Position=V3(math.cos(a)*r.len,math.sin(a)*r.len,26)
  self:_set(r.b,"Enabled",rq>0)
  if rq>0 and r.q~=rq then r.q=rq;r.b.Transparency=NS({kp(0,1-math.min(rq,1)*.85),kp(1,1)})end
 end
 self.rim.Brightness=(t<coil and 1.2+.6*ramp(imp,imp+.5,t))or(t<vic and 1.8+.6*ramp(coil,vic,t))or 2.4-.3*ramp(vic,vic+.6,t)
 self.key.Brightness=1+1*ramp(imp-.1,imp+.3,t) -- 315: peak 2 (was 3.8: white suits clipped to pure white)
 self.embers.Rate=landed and(reduced and 8 or 22)*(low and .5 or 1)or 0
 self:_once("victory",t,vic,function()
  self.burstP.CFrame=O*CFrame.new(torso+V3(0,.4*s,0))
  self.haloA.WorldPosition=(O*CFrame.new(torso)).Position
  self.release:Emit(math.floor(34*(reduced and .5 or 1)*(low and .5 or 1)))
  if not low then self.stars:Emit(reduced and 6 or 14)end
  self.chestFlare:Emit(1)
  self.halo:Emit(1)
 end)
 if self.hl then
  local u=(t-vic)/.6
  if(frame or(u>=0 and u<1))and self.hl.Adornee~=self.actor.model then self.hl.Adornee=self.actor.model end
  if frame then self.hl.Enabled=true;self.hl.FillColor=self.hot;self.hl.FillTransparency=0;self.hl.OutlineColor=Color3.new();self.hl.OutlineTransparency=0
  elseif u>=0 and u<1 then
   self.hl.Enabled=true;self.hl.FillColor=col;self.hl.OutlineColor=self.hot
   self.hl.FillTransparency=reduced and 1 or .72+.28*math.min(1,u*2);self.hl.OutlineTransparency=(reduced and .45 or .05)+(reduced and .55 or .95)*u
  else self:_set(self.hl,"Enabled",false)end
 end
 if t>=vic-.1 then self.auraP.CFrame=O*CFrame.new(torso+V3(0,-.2*s,0))end
 self.aura.Rate=(t>=vic and not low)and((fam=="Heavy"and 18 or fam=="Flier"and 14 or 10)*(t<vic+.3 and 2 or 1)*(reduced and .6 or 1))or 0
 -- HOLD -----------------------------------------------------------------------------------------------------------------
 self:_once("confetti",t,hold-.3,function()for _,e in self.conf do e:Emit(low and 10 or 22)end end)
 for _,e in self.conf do e.Rate=t>=hold-.3 and(low and 7 or 14)or 0 end
 self.pool.ImageTransparency=.82-.25*ramp(imp,imp+.4,t)+.1*ramp(vic+.5,vic+1.2,t)
 -- sound
 local Snd=function(k,at,v,p)self:_sound(k,at,t,v,p)end
 Snd("charge",0,.7)
 if fam=="Flier"then Snd("thunder",imp-.06,.9);Snd("boomDeep",imp,1)
 elseif fam=="Heavy"then Snd("whoosh",.2,.9,.8);Snd("deepBoom",imp,1.1);Snd("quakeDebris",imp+.02,.9)
 else Snd("whoosh",.05,1,1.2);Snd("thud",imp,1);Snd("softBoom",imp+.01,.8)end
 Snd("windBuild",coil,.5)
 Snd("whooshSlam",vic-.06,.9);Snd("powerUp2",vic,.8)
 Snd("popAiry",hold-.3,.8)
 -- CAMERA: three shots from the hero's front-left, then one continuous arc -------------------------------------------------
 local cam,fov
 local function shot(yaw,dist,height,aim,side)
  local y=rad(yaw);local pos=V3(aim.X+math.sin(y)*dist,height,aim.Z-math.cos(y)*dist)
  return O*CFrame.lookAt(pos,aim)*CFrame.new(side or 0,0,0)
 end
 local hk=H/5.2
 local cut1,cut2=imp+hs+.45,vic-.25
 if t<cut1 then -- 1: low wide on the charge, the drop and the landing (it settles on the podium before the contact)
  local u=t/cut1
  local track=math.max(PT+2*s,torso.Y)*.55+(PT+H*.5)*.45
  local aimY=lerp(track,PT+H*.42,ramp(imp-.2,imp,t))
  cam=shot(-22,(16-2.5*smooth(u))*hk,PT+.8*s,V3(0,aimY,0));fov=54-4*u
 elseif t<cut2 then -- 2: medium on the look, the push-off and the coil (tracks the torso, never the head)
  local u=(t-cut1)/(cut2-cut1)
  local aim=V3(torso.X*.6,torso.Y+.8*s,torso.Z*.6)
  cam=shot(-14,(2.0-.25*smooth(u))*H,aim.Y-.15*s,aim);fov=36-3*u
 else -- 3: low 3/4 hero shot of the release, then one slow arc toward the front for the hold
  local a=ramp(hold-.3,S.END,t);local u=ramp(cut2,S.END,t)
  cam=shot(-32+20*a,(3.25-.2*u)*H,PT+H*(.22+.3*a),V3(0,PT+H*.55,0),-H*.3*(1-.5*a));fov=43-5*u
 end
 do
  local camPos=cam.Position;local heroPos=(O*CFrame.new(0,PT+H*.6,0)).Position
  local away=(heroPos-camPos)*Vector3.new(1,0,1);away=away.Magnitude>.1 and away.Unit or Vector3.new(0,0,1)
  self.rayHub.CFrame=CFrame.lookAt(heroPos+away*7,camPos)
 end
 if self.opts.shake~=false then
  local qq=(t-imp)/.35
  if qq>=0 and qq<1 then
   local amp=(SHAKE[fam]or .2)*(reduced and .3 or 1)*(1-qq)^2
   cam=cam*CFrame.new(amp*.4*math.sin(qq*23+1),amp*math.sin(qq*28),0)
  end
 end
 -- letterbox, fades, banner
 if self.ui then
  local vp=(workspace.CurrentCamera and workspace.CurrentCamera.ViewportSize)or Vector2.new(1280,720)
  local sc=math.clamp(math.min(vp.X/1150,vp.Y/760),.42,1);self.scale.Scale=sc
  local bars=math.floor(vp.Y*.1*ramp(0,.3,t)*(1-ramp(endAt-.3,endAt,t)))
  self.barT.Size=UDim2.new(1,0,0,bars);self.barB.Size=UDim2.new(1,0,0,bars)
  self.fade.BackgroundTransparency=math.min(ramp(0,.18,t),1-ramp(endAt-.25,endAt,t))
  local margin=math.max(16,vp.X*.035)
  self.banner.Position=UDim2.new(0,margin,1,-bars-14)
  local b0=vic+.05 -- on the release beat
  self.banner.Visible=t>=b0
  self.clip.Size=UDim2.fromOffset(660*ramp(b0,b0+.35,t),264)
  if self.edge then
   local on=ramp(b0+.3,b0+.6,t)
   local flick=(not reduced and on>0 and on<1 and math.floor(t*30)%2==0)and .7 or 0
   self.edge.ImageTransparency=math.clamp(1-on+flick,0,1)*.85
  end
  local drop=1-(1-ramp(b0+.1,b0+.4,t))^3
  self.ribbon.Position=UDim2.fromOffset(-6,-36-30*(1-drop));self.title.Position=UDim2.fromOffset(26,-30-30*(1-drop))
  self.ribbon.ImageTransparency=1-drop;self.title.TextTransparency=1-drop
  local n=utf8.len(self.name.Text)or #self.name.Text
  self.name.MaxVisibleGraphemes=math.floor(n*ramp(b0+.25,b0+.75,t)+.5)
  local g=(t-(b0+.8))/.45
  if g>=0 and g<=1 then self.glint.BackgroundTransparency=0;self.glint.Position=UDim2.fromOffset(-90+680*g,20)else self.glint.BackgroundTransparency=1 end
  local info=ramp(b0+.5,b0+.8,t)
  self.user.TextTransparency=1-info;self.hero.TextTransparency=1-info
  local count=ramp(b0+.7,b0+1.4,t)
  local vals={fmt((self.data.points or 0)*count).." POINTS",tostring(self.data.kos or 0).." KOs",tostring(self.data.assists or 0).." ASSISTS"}
  for i,c in self.chips do
   local p=math.clamp((t-(b0+.65+i*.08))/.25,0,1)
   c.scale.Scale=p<=0 and 0 or 1+2.7*(p-1)^3+1.7*(p-1)^2
   c.label.Text=vals[i]
  end
  self.hint.Position=UDim2.new(1,-margin,1,-bars-14) -- the client toggles .Visible (it knows real time)
 end
 return cam,fov
end
function Scene:Destroy()
 if self.destroyed then return end;self.destroyed=true
 if self.actor then pcall(function()self.actor:Destroy()end)end
 for _,o in {self.folder,self.bloom,self.cc,self.ui}do if o then pcall(function()o:Destroy()end)end end
end
return S
