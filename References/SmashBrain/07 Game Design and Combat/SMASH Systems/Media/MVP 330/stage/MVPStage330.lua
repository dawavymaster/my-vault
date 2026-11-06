-- 330: MVP cutscene stage, five celebration variants (owner 2026-10-25: "improve the MVP cutscene animations, add like 5
-- variations. Improve the VFX the background and the quality"). Drop-in replacement for MVPStage310 (314): same entry API
-- that MatchScoreClient310 calls (S.new(data,opts) -> scene; scene:Update(t,endAt) -> camera CFrame, FOV; scene.hint;
-- scene.ev.impact; scene:Destroy(); S.END, S.REAL_END, S.SKIP_AFTER, S.Speed, S.T314 for the texture preload).
-- Client-only; it also builds in Edit mode for previews. Previous version: ServerStorage.UltimateBackups.MVPStage310_pre330.
--
-- Clips: ReplicatedStorage.SpiderCombat.MVPClips330 (animation specialist): Variants V1-V5, Meta[id] = {land, impact, coil,
-- release, hold, archetypeFlavour} in clip seconds, pick(lastId). If MVPClips330 is missing or broken the stage falls back to
-- MVPClips310 (Flier/Heavy/Agile = V1/V2/V3) and only picks among the variants that have valid tracks. Missing Meta values
-- use the placeholder table PH below. Optional data.variant from the server forces a variant (same one for every viewer).
--
-- Every effect is spatial NON-MESH: ParticleEmitters (flipbooks), Beams, Trails, Attachments, lights, a Highlight and
-- SurfaceGui cards. The podium, arena floor, barrier, outer shell and thin neon strips are geometry (set dressing).
-- Hidden carrier parts are invisible, CanCollide/CanQuery/CanTouch off. Never a white flash: tints are the hero colour.
--
-- Variants (shared: lights-on reveal, god rays, emblem, release burst, aura, confetti, banner on the release beat):
--   V1 superhero landing   lightning wisps -> lightning drop + impact frame (grey world, hero-tint silhouette, black speed
--                          lines) -> rings, dust front, cracks.   Shots: low wide -> medium look/coil -> low 3/4 hero arc
--   V2 ground-pound roar   meteor streak -> crater (glowing fractures), rock debris, dust front, 3 rings -> roar rings from
--                          the head + a floor dust push.         Shots: worm's-eye wide -> close rise -> low wide roar
--   V3 acrobat flip        arc trails on hands/feet + spin-streak crescents along the flip -> light landing -> hand glint.
--                          Shots: side pan on the flip -> low 3/4 perch -> frontal point at the lens
--   V4 power-up charge     light touch-down -> charge vortex (orbiting streaks, swirl rings), aura column, rising pebbles,
--                          floor glow ring -> release shockwave (sphere ring + floor rings + sparks).
--                          Shots: medium -> close low push-in (tension) -> wide on the shockwave
--   V5 swagger walk-in     no drop: footstep dust detected from the actor's real foot plants, heat-shimmer card, crowd
--                          flashes build.                         Shots: slow telephoto dolly -> low 3/4 hero arc
-- Camera impulse only on the signature hit (V1/V2 impact, V3 landing, V4 release; none for V5). No slow motion: scene time =
-- real time; the "slow dolly" is a slow camera move. Hit-stop (clip clock holds) only at Meta.impact for V1-V3.
-- ReducedFlashes: no tint flash, no impact frame, no crowd camera flashes, steady lightning and rig flicker, lower lights and
-- bloom. EffectsQuality Low: no dust, debris, pebbles, haze, bokeh, shimmer, DOF; fewer shafts, particles and confetti.
local RS=game:GetService("ReplicatedStorage")
local Lighting=game:GetService("Lighting")
local SC=RS:WaitForChild("SpiderCombat")
local Actors=require(SC:WaitForChild("CinematicActors104"))
local A=require(SC:WaitForChild("Arcade310"))
local Bank=require(SC:WaitForChild("Sound135")).Bank
local Catalog=require(SC:WaitForChild("HeroCatalog084"))
local TX=require(SC:WaitForChild("VFXTextures165"))
local S={END=5.6,SKIP_AFTER=1.5,REAL_END=5.9,ORIGIN=CFrame.new(24000,3100,52000)}
-- 314 textures (uploaded, in use). Beam/Trail strips run down the image's vertical axis (top = Attachment0).
local T314={flare="rbxassetid://117221685019574",ring="rbxassetid://131222259915764",dust="rbxassetid://103919104529587",
 bolt={"rbxassetid://77390845059176","rbxassetid://133485022090695","rbxassetid://72994356817321"},
 spark="rbxassetid://133699921462467",ray="rbxassetid://132122818275071",column="rbxassetid://88559692893785",
 crack="rbxassetid://74179689631467",scorch="rbxassetid://90895289126074",confetti="rbxassetid://124425854039711",
 star="rbxassetid://110639079941767",wisp="rbxassetid://80543413871208"}
-- 330 textures: the LEAD fills these with asset ids after uploading SmashBrain/07 Game Design and Combat/SMASH Systems/Media/MVP 330/stage/textures/mvp330_*.png
-- (number or "rbxassetid://..."). An empty entry skips that element (an empty ParticleEmitter texture would draw the default
-- square sprite, so nothing is created without a real id).
local TEX={
 crowd="rbxassetid://105110437376395",      -- mvp330_crowd.png       crowd silhouette band (tiles)
 rig="rbxassetid://81376470935820",        -- mvp330_lightrig.png    stadium light truss with lamps
 shaft="rbxassetid://110998781790737",      -- mvp330_shaft.png       volumetric light shaft (Beam strip, tall)
 emblem="rbxassetid://84929010007476",     -- mvp330_emblem.png      holographic crest, no letters
 emblemRing="rbxassetid://77888607885323", -- mvp330_emblemring.png  rotating segmented ring
 haze="rbxassetid://135493244436846",       -- mvp330_haze.png        drifting haze band (tiles)
 gloss="rbxassetid://134418417119260",      -- mvp330_gloss.png       floor gloss + engraved rings
 reflect="rbxassetid://108764678968598",    -- mvp330_reflect.png     floor reflection streak (symmetric)
 speedlines="rbxassetid://74168576452727", -- mvp330_speedlines.png  impact-frame speed lines (V1)
 crater="rbxassetid://118077726614405",     -- mvp330_crater.png      crater fractures (V2)
 swirl="rbxassetid://133586465814857",      -- mvp330_swirl.png       crescent swoosh (V3 spin streak, V4 vortex)
 shimmer="rbxassetid://98882737162044",    -- mvp330_shimmer.png     heat shimmer strip (V5)
 bokeh="rbxassetid://110500341550440",      -- mvp330_bokeh.png       background bokeh discs
}
local function tex(k)
 local v=TEX[k]
 if type(v)=="number"and v>0 then return "rbxassetid://"..math.floor(v)end
 if type(v)=="string"and v~=""then return v:match("^rbxassetid://")and v or "rbxassetid://"..v end
 return nil
end
S.TEX=TEX
do -- the client preloads every string in S.T314 (one level of nesting)
 local all={}
 for _,v in T314 do if type(v)=="table"then for _,x in v do table.insert(all,x)end else table.insert(all,v)end end
 for k in TEX do local u=tex(k);if u then table.insert(all,u)end end
 S.T314={all=all}
end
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
function S.Speed()return 1 end -- no slow motion; kept for MatchScoreClient310, which scales dt by it
------------------------------------------------------------------------------------------------------------------------
-- variant resolution
------------------------------------------------------------------------------------------------------------------------
local IDS={"V1","V2","V3","V4","V5"}
local LEGACY={V1="Flier",V2="Heavy",V3="Agile"}
local PH={V1={land=.55,release=2.2},V2={land=.6,release=2.3},V3={land=.7,release=2.1},V4={land=.5,release=2.6},V5={land=.45,release=2.4}}
local HS={V1=.1,V2=.12,V3=.06,V4=0,V5=0}
local IMPULSE={V1=.22,V2=.32,V3=.1,V4=.26}
local JOINTS={"Root","Neck","Right","Left","RLeg","LLeg","Pos"}
local LEGS={"Left Leg","Right Leg"}
local ClipsMod
local function getClips()
 if ClipsMod then return ClipsMod end
 local m=SC:FindFirstChild("MVPClips330")
 if m then
  local ok,res=pcall(require,m)
  if ok and type(res)=="table"then ClipsMod=res;return res end
  warn("MVPStage330: MVPClips330 failed, using MVPClips310: "..tostring(res))
 end
 local ok,res=pcall(function()return require(SC:WaitForChild("MVPClips310",5))end)
 ClipsMod=(ok and type(res)=="table")and res or {}
 return ClipsMod
end
local function num(x,d)if type(x)=="number"and x==x and x>-1e6 and x<1e6 then return x end;return d end
local function okTracks(tr)
 if type(tr)~="table"then return false end
 for _,j in JOINTS do local k=tr[j];if type(k)~="table"or type(k[1])~="table"then return false end end
 return true
end
local function variantEntry(C,id) -- -> tracks, clip length, raw meta (or nil when the variant is unusable)
 local meta=type(C.Meta)=="table"and C.Meta[id]or nil
 local v=type(C.Variants)=="table"and C.Variants[id]or nil
 if type(v)=="table"then
  local tr=(okTracks(v)and v)or(okTracks(v.tracks)and v.tracks)or nil
  if tr then return tr,num(v.length,num(C.length,5.6)),meta or v.meta end
 end
 local fam=LEGACY[id]
 if fam and type(C.tracks)=="table"and okTracks(C.tracks[fam])then
  local e=type(C.events)=="table"and C.events[fam]or {}
  return C.tracks[fam],num(C.length,4.6),meta or {land=e.impact,impact=e.impact,coil=e.coil,release=e.victory,hold=e.hold}
 end
 return nil
end
local function normMeta(id,raw)
 raw=type(raw)=="table"and raw or {}
 local ph=PH[id]or PH.V1
 local m={}
 m.land=math.clamp(num(raw.land,ph.land),.15,2.5)
 m.impact=math.clamp(num(raw.impact,m.land),m.land,3.5)
 m.release=math.clamp(num(raw.release,ph.release),m.land+.4,4.4)
 m.coil=math.clamp(num(raw.coil,m.release-(id=="V4"and 1.3 or .3)),m.land+.1,m.release-.05)
 m.hold=math.clamp(num(raw.hold,m.release+1.3),m.release+.3,5.2)
 m.hitstop=math.clamp(num(raw.hitstop,HS[id]or 0),0,.2)
 m.flavour=raw.archetypeFlavour
 return m
end
local lastVariant -- per client (the module is required once per client)
function S.PickVariant(data)
 local C=getClips()
 local avail={}
 for _,id in IDS do if variantEntry(C,id)then avail[id]=true end end
 local want=type(data)=="table"and data.variant or nil
 if not(type(want)=="string"and avail[want])then
  want=nil
  if type(C.pick)=="function"then
   local ok,id=pcall(C.pick,lastVariant)
   if ok and type(id)=="string"and avail[id]then want=id end
  end
  if not want then
   local list={}
   for _,id in IDS do if avail[id]and id~=lastVariant then table.insert(list,id)end end
   if #list==0 then for _,id in IDS do if avail[id]then table.insert(list,id)end end end
   if #list>0 then want=list[math.random(#list)]end
  end
 end
 if want then lastVariant=want end
 return want
end
------------------------------------------------------------------------------------------------------------------------
-- helpers
------------------------------------------------------------------------------------------------------------------------
local function smooth(u)u=math.clamp(u,0,1);return u*u*(3-2*u)end
local function ramp(a,b,t)return smooth((t-a)/(b-a))end
local function lerp(a,b,u)return a+(b-a)*u end
-- RosterMotion's monotone cubic Hermite (valueAt), per axis; "q" = ease-in segment, "l" = linear
local function sampleTrack(track,t)
 local n=#track
 if t<=track[1][1]then local r=track[1];return r[2],r[3],r[4]end
 if t>=track[n][1]then local r=track[n];return r[2],r[3],r[4]end
 local lo,hi=1,n
 while hi-lo>1 do local mid=(lo+hi)//2;if track[mid][1]<t then lo=mid else hi=mid end end
 local i=lo
 local a,b=track[i],track[i+1];local span=b[1]-a[1];local u=span>0 and(t-a[1])/span or 0
 local o1,o2,o3=0,0,0
 for axis=2,4 do
  local va,vb=a[axis],b[axis];local v
  if a[5]=="l"then v=va+(vb-va)*u
  elseif a[5]=="q"then v=va+(vb-va)*u*u
  else
   local slope=span>0 and(vb-va)/span or 0;local m0,m1=0,0
   if slope~=0 then
    if i>1 then local p=track[i-1];m0=(vb-p[axis])/(b[1]-p[1])end
    if i+1<n then local q=track[i+2];m1=(q[axis]-va)/(q[1]-a[1])end
    m0=m0*slope<=0 and 0 or math.sign(slope)*math.min(math.abs(m0),math.abs(slope)*3)
    m1=m1*slope<=0 and 0 or math.sign(slope)*math.min(math.abs(m1),math.abs(slope)*3)
   end
   local u2,u3=u*u,u*u*u
   v=(2*u3-3*u2+1)*va+(u3-2*u2+u)*span*m0+(-2*u3+3*u2)*vb+(u3-u2)*span*m1
  end
  if axis==2 then o1=v elseif axis==3 then o2=v else o3=v end
 end
 return o1,o2,o3
end
S.SampleTrack=sampleTrack
local MOTOR={Root="RootJoint",Neck="Neck",Right="Right Shoulder",Left="Left Shoulder",RLeg="Right Hip",LLeg="Left Hip"}
local GAP={Right=V3(.12,0,0),Left=V3(-.12,0,0)}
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
local function new(class,props,parent)local o=Instance.new(class);for k,v in props do o[k]=v end;o.Parent=parent;return o end
local function part(props,parent)
 local p=new("Part",{Anchored=true,CanCollide=false,CanQuery=false,CanTouch=false,CastShadow=false,Material=Enum.Material.SmoothPlastic,
  TopSurface=Enum.SurfaceType.Smooth,BottomSurface=Enum.SurfaceType.Smooth},nil)
 for k,v in props do p[k]=v end;p.Parent=parent;return p
end
local function kp(t,v)return NumberSequenceKeypoint.new(t,v)end
local NS,CS,NR=NumberSequence.new,ColorSequence.new,NumberRange.new
local E=Enum
local function shot(O,yaw,dist,height,aim,side)
 local y=rad(yaw);local pos=V3(aim.X+math.sin(y)*dist,height,aim.Z-math.cos(y)*dist)
 return O*CFrame.lookAt(pos,aim)*CFrame.new(side or 0,0,0)
end
local Scene={};Scene.__index=Scene
-- data = the MVP310 payload {model, name, username, hero, points, kos, assists, bot, team, color, [variant]}
-- opts = {gui = ScreenGui for the banner, reduced = ReducedFlashes, low = low effects, shake = camera shake, silent = no sound}
function S.new(data,opts)
 opts=opts or {}
 local self=setmetatable({data=data,opts=opts,fired={}},Scene)
 local ok,err=xpcall(function()self:_build()end,debug.traceback)
 if not ok then self:Destroy();error(err)end
 return self
end
function Scene:_set(o,k,v)if o[k]~=v then o[k]=v end end -- write only on change (Update runs every frame)
function Scene:_once(key,t,at,fn)if t>=at and not self.fired[key]then self.fired[key]=true;fn()end end
function Scene:_sound(key,at,t,vol,pitch)
 if self.opts.silent or self.fired[key..at]or t<at then return end
 self.fired[key..at]=true
 local b=Bank[key];if not b then return end
 local s=new("Sound",{SoundId=b.id,Volume=(vol or 1)*b.vol*1.4,PlaybackSpeed=(pitch or 1)*b.pitch},self.folder)
 s:Play();game:GetService("Debris"):AddItem(s,6)
end
------------------------------------------------------------------------------------------------------------------------
-- build
------------------------------------------------------------------------------------------------------------------------
function Scene:_build()
 local data,opts=self.data,self.opts
 local O=S.ORIGIN;self.O=O
 local C=A.C
 local low,reduced=opts.low,opts.reduced
 -- variant + timing
 local id=S.PickVariant(data)
 local clips=getClips()
 local tracks,length,raw
 if id then tracks,length,raw=variantEntry(clips,id)end
 id=id or "V1";self.id=id
 self.tracks=tracks;self.length=length or 5.6
 local m=normMeta(id,raw);self.meta=m
 self.family=S.Family(data.hero or "")
 self.hs=(id=="V4"or id=="V5")and 0 or m.hitstop
 local impC,hs=m.impact,self.hs
 local function sv(x)return x<=impC and x or x+hs end
 self.tL,self.tI,self.tC,self.tR,self.tH=sv(m.land),sv(m.impact),sv(m.coil),sv(m.release),sv(m.hold)
 self.tSig=(id=="V1"or id=="V2")and self.tI or id=="V3"and self.tL or id=="V4"and self.tR or nil
 self.ev={impact=self.tI,land=self.tL,coil=self.tC,victory=self.tR,hold=self.tH,variant=id}
 local col=S.Color(data);self.col=col
 local hot=col:Lerp(Color3.new(1,1,1),.45);self.hot=hot -- bright core tint, never pure white
 local f=new("Folder",{Name="MVPStage330"},workspace);self.folder=f
 -- actor: double of the server's copy, measured at rest for its feet and height
 self.base=O*CFrame.new(0,PT+3,0) -- faces -Z (the camera side)
 self.s,self.H=1,5.2
 if typeof(data.model)=="Instance"and data.model:FindFirstChild("HumanoidRootPart")then self.actor=Actors.new(data.model,f)end
 if self.actor then
  local mdl=self.actor.model
  self.actor:Pose(self.base,{})
  local lo,hi=math.huge,-math.huge
  for _,n in LEGS do local leg=mdl:FindFirstChild(n);if leg then lo=math.min(lo,leg.Position.Y-leg.Size.Y/2)end end
  local head=mdl:FindFirstChild("Head");if head then hi=head.Position.Y+head.Size.Y/2 end
  if lo<math.huge then
   local ground=self.base.Position.Y-lo
   self.s=math.clamp(ground/3,.4,3);self.base=O*CFrame.new(0,PT+ground,0)
   if hi>-math.huge then self.H=math.clamp(hi-lo,3,18)end
  end
  self.torso=mdl:FindFirstChild("Torso");self.head=mdl:FindFirstChild("Head")
 end
 self:_buildSet(f)
 self:_buildVFX(f)
 -- post: own bloom, grade and depth of field (destroyed on every exit path; the place's own effects are untouched)
 self.bloom=new("BloomEffect",{Name="MVPBloom330",Intensity=.32,Size=26,Threshold=1.2},Lighting)
 self.cc=new("ColorCorrectionEffect",{Name="MVPGrade330",Brightness=-.08,Contrast=.1,Saturation=.06,TintColor=Color3.new(1,1,1):Lerp(col,.05)},Lighting)
 if not low then self.dof=new("DepthOfFieldEffect",{Name="MVPDof330",Enabled=false,FarIntensity=.22,NearIntensity=0,FocusDistance=20,InFocusRadius=10},Lighting)end
 self:_banner()
end
-- the arena: an outer dark shell, a glossy floor, a low barrier with LED strips, the podium, then layered backdrop cards at
-- increasing depth so the camera moves give real parallax: hero (0) -> god rays (7-33) -> emblem (52) -> haze (64-88)
-- -> bokeh (100) -> crowd (112/124) -> glow band (138) -> light rigs (150) -> shell (210)
function Scene:_buildSet(f)
 local O,C,col=self.O,A.C,self.col
 local low,reduced=self.opts.low,self.opts.reduced
 local H,s=self.H,self.s
 local dark=Color3.fromRGB(8,9,14)
 for i=0,15 do
  local a=rad(i*22.5);local pos=V3(math.sin(a)*210,60,math.cos(a)*210)
  part({Name="Shell",Size=V3(84,124,2),CFrame=O*CFrame.lookAt(pos,V3(0,60,0)),Color=dark},f)
 end
 part({Name="ShellTop",Size=V3(440,2,440),CFrame=O*CFrame.new(0,122,0),Color=dark},f)
 part({Name="ShellFloor",Size=V3(440,1,440),CFrame=O*CFrame.new(0,-1.6,0),Color=dark},f)
 part({Name="Floor",Shape=E.PartType.Cylinder,Size=V3(1,212,212),CFrame=O*CFrame.new(0,-.5,0)*CFrame.Angles(0,0,math.pi/2),Color=C.ink},f)
 for i=0,23 do -- low barrier ring in front of the crowd, with thin physical LED strips on top
  local a=rad(i*15);local pos=V3(math.sin(a)*104,1.5,math.cos(a)*104)
  local cf=O*CFrame.lookAt(pos,V3(0,1.5,0))
  part({Name="Barrier",Size=V3(27.6,3,1.2),CFrame=cf,Color=C.deeper,Material=E.Material.Metal},f)
  part({Name="LED",Size=V3(27.6,.22,.25),CFrame=cf*CFrame.new(0,1.45,-.6),Color=i%3==0 and col or C.cyan,Material=E.Material.Neon,Transparency=.35},f)
 end
 local function disc(name,r,h,y,color,mat,tr)
  return part({Name=name,Shape=E.PartType.Cylinder,Size=V3(h,r*2,r*2),CFrame=O*CFrame.new(0,y,0)*CFrame.Angles(0,0,math.pi/2),
   Color=color,Material=mat or E.Material.SmoothPlastic,Transparency=tr or 0},f)
 end
 disc("PodiumBase",7.5,1.6,.8,C.deeper,E.Material.Metal)
 disc("PodiumTrim1",7.56,.12,1.5,C.cyan,E.Material.Neon) -- 330: top sunk under the base top so only the thin lip glows (was a full neon disc)
 disc("PodiumMid",6,1.4,2.3,C.frame,E.Material.Metal)
 disc("PodiumTrim2",6.05,.1,2.88,col,E.Material.Neon)
 disc("PodiumTop",5,.4,3.2,C.stripe,E.Material.Metal)
 -- flat surface graphics (LightInfluence 0): floor gloss with engraved rings, the 314 light ring, the pool under the hero
 local function flat(name,sx,sz,cf,img,color,tr,bright,canvas)
  local p=part({Name=name,Size=V3(sx,.05,sz),Transparency=1,CFrame=cf},f)
  local g=new("SurfaceGui",{Face=E.NormalId.Top,LightInfluence=0,Brightness=bright or 1,SizingMode=E.SurfaceGuiSizingMode.FixedSize,
   CanvasSize=canvas or Vector2.new(512,512)},p)
  return new("ImageLabel",{BackgroundTransparency=1,Size=UDim2.fromScale(1,1),Image=img,ImageColor3=color,ImageTransparency=tr},g),p,g
 end
 if tex("gloss")then flat("FloorGloss",200,200,O*CFrame.new(0,.03,0),tex("gloss"),Color3.fromRGB(150,175,230),.5,.8,Vector2.new(1024,1024))end
 flat("FloorRing",58,58,O*CFrame.new(0,.04,0),T314.ring,C.cyan,.82)
 self.pool=flat("TopPool",10,10,O*CFrame.new(0,PT+.02,0),T314.flare,col,.82)
 if tex("reflect")then -- fake wet reflection on the podium top, turned toward the camera every frame (stays inside r 5)
  self.reflect,self.reflectP=flat("Reflect",2.6*s,9,O*CFrame.new(0,PT+.025,0),tex("reflect"),col,1,1,Vector2.new(128,512))
 end
 -- backdrop cards: SurfaceGui on invisible parts facing the arena centre
 local function card(name,angle,r,y,w,h,img,color,tr,bright,clip)
  local pos=V3(math.sin(rad(angle))*r,y,math.cos(rad(angle))*r)
  local p=part({Name=name,Size=V3(w,h,.05),Transparency=1,CFrame=O*CFrame.lookAt(pos,V3(0,y,0))},f)
  local g=new("SurfaceGui",{Face=E.NormalId.Front,LightInfluence=0,Brightness=bright or 1,SizingMode=E.SurfaceGuiSizingMode.FixedSize,
   CanvasSize=Vector2.new(512,math.clamp(math.floor(512*h/w),64,1024))},p)
  local holder=g
  if clip then holder=new("Frame",{BackgroundTransparency=1,Size=UDim2.fromScale(1,1),ClipsDescendants=true},g)end
  return new("ImageLabel",{BackgroundTransparency=1,Size=UDim2.fromScale(1,1),Image=img,ImageColor3=color,ImageTransparency=tr or 0},holder),g,p
 end
 self.glow={}
 if tex("haze")then -- glow band behind the crowd so the silhouettes read against light, not black on black
  local gcol=col:Lerp(Color3.fromRGB(80,110,200),.6)
  for i=-2,2 do table.insert(self.glow,(card("GlowBand",i*36,138,24,82,40,tex("haze"),gcol,.75,1.4)))end
 end
 if tex("crowd")then
  local cc=Color3.fromRGB(78,92,130)
  for i=-3,3 do card("CrowdLow",i*28,112,12,58,16,tex("crowd"),cc,0,1.2)end
  for i=-2,3 do card("CrowdHigh",i*28-14,124,27,64,17,tex("crowd"),cc:Lerp(Color3.new(),.25),0,1)end
 end
 self.rigs={}
 if tex("rig")then
  for i=-2,2 do table.insert(self.rigs,{label=(card("Rig",i*36,150,58,74,18,tex("rig"),Color3.fromRGB(255,240,215),.82,1.5)),order=math.abs(i)})end
 end
 -- volumetric shafts from the rig lamps to sweeping floor targets (Beams, top of the strip = lamp), each with a floor pool
 self.shafts={}
 local shaftTex=tex("shaft")
 if shaftTex then
  local angles=low and {-36,36}or {-72,-36,36,72}
  for i,a in angles do
   local src=part({Name="ShaftSrc",Size=Vector3.one,Transparency=1,CFrame=O*CFrame.new(math.sin(rad(a))*148,56,math.cos(rad(a))*148)},f)
   local a0=new("Attachment",{},src)
   local dst=part({Name="ShaftDst",Size=Vector3.one,Transparency=1,CFrame=O},f)
   local a1=new("Attachment",{},dst)
   local b=new("Beam",{Attachment0=a0,Attachment1=a1,FaceCamera=true,Segments=1,Width0=4,Width1=26,LightEmission=1,LightInfluence=0,
    Texture=shaftTex,TextureMode=E.TextureMode.Stretch,Color=CS(i%2==1 and col or Color3.fromRGB(200,220,255)),Brightness=1.2,Transparency=NS(1),Enabled=false},src)
   local pool=flat("ShaftPool",14,14,O,T314.flare,i%2==1 and col or Color3.fromRGB(200,220,255),1,1)
   table.insert(self.shafts,{b=b,dst=dst,pool=pool,poolP=pool.Parent.Parent,base=rad(a*.35),R=14+(i%2)*12,ph=i*1.7,order=math.abs(a)>40 and 2 or 1})
  end
 end
 -- holographic emblem behind the hero (no text): crest + a slowly turning segmented ring. Preview finding: a fixed emblem
 -- drifted to the frame edge on the 3/4 shots and out-shouted the hero, so it follows the camera axis at 46 studs, peak ~55%
 if tex("emblem")then
  local p=part({Name="Emblem",Size=V3(30,30,.05),Transparency=1,CFrame=O*CFrame.lookAt(V3(0,PT+H*.6+5,46),V3(0,PT+H*.6+5,0))},f)
  self.emblemP=p -- re-centred behind the hero on the live camera axis every frame (frames the pose in every shot)
  local g=new("SurfaceGui",{Face=E.NormalId.Front,LightInfluence=0,Brightness=1.6,SizingMode=E.SurfaceGuiSizingMode.FixedSize,CanvasSize=Vector2.new(512,512)},p)
  self.emblem=new("ImageLabel",{BackgroundTransparency=1,Size=UDim2.fromScale(.8,.8),Position=UDim2.fromScale(.1,.1),Image=tex("emblem"),ImageColor3=col,ImageTransparency=1},g)
  if tex("emblemRing")then self.emblemRing=new("ImageLabel",{BackgroundTransparency=1,Size=UDim2.fromScale(1,1),Image=tex("emblemRing"),ImageColor3=col:Lerp(C.cyan,.3),ImageTransparency=1},g)end
 end
 -- drifting haze cards low over the floor (tiled image scrolled sideways)
 self.haze={}
 if tex("haze")and not low then
  for i,spec in {{-40,66,5},{12,78,6.5},{48,70,4.5},{-12,88,8}}do
   local l=card("Haze",spec[1],spec[2],spec[3],92,14,tex("haze"),Color3.fromRGB(120,140,190),.55,.9,true)
   l.ScaleType=E.ScaleType.Tile;l.TileSize=UDim2.fromScale(1/3,1);l.Size=UDim2.fromScale(1.5,1)
   table.insert(self.haze,{l=l,speed=.012+.006*i,dir=i%2==0 and 1 or -1})
  end
 end
 -- deep background bokeh and crowd camera flashes (spatial particles inside box volumes)
 local function carrier(name,cf,size)return part({Name=name,Size=size or Vector3.one,Transparency=1,CFrame=cf},f)end
 if tex("bokeh")and not low then
  new("ParticleEmitter",{Texture=tex("bokeh"),Shape=E.ParticleEmitterShape.Box,ShapeStyle=E.ParticleEmitterShapeStyle.Volume,Rate=5,
   Lifetime=NR(5,7),Speed=NR(.4,1),SpreadAngle=Vector2.new(180,180),LightEmission=1,LightInfluence=0,Color=CS(col,C.gold),
   Size=NS({kp(0,1.5),kp(.5,3.2),kp(1,2)}),Transparency=NS({kp(0,1),kp(.3,.6),kp(.7,.65),kp(1,1)}),ZOffset=-2},carrier("Bokeh",O*CFrame.new(0,26,100),V3(150,30,6)))
 end
 self.flashes={}
 for _,a in(low and {0}or {-50,0,50})do
  local pos=V3(math.sin(rad(a))*114,18,math.cos(rad(a))*114)
  table.insert(self.flashes,new("ParticleEmitter",{Texture=T314.star,Shape=E.ParticleEmitterShape.Box,ShapeStyle=E.ParticleEmitterShapeStyle.Volume,
   Rate=0,Lifetime=NR(.05,.09),Speed=NR(0),LightEmission=1,LightInfluence=0,Color=CS(Color3.fromRGB(255,250,240)),Size=NS(1.6),
   Rotation=NR(0,90),Transparency=NS(.05)},carrier("Flashes",O*CFrame.lookAt(pos,V3(0,18,0)),V3(50,18,3))))
 end
 -- lights: warm key spot from the front, signature-colour rim behind (point) + two rim spots, cool fill
 local key=carrier("Key",O*CFrame.lookAt(V3(0,34,-12),V3(0,PT+H*.6,0)))
 self.key=new("SpotLight",{Face=E.NormalId.Front,Angle=30,Range=70,Brightness=1,Color=Color3.fromRGB(255,238,210),Shadows=true},key)
 local hubP=carrier("RayHub",O*CFrame.new(0,PT+H*.68,7));self.rayHub=hubP
 self.rim=new("PointLight",{Color=col,Range=18,Brightness=1.2},hubP)
 self.rimSpots={}
 for _,x in {-9,9}do
  local p=carrier("RimSpot",O*CFrame.lookAt(V3(x,PT+H*1.4,8),V3(0,PT+H*.6,0)))
  table.insert(self.rimSpots,new("SpotLight",{Face=E.NormalId.Front,Angle=40,Range=24,Brightness=0,Color=col,Shadows=false},p))
 end
 new("PointLight",{Color=Color3.fromRGB(190,215,255),Range=14,Brightness=.9},carrier("Fill",O*CFrame.new(0,PT+H*.7,-9)))
 -- god rays behind the winner (Beams, textured, camera-facing), wake on the first contact, flare on the release
 local a0=new("Attachment",{Name="Hub"},hubP)
 self.rays={}
 local nr=low and 8 or 12
 for i=1,nr do
  local a1=new("Attachment",{Name="Ray"..i},hubP)
  local b=new("Beam",{Attachment0=a0,Attachment1=a1,FaceCamera=true,Segments=1,Width0=.8,Width1=i%2==0 and 9 or 14,LightEmission=1,LightInfluence=0,
   Texture=T314.ray,TextureMode=E.TextureMode.Stretch,Color=CS(i%3==0 and C.cyan or col),Brightness=1.6,Transparency=NS(1),Enabled=false},hubP)
  table.insert(self.rays,{a=a1,b=b,angle=rad(i*(360/nr)+(i%2)*9),len=i%2==0 and 52 or 70})
 end
end
function Scene:_buildVFX(f)
 local O,C,col,hot,id=self.O,A.C,self.col,self.hot,self.id
 local low,reduced=self.opts.low,self.opts.reduced
 local H,s=self.H,self.s
 local q=(reduced and .6 or 1)*(low and .5 or 1) -- particle count scale
 self.q=q
 local land=O*CFrame.new(0,PT,0)
 local hub=part({Name="FX330",Size=Vector3.one,Transparency=1,CFrame=land},f);self.hub=hub
 local function att(name,pos,parent)return new("Attachment",{Name=name,Position=pos or V3()},parent or hub)end
 local function emitter(parent,props)
  local e=new("ParticleEmitter",{Rate=0,LightInfluence=0,Enabled=true},parent)
  for k,v in props do e[k]=v end;return e
 end
 local function carrier(name,cf,size)return part({Name=name,Size=size or Vector3.one,Transparency=1,CFrame=cf},f)end
 self.carrier=carrier
 -- charging point (camera-facing flare card on two attachments) + converging streaks + light (V1, V2, V4)
 self.cardA=att("Card0",V3(0,1.4,0));self.cardB=att("Card1",V3(0,1.4,0))
 self.card=new("Beam",{Attachment0=self.cardA,Attachment1=self.cardB,FaceCamera=true,Segments=1,Width0=0,Width1=0,Texture=T314.flare,
  TextureMode=E.TextureMode.Stretch,LightEmission=1,LightInfluence=0,Brightness=reduced and 1.5 or 3,Color=CS(hot),Transparency=NS(0),Enabled=false},hub)
 self.shell=carrier("Gather",land*CFrame.new(0,1.4,0),V3(9,9,9))
 self.gather=emitter(self.shell,{Texture=T314.spark,Shape=E.ParticleEmitterShape.Sphere,ShapeStyle=E.ParticleEmitterShapeStyle.Surface,
  ShapeInOut=E.ParticleEmitterShapeInOut.Inward,Speed=NR(9,13),Lifetime=NR(.36,.44),Orientation=E.ParticleOrientation.VelocityParallel,
  LightEmission=1,Color=CS(col,hot),Size=NS({kp(0,.15),kp(.5,.35),kp(1,.06)}),Squash=NS(1.2),Transparency=NS({kp(0,1),kp(.25,.15),kp(1,.7)})})
 self.chargeLight=new("PointLight",{Color=col,Range=12,Brightness=0},self.shell)
 -- energy column (scrolling core + soft glow), floor -> 46 studs
 local c0,c1=att("Col0",V3(0,0,0)),att("Col1",V3(0,46,0))
 self.colCore=new("Beam",{Attachment0=c0,Attachment1=c1,Texture=T314.column,TextureMode=E.TextureMode.Wrap,TextureLength=9,TextureSpeed=2.5,FaceCamera=true,
  Segments=4,Width0=0,Width1=0,LightEmission=1,LightInfluence=0,Brightness=2.5,Color=CS(hot,col),Transparency=NS({kp(0,0),kp(.6,.15),kp(1,1)}),Enabled=false},hub)
 self.colGlow=new("Beam",{Attachment0=c0,Attachment1=c1,Texture=T314.ray,TextureMode=E.TextureMode.Stretch,FaceCamera=true,Segments=2,Width0=0,Width1=0,
  LightEmission=1,LightInfluence=0,Brightness=1.5,Color=CS(col),Transparency=NS(.45),Enabled=false},hub)
 -- contact flare, floor rings, release halo, sparks
 self.flare=emitter(att("Flare",V3(0,1.3,0)),{Texture=T314.flare,Lifetime=NR(.2),Speed=NR(0),LightEmission=1,Color=CS(hot),ZOffset=2,
  Size=NS({kp(0,reduced and 3 or 5),kp(.3,reduced and 6 or 10),kp(1,reduced and 7 or 12)}),Transparency=NS({kp(0,reduced and .35 or 0),kp(.4,.3),kp(1,1)}),Rotation=NR(-8,8)})
 local ringA,floorA=att("Ring",V3(0,.15,0)),att("FloorRing",V3(0,-PT+.15,0)) -- podium top / arena floor (rings never hang over an edge)
 local flatP={Texture=T314.ring,Orientation=E.ParticleOrientation.VelocityPerpendicular,EmissionDirection=E.NormalId.Top,Speed=NR(.01),LightEmission=1}
 local function ringEmitter(parent,extra)local p={};for k,v in flatP do p[k]=v end;for k,v in extra do p[k]=v end;return emitter(parent,p)end
 self.ringFast=ringEmitter(ringA,{Lifetime=NR(.3),Color=CS(hot,col),Size=NS({kp(0,1),kp(.4,5),kp(1,6.2)}),Transparency=NS({kp(0,0),kp(.55,.35),kp(1,1)}),ZOffset=.3})
 self.ringWide=ringEmitter(floorA,{Lifetime=NR(.75),Color=CS(hot,col),Size=NS({kp(0,9.6),kp(.4,20),kp(1,28)}),Transparency=NS({kp(0,.45),kp(.5,.65),kp(1,1)})})
 self.haloA=att("Halo",V3(0,H*.55,0))
 self.halo=ringEmitter(self.haloA,{Lifetime=NR(.45),Color=CS(hot,col),Size=NS({kp(0,1),kp(.4,5),kp(1,7.5)}),Transparency=NS({kp(0,.1),kp(.6,.45),kp(1,1)})})
 self.sparks=emitter(att("Sparks",V3(0,.5,0)),{Texture=T314.spark,Orientation=E.ParticleOrientation.VelocityParallel,EmissionDirection=E.NormalId.Top,
  SpreadAngle=Vector2.new(68,68),Speed=NR(24,46),Drag=2.2,Acceleration=V3(0,-40,0),Lifetime=NR(.35,.75),LightEmission=1,Color=CS(hot,col),
  Size=NS({kp(0,.6),kp(1,.12)}),Squash=NS(1.4),Transparency=NS({kp(0,0),kp(.7,.2),kp(1,1)})})
 if not low then -- radial dust: the attachment is turned between single Emits so each puff leaves along its own spoke
  self.dustA=att("Dust",V3(0,.5,0))
  self.dust=emitter(self.dustA,{Texture=T314.dust,FlipbookLayout=E.ParticleFlipbookLayout.Grid4x4,FlipbookMode=E.ParticleFlipbookMode.OneShot,
   Lifetime=NR(.8,1.1),Speed=NR(5,8),Drag=4,EmissionDirection=E.NormalId.Front,SpreadAngle=Vector2.new(8,5),Acceleration=V3(0,.6,0),
   LightEmission=.04,LightInfluence=.45,Color=CS(Color3.fromRGB(128,134,150)),Size=NS({kp(0,.8),kp(1,3)}),Transparency=NS({kp(0,.55),kp(1,.75)}),
   Rotation=NR(0,360),RotSpeed=NR(-40,40)})
  self.floorDustA=att("FloorDust",V3(0,-PT+.5,0))
  self.floorDust=self.dust:Clone();self.floorDust.Speed=NR(12,19);self.floorDust.Drag=2.6;self.floorDust.Lifetime=NR(.9,1.4)
  self.floorDust.Size=NS({kp(0,1.8),kp(1,5.4)});self.floorDust.Transparency=NS({kp(0,.15),kp(1,.5)});self.floorDust.Color=CS(Color3.fromRGB(170,176,192));self.floorDust.Parent=self.floorDustA
 end
 -- glowing floor cracks + scorch + a light flash on the contact
 local crackP=carrier("Crack",land*CFrame.new(0,.03,0),V3(10,.05,10))
 local cg=new("SurfaceGui",{Face=E.NormalId.Top,LightInfluence=0,Brightness=reduced and 1 or 1.6,SizingMode=E.SurfaceGuiSizingMode.FixedSize,CanvasSize=Vector2.new(512,512)},crackP)
 self.crack=new("ImageLabel",{BackgroundTransparency=1,Size=UDim2.fromScale(1,1),Image=T314.crack,ImageColor3=col,ImageTransparency=1},cg)
 self.scorch=new("Decal",{Face=E.NormalId.Top,Texture=T314.scorch,Transparency=1},crackP)
 self.flashLight=new("PointLight",{Color=col,Range=24,Brightness=0},crackP)
 self.crackGui=cg
 -- release: radial sparks + stars + chest flare from the torso, aura wisps in a box that follows the torso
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
 self.embers=emitter(carrier("Embers",land,V3(11,.5,11)),{Texture=TX.embers,Shape=E.ParticleEmitterShape.Box,ShapeStyle=E.ParticleEmitterShapeStyle.Volume,
  Lifetime=NR(1.4,2.4),Speed=NR(2,5),EmissionDirection=E.NormalId.Top,SpreadAngle=Vector2.new(25,25),Acceleration=V3(0,3,0),LightEmission=1,
  Color=CS(col,C.gold),Size=NS({kp(0,.3),kp(1,0)}),Transparency=NS({kp(0,.1),kp(1,1)})})
 -- confetti (tumbling flipbook slips, up to four colours)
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
 -- trails on the actor + the fall streak; Highlight for the impact frame / rim pop
 self.trails={}
 if self.actor then
  local mdl=self.actor.model
  local life=id=="V3"and .26 or .16
  local function trail(partName,key,y0,y1,lt)
   local p=mdl:FindFirstChild(partName);if not p then return end
   local t0=new("Attachment",{Name="MVP330_"..key.."0",Position=V3(0,y0,0)*s},p)
   local t1=new("Attachment",{Name="MVP330_"..key.."1",Position=V3(0,y1,0)*s},p)
   self.trails[key]=new("Trail",{Attachment0=t0,Attachment1=t1,Lifetime=lt,MinLength=.05,LightEmission=1,LightInfluence=0,Brightness=1.3,
    Texture=T314.column,TextureMode=E.TextureMode.Wrap,TextureLength=3,Color=CS(hot,col),Transparency=NS({kp(0,.15),kp(1,1)}),
    WidthScale=NS({kp(0,1),kp(1,.15)}),Enabled=false},p)
  end
  trail("Right Arm","RHand",-.5,-1,life);trail("Left Arm","LHand",-.5,-1,life)
  trail("Right Leg","RFoot",-.5,-1,life*.9);trail("Left Leg","LFoot",-.5,-1,life*.9)
  local tor=mdl:FindFirstChild("Torso")
  if tor then
   local f0=new("Attachment",{Name="MVP330_Fall0",Position=V3(-.5,.3,0)*s},tor);local f1=new("Attachment",{Name="MVP330_Fall1",Position=V3(.5,.3,0)*s},tor)
   self.trails.Fall=new("Trail",{Attachment0=f0,Attachment1=f1,Lifetime=.2,MinLength=.05,LightEmission=1,LightInfluence=0,Brightness=1.2,
    Texture=T314.column,TextureMode=E.TextureMode.Wrap,TextureLength=4,Color=CS(hot,col),Transparency=NS({kp(0,.5),kp(1,1)}),WidthScale=NS({kp(0,1),kp(1,.3)}),Enabled=false},tor)
  end
  -- Adornee is set on first use: CinematicActors104 deletes overlays adorned to its double when they are added
  self.hl=new("Highlight",{Enabled=false,DepthMode=E.HighlightDepthMode.Occluded,FillColor=col,OutlineColor=col,FillTransparency=1,OutlineTransparency=1},f)
 end
 -- per-variant signature layers
 if id=="V1"then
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
  if tex("speedlines")and not reduced then -- impact-frame speed lines: a square camera-facing card 7 studs behind the hero
   local l0=new("Attachment",{Name="SL0",Position=V3(0,-20,0)},self.rayHub);local l1=new("Attachment",{Name="SL1",Position=V3(0,20,0)},self.rayHub)
   self.speed=new("Beam",{Attachment0=l0,Attachment1=l1,FaceCamera=true,Segments=1,Width0=40,Width1=40,Texture=tex("speedlines"),TextureMode=E.TextureMode.Stretch,
    LightEmission=.5,LightInfluence=0,Brightness=.9,Color=CS(self.hot),Transparency=NS(.3),Enabled=false},self.rayHub)
   -- preview finding: black lines vanished on the dark arena once the frame is graded down, so they are hero-tint lines
   -- (the grade turns them grey; thin and 70% opaque, not a flash)
  end
 elseif id=="V2"then
  self.debris=not low and emitter(att("Debris",V3(0,.4,0)),{Texture=TX.rocks,EmissionDirection=E.NormalId.Top,SpreadAngle=Vector2.new(55,55),Speed=NR(14,26),
   Acceleration=V3(0,-55,0),Lifetime=NR(.7,1.1),LightEmission=0,LightInfluence=1,Color=CS(Color3.fromRGB(70,74,88)),Size=NS({kp(0,.45),kp(1,.3)}),
   Rotation=NR(0,360),RotSpeed=NR(-300,300)})or nil
  if tex("crater")then
   self.crater=new("ImageLabel",{BackgroundTransparency=1,AnchorPoint=Vector2.new(.5,.5),Position=UDim2.fromScale(.5,.5),Size=UDim2.fromScale(.9,.9),
    Image=tex("crater"),ImageColor3=hot,ImageTransparency=1,ZIndex=2},self.crackGui)
  end
  self.roarP=carrier("Roar",land*CFrame.new(0,H*.85,0))
  self.roar=emitter(self.roarP,{Texture=T314.ring,Lifetime=NR(.45),Speed=NR(0),LightEmission=1,Color=CS(hot,col),ZOffset=1,
   Size=NS({kp(0,1.5*s),kp(1,14*s)}),Transparency=NS({kp(0,reduced and .55 or .25),kp(.6,.6),kp(1,1)})})
 elseif id=="V3"then
  if tex("swirl")then
   self.spinP=carrier("Spin",land*CFrame.new(0,H*.55,0))
   self.spin=emitter(self.spinP,{Texture=tex("swirl"),Lifetime=NR(.22),Speed=NR(0),LightEmission=1,Color=CS(hot,col),
    Size=NS({kp(0,2.6*s),kp(1,3.8*s)}),Transparency=NS({kp(0,.15),kp(1,1)})})
  end
  local ra=self.actor and self.actor.model:FindFirstChild("Right Arm")
  if ra then self.glint=emitter(new("Attachment",{Name="MVP330_Glint",Position=V3(0,-1.05,0)*s},ra),{Texture=T314.flare,Lifetime=NR(.25),Speed=NR(0),
   LightEmission=1,Color=CS(hot),Size=NS({kp(0,.5),kp(.3,2.4),kp(1,3)}),Transparency=NS({kp(0,reduced and .5 or .1),kp(1,1)}),ZOffset=2})end
 elseif id=="V4"then
  self.vortex={}
  for i=1,low and 2 or 3 do
   local a=att("Vortex"..i,V3(2.6*s,.2,0))
   self.vortex[i]={a=a,e=emitter(a,{Texture=T314.spark,EmissionDirection=E.NormalId.Top,Speed=NR(6,10),Lifetime=NR(.45,.7),LockedToPart=true,
    Orientation=E.ParticleOrientation.VelocityParallel,LightEmission=1,Color=CS(hot,col),Size=NS({kp(0,.3),kp(1,.08)}),Squash=NS(1.6),
    Transparency=NS({kp(0,.6),kp(.2,.1),kp(1,1)})}),phase=i*2*math.pi/(low and 2 or 3)}
  end
  if tex("swirl")then
   self.swirlP=carrier("SwirlRings",land*CFrame.new(0,H*.45,0),V3(.1,H*.9,.1))
   self.swirls=emitter(self.swirlP,{Texture=tex("swirl"),Shape=E.ParticleEmitterShape.Box,ShapeStyle=E.ParticleEmitterShapeStyle.Volume,
    Orientation=E.ParticleOrientation.VelocityPerpendicular,EmissionDirection=E.NormalId.Top,Speed=NR(.01),Lifetime=NR(.35,.5),LightEmission=1,
    Color=CS(hot,col),Size=NS({kp(0,3*s),kp(1,6*s)}),Transparency=NS({kp(0,.5),kp(.3,.25),kp(1,1)}),Rotation=NR(0,360),RotSpeed=NR(300,500)})
  end
  if not low then
   self.pebbles=emitter(carrier("Pebbles",land*CFrame.new(0,.15,0),V3(9,.2,9)),{Texture=TX.rocks,Shape=E.ParticleEmitterShape.Box,EmissionDirection=E.NormalId.Top,
    Speed=NR(.5,1.5),Acceleration=V3(0,5,0),Lifetime=NR(1.4,1.8),LightEmission=0,LightInfluence=1,Color=CS(Color3.fromRGB(80,84,98)),
    Size=NS({kp(0,.35),kp(1,.3)}),Transparency=NS({kp(0,1),kp(.15,0),kp(.85,0),kp(1,1)}),Rotation=NR(0,360),RotSpeed=NR(-60,60)})
  end
  local gp=carrier("ChargeRing",land*CFrame.new(0,.035,0),V3(9.4,.05,9.4))
  local gg=new("SurfaceGui",{Face=E.NormalId.Top,LightInfluence=0,Brightness=1.4,SizingMode=E.SurfaceGuiSizingMode.FixedSize,CanvasSize=Vector2.new(512,512)},gp)
  self.chargeRing=new("ImageLabel",{BackgroundTransparency=1,Size=UDim2.fromScale(1,1),Image=T314.ring,ImageColor3=col,ImageTransparency=1},gg)
  self.shockP=carrier("Shock",land*CFrame.new(0,H*.55,0))
  self.shock=emitter(self.shockP,{Texture=T314.ring,Lifetime=NR(.45),Speed=NR(0),LightEmission=1,Color=CS(hot,col),ZOffset=1,
   Size=NS({kp(0,2*s),kp(.35,18*s),kp(1,26*s)}),Transparency=NS({kp(0,reduced and .45 or .05),kp(.5,.5),kp(1,1)})})
 elseif id=="V5"then
  self.footA=att("Foot",V3(0,.15,0))
  if not low then
   self.footDust=emitter(self.footA,{Texture=T314.dust,FlipbookLayout=E.ParticleFlipbookLayout.Grid4x4,FlipbookMode=E.ParticleFlipbookMode.OneShot,
    EmissionDirection=E.NormalId.Top,SpreadAngle=Vector2.new(80,80),Speed=NR(1.5,3),Drag=3,Acceleration=V3(0,.4,0),Lifetime=NR(.6,.9),
    LightEmission=.04,LightInfluence=.5,Color=CS(Color3.fromRGB(150,154,168)),Size=NS({kp(0,.5*s),kp(1,1.6*s)}),Transparency=NS({kp(0,.45),kp(1,1)}),
    Rotation=NR(0,360),RotSpeed=NR(-30,30)})
  end
  self.footRing=ringEmitter(self.footA,{Lifetime=NR(.3),Color=CS(hot,col),Size=NS({kp(0,.4*s),kp(1,2.6*s)}),Transparency=NS({kp(0,.45),kp(1,1)})})
  self.stepState={}
  if tex("shimmer")and not low then
   local s0=att("Shim0",V3(0,0,2.2*s));local s1=att("Shim1",V3(0,H*1.25,2.2*s))
   self.shimmer=new("Beam",{Attachment0=s0,Attachment1=s1,FaceCamera=true,Segments=1,Width0=7*s,Width1=8*s,Texture=tex("shimmer"),
    TextureMode=E.TextureMode.Wrap,TextureLength=H*.7,TextureSpeed=-.6,LightEmission=.6,LightInfluence=0,Brightness=1,
    Color=CS(col:Lerp(Color3.fromRGB(255,170,90),.5)),Transparency=NS(1),Enabled=false},hub)
  end
 end
end
-- the name card (Arcade310 kit, unchanged from 314)
function Scene:_banner()
 local gui=self.opts.gui;if not gui then return end
 local d=self.data;local C=A.C
 local ui=new("Frame",{Name="MVP310UI",BackgroundTransparency=1,Size=UDim2.fromScale(1,1),ZIndex=1},gui);self.ui=ui
 self.barT=new("Frame",{Name="BarTop",BackgroundColor3=Color3.new(),BorderSizePixel=0,Size=UDim2.new(1,0,0,0),ZIndex=40},ui)
 self.barB=new("Frame",{Name="BarBottom",BackgroundColor3=Color3.new(),BorderSizePixel=0,AnchorPoint=Vector2.new(0,1),Position=UDim2.fromScale(0,1),Size=UDim2.new(1,0,0,0),ZIndex=40},ui)
 self.tint=new("Frame",{Name="Flash",BackgroundColor3=self.col,BorderSizePixel=0,BackgroundTransparency=1,Size=UDim2.fromScale(1,1),ZIndex=45},ui)
 self.fade=new("Frame",{Name="Fade",BackgroundColor3=Color3.new(),BorderSizePixel=0,BackgroundTransparency=0,Size=UDim2.fromScale(1,1),ZIndex=50},ui)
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
 self.glintBar=new("Frame",{Name="Glint",BackgroundColor3=Color3.new(1,1,1),BorderSizePixel=0,Size=UDim2.fromOffset(70,62),Position=UDim2.fromOffset(-90,20),
  Rotation=12,ZIndex=27,BackgroundTransparency=1},card)
 new("UIGradient",{Transparency=NS({kp(0,1),kp(.5,.35),kp(1,1)})},self.glintBar)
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
------------------------------------------------------------------------------------------------------------------------
-- per-frame helpers
------------------------------------------------------------------------------------------------------------------------
-- lightning (V1): re-seeded every 0.05 s (one trunk between fixed endpoints, mid points wander <= 2.6 studs)
function Scene:_bolt(on,t,width,tr)
 for _,b in self.bolts do self:_set(b,"Enabled",on)end
 for _,b in self.branches do self:_set(b,"Enabled",on and width>6)end
 if not on then return end
 local seed=self.opts.reduced and 1 or math.floor(t*20)
 if seed~=self.boltSeed then
  self.boltSeed=seed
  local rng=Random.new(seed*7+330)
  local sky,ground=self.boltAtt[0].Position,self.boltAtt[4].Position
  for i=1,3 do self.boltAtt[i].Position=sky:Lerp(ground,i/4)+V3(rng:NextNumber(-2.6,2.6),rng:NextNumber(-1.5,1.5),rng:NextNumber(-1.5,1.5))end
  for i=1,2 do self.brAtt[i].Position=self.boltAtt[i].Position+V3(rng:NextNumber(5,9)*(i==1 and 1 or -1),-rng:NextNumber(5,9),rng:NextNumber(-2,2))end
  for i,b in self.bolts do b.Texture=T314.bolt[(i+seed)%3+1]end
 end
 if self.boltW~=width or self.boltT~=tr then
  self.boltW,self.boltT=width,tr
  local trn=NS(tr)
  for _,b in self.bolts do b.Width0=width;b.Width1=width;b.Transparency=trn end
 end
end
function Scene:_dustRing(n,floor)
 if not self.dust then return end
 local rng=Random.new(floor and 37 or 31)
 local a,e=floor and self.floorDustA or self.dustA,floor and self.floorDust or self.dust
 for i=1,n do
  local yaw=(i+rng:NextNumber(-.3,.3))/n*math.pi*2
  a.CFrame=CFrame.new(0,floor and -PT+.5 or .5,0)*CFrame.Angles(0,yaw,0)*CFrame.new(0,0,floor and -7.8 or -.6)
  e:Emit(1)
 end
end
-- V5: footstep puffs from the actor's real foot plants (hysteresis: a foot must lift > .35 studs, then land < .12 studs)
local function floorAt(r)return r<=5 and PT or r<=6 and 3 or r<=7.5 and 1.6 or 0 end
function Scene:_steps(t)
 local mdl=self.actor and self.actor.model;if not mdl then return end
 for _,n in LEGS do
  local leg=mdl:FindFirstChild(n)
  if leg then
   local lp=self.O:PointToObjectSpace((leg.CFrame*CFrame.new(0,-leg.Size.Y/2,0)).Position)
   local fy=floorAt(math.sqrt(lp.X*lp.X+lp.Z*lp.Z))
   local h=lp.Y-fy
   if h>.35*self.s then self.stepState[n]=true
   elseif self.stepState[n]and h<.12*self.s then
    self.stepState[n]=false;self.stepped=true
    self.footA.Position=V3(lp.X,fy-PT+.15,lp.Z)
    if self.footDust then self.footDust:Emit(math.max(1,math.floor(4*self.q+.5)))end
    self.footRing:Emit(1)
    self:_sound("thud",math.floor(t*100)/100,t,.35,1.3)
   end
  end
 end
end
------------------------------------------------------------------------------------------------------------------------
-- Update: returns the camera CFrame and field of view for scene time t; endAt = when the cut back to the game finishes
------------------------------------------------------------------------------------------------------------------------
function Scene:Update(t,endAt)
 endAt=endAt or S.END
 local O,H,s,id=self.O,self.H,self.s,self.id
 local reduced,low=self.opts.reduced,self.opts.low
 local col=self.col
 local tL,tI,tC,tR,tH,hs=self.tL,self.tI,self.tC,self.tR,self.tH,self.hs
 local ta=t<tI and t or(t<tI+hs and tI or t-hs) -- clip clock, held through the hit-stop
 if self.actor and self.tracks then
  local breath=ta>self.length and math.sin((ta-self.length)*2.2)or 0
  self.actor:Pose(self.base,clipPose(self.tracks,math.min(ta,self.length),s,breath))
 end
 local torso=self.torso and O:PointToObjectSpace(self.torso.Position)or V3(0,PT+H*.55,0)
 local landed=t>=tL
 local dropIn=id~="V5" -- V1-V4 arrive from above / behind; V5 walks in
 -- ANTICIPATION (V1, V2, V4): darkness, a charging point on the podium, converging streaks
 local pre=(dropIn and t<tL)and ramp(0,tL,t)or 0
 local w=(dropIn and id~="V3"and t<tL)and(.6+3*pre*pre)*(reduced and .7 or 1)*(reduced and 1 or(1+.12*math.sin(t*47)))or 0
 self.cardA.Position=V3(0,1.4-w/2,0);self.cardB.Position=V3(0,1.4+w/2,0)
 self.card.Width0=w;self.card.Width1=w;self:_set(self.card,"Enabled",w>0)
 self.chargeLight.Brightness=(id=="V4"and t>=tC and t<tR)and(reduced and 1.2 or 2.6)*ramp(tC,tR,t)or w>0 and(reduced and 1 or 2)*pre or 0
 self.scorch.Transparency=(landed and id~="V5"and id~="V3")and(.25+.75*ramp(endAt-.4,endAt,t))or 1-(w>0 and .4*pre or 0)
 if t>=tC-.05 then self.shell.CFrame=O*CFrame.new(torso+V3(0,.3*s,0))end
 local gatherRate=(w>0 and(20+60*pre))or(t>=tC and t<tR and(id=="V4"and 40+60*ramp(tC,tR,t)or 70))or 0
 self.gather.Rate=gatherRate*self.q
 -- TRAILS: the fall streak (V1/V2), limb arcs through the flip (V3), hands on the release swing
 local tr=self.trails
 local function trail(key,on)if tr[key]then self:_set(tr[key],"Enabled",on==true)end end
 trail("Fall",(id=="V1"or id=="V2")and t>=.12 and t<tI)
 local flip=id=="V3"and t<tL
 local swingA,swingB=tC,tR+.14
 trail("RHand",flip or(t>=swingA and t<swingB and id~="V5"))
 trail("LHand",flip or(t>=swingA and t<swingB and(id=="V2"or id=="V4")))
 trail("RFoot",flip);trail("LFoot",flip)
 -- VARIANT SIGNATURES -------------------------------------------------------------------------------------------------
 local frame,flash=false,0
 if id=="V1"then
  if t<tI-.07 then self:_bolt(t>=tI-.32 and(reduced or math.floor(t*30)%3~=2),t,4,.55) -- wisps flicker 2 on / 1 off
  elseif t<tI+(reduced and .08 or .12)then self:_bolt(true,t,11,reduced and .25 or 0)
  else self:_bolt(false,t,0,1)end
  if not reduced and t>=tI then if t<tI+.034 then flash=.24 elseif t<tI+.1 then frame=true end end
  if self.speed then self:_set(self.speed,"Enabled",frame)end
 elseif id=="V2"then
  if self.crater then
   local k=t-tI
   if k>=0 then
    self.crater.Size=UDim2.fromScale(.6+.3*smooth(k/.08),.6+.3*smooth(k/.08))
    self.crater.ImageTransparency=.05+.95*ramp(.25,1.4,k)
    self.crater.ImageColor3=self.hot:Lerp(col,ramp(0,.4,k))
   end
  end
  if not reduced and t>=tI and t<tI+.034 then flash=.2 end
  for i,dt in {0,.09,.18}do self:_once("roar"..i,t,tR+dt,function()
   if self.head then self.roarP.CFrame=CFrame.new(self.head.Position)end
   self.roar:Emit(1)
  end)end
  self:_once("roarDust",t,tR+.05,function()self:_dustRing(10,false)end)
 elseif id=="V3"then
  if self.spin and t<tL and t>=.05 and self.torso then
   local step=math.floor(t/.045)
   if step~=self.spinStep then
    self.spinStep=step
    self.spinP.CFrame=self.torso.CFrame
    local cam=self.lastCam
    if cam then
     local up=self.torso.CFrame.UpVector
     self.spin.Rotation=NR(math.deg(math.atan2(up:Dot(cam.RightVector),up:Dot(cam.UpVector))))
    end
    self.spin:Emit(1)
   end
  end
  self:_once("glint",t,tR,function()if self.glint then self.glint:Emit(1)end end)
 elseif id=="V4"then
  local ch=(t>=tC and t<tR)and ramp(tC,tR,t)or 0
  local spin=1.5*(t-tC)+3*math.max(0,t-tC)^2 -- radians; accelerates through the charge
  for _,v in self.vortex do
   local a=spin+v.phase
   v.a.CFrame=CFrame.new(math.cos(a)*2.6*s,.2,math.sin(a)*2.6*s)
   v.e.Rate=ch>0 and(10+34*ch)*self.q or 0
  end
  if self.swirls then self.swirls.Rate=ch>0 and(4+14*ch)*self.q or 0 end
  if self.pebbles then self.pebbles.Rate=ch>0 and 10*(reduced and .6 or 1)or 0 end
  self.chargeRing.ImageTransparency=ch>0 and 1-.65*ch or(t>=tR and .35+.65*ramp(tR,tR+.3,t)or 1)
  self.chargeRing.Rotation=t*(40+160*ch)
  if not reduced and t>=tR and t<tR+.034 then flash=.2 end
  self:_once("shock",t,tR,function()
   self.shockP.CFrame=O*CFrame.new(torso)
   self.shock:Emit(1);self.ringWide:Emit(1)
   self.sparks:Emit(math.floor(46*self.q))
   self:_dustRing(16,true)
  end)
  self:_once("shock2",t,tR+.12,function()self.ringWide:Emit(1)end)
 elseif id=="V5"then
  if t<tR+.5 then self:_steps(t)end
  self:_once("firstPlant",t,tL+.25,function()if not self.stepped then self.footA.Position=V3(0,.15,0);self.footRing:Emit(1)end end)
  if self.shimmer then
   local sh=ramp(tL,tL+.6,t)*(1-ramp(tR,tR+.8,t))
   local q=math.floor(sh*20+.5)/20
   self:_set(self.shimmer,"Enabled",q>0)
   if q>0 and self.shimQ~=q then self.shimQ=q;self.shimmer.Transparency=NS(1-.22*q)end
  end
 end
 -- the contact stack on the first contact (V1-V3; V4 touches down lightly; V5 has none)
 if id~="V5"then
  local big=id=="V1"or id=="V2"
  self:_once("contact",t,(id=="V2"and tI)or tL,function()
   self.ringFast:Emit(1)
   self.sparks:Emit(math.floor((id=="V2"and 46 or big and 38 or id=="V3"and 18 or 10)*self.q))
   if big then self.flare:Emit(1);self:_dustRing(id=="V2"and 8 or 6,false)
    if self.debris then self.debris:Emit(reduced and 8 or 16)end
   else self:_dustRing(4,false)end
  end)
  if big then
   self:_once("ring2",t,tI+.06,function()self.ringWide:Emit(1);self:_dustRing(id=="V2"and 22 or 16,true)end)
   if id=="V2"then self:_once("ring3",t,tI+.16,function()self.ringWide:Emit(1)end)end
  end
 end
 -- energy column: the landing pop (V1, V2) or the charge column building then bursting (V4)
 local colW=(id=="V2"and 7 or id=="V1"and 5.5 or 4.6)*(reduced and .7 or 1)
 local wc=0
 if id=="V1"or id=="V2"then local k=(t-tI)/.5;if k>=0 and k<=1 then wc=colW*(1-k)^1.6 end
 elseif id=="V4"then
  if t>=tC and t<tR then wc=colW*.45*ramp(tC,tR,t)^1.5
  else local k=(t-tR)/.55;if k>=0 and k<=1 then wc=colW*1.3*(1-k)^1.4 end end
 end
 if wc>0 then
  self.colCore.Width0=wc;self.colCore.Width1=wc*.7;self.colGlow.Width0=wc*2.6;self.colGlow.Width1=wc*1.6
  self:_set(self.colCore,"Enabled",true);self:_set(self.colGlow,"Enabled",true)
 else self:_set(self.colCore,"Enabled",false);self:_set(self.colGlow,"Enabled",false)end
 local sig=self.tSig
 local qf=sig and(t-sig)/.3 or -1
 self.flashLight.Brightness=(qf>=0 and qf<1)and(reduced and 1.5 or 3)*(1-qf)^2 or 0
 self.crack.ImageTransparency=(landed and(id=="V1"or id=="V2"))and(.05+.95*ramp(tI+.35,tI+1.5,t))or 1
 -- flash (hero tint) and impact frame (V1); none with ReducedFlashes
 if self.tint then self.tint.BackgroundTransparency=1-flash end
 local cc=self.cc
 if frame then cc.Saturation=-1;cc.Contrast=.45;cc.Brightness=-.15 -- 330: -.28 crushed the darker arena to black
 else
  local pop=(t>=tR and t<tR+.25)and(1-(t-tR)/.25)or 0
  cc.Saturation=.06+.1*pop;cc.Contrast=.1+(reduced and .04 or .1)*pop;cc.Brightness=(dropIn and t<tL)and -.08*(1-pre)or -.02
 end
 local pulse=reduced and 0 or((sig and t>=sig and .5*math.exp(-(t-sig)*7)or 0)+(t>=tR and .35*math.exp(-(t-tR)*6)or 0))
 self.bloom.Intensity=.32+pulse
 -- LOOK / COIL / RELEASE (shared) -------------------------------------------------------------------------------------
 local rays=ramp(tL,tL+.6,t)*.6
 if t>=tC and t<tR then rays*=id=="V4"and(.4+.6*ramp(tC,tR,t))or .6 end
 if t>=tR then rays=.55+.6*math.exp(-(t-tR)*4)end
 rays*=reduced and .6 or 1
 local rq=math.floor(rays*40+.5)/40
 for _,r in self.rays do
  local a=r.angle+t*(reduced and .05 or .12)
  r.a.Position=V3(math.cos(a)*r.len,math.sin(a)*r.len,26)
  self:_set(r.b,"Enabled",rq>0)
  if rq>0 and r.q~=rq then r.q=rq;r.b.Transparency=NS({kp(0,1-math.min(rq,1)*.85),kp(1,1)})end
 end
 self.rim.Brightness=(t<tC and 1.2+.6*ramp(tL,tL+.5,t))or(t<tR and 1.8+.6*ramp(tC,tR,t))or 2.4-.3*ramp(tR,tR+.6,t)
 local rimS=ramp(tL-.05,tL+.25,t)*(reduced and 1.2 or 2.2)*(t>=tR and 1+.4*math.exp(-(t-tR)*4)or 1)
 for _,sp in self.rimSpots do sp.Brightness=rimS end
 self.key.Brightness=1+1*ramp(tL-.1,tL+.3,t)
 self.embers.Rate=landed and(reduced and 8 or 22)*(low and .5 or 1)or 0
 self:_once("victory",t,tR,function()
  self.burstP.CFrame=O*CFrame.new(torso+V3(0,.4*s,0))
  self.haloA.WorldPosition=(O*CFrame.new(torso)).Position
  local k=id=="V3"and .6 or 1
  self.release:Emit(math.floor(34*k*self.q))
  if not low then self.stars:Emit(math.floor((reduced and 6 or 14)*(id=="V3"and 1.4 or 1)))end
  if id~="V3"then self.chestFlare:Emit(1)end
  self.halo:Emit(1)
 end)
 if self.hl then
  local u=(t-tR)/.6
  if(frame or(u>=0 and u<1))and self.hl.Adornee~=self.actor.model then self.hl.Adornee=self.actor.model end
  if frame then self.hl.Enabled=true;self.hl.FillColor=self.hot;self.hl.FillTransparency=0;self.hl.OutlineColor=Color3.new();self.hl.OutlineTransparency=0
  elseif u>=0 and u<1 then
   self.hl.Enabled=true;self.hl.FillColor=col;self.hl.OutlineColor=self.hot
   self.hl.FillTransparency=reduced and 1 or .72+.28*math.min(1,u*2);self.hl.OutlineTransparency=(reduced and .45 or .05)+(reduced and .55 or .95)*u
  else self:_set(self.hl,"Enabled",false)end
 end
 if t>=tR-.1 or(id=="V4"and t>=tC)then self.auraP.CFrame=O*CFrame.new(torso+V3(0,-.2*s,0))end
 local auraBase=(id=="V2"and 18 or id=="V1"and 14 or id=="V4"and 16 or 10)
 local auraOn=not low and((t>=tR)or(id=="V4"and t>=tC))
 self.aura.Rate=auraOn and auraBase*((t>=tR and t<tR+.3)and 2 or(id=="V4"and t<tR and .4+.8*ramp(tC,tR,t))or 1)*(reduced and .6 or 1)or 0
 -- HOLD
 self:_once("confetti",t,tH-.3,function()for _,e in self.conf do e:Emit(low and 10 or 22)end end)
 local confRate=t>=tH-.3 and(low and 7 or 14)or 0
 for _,e in self.conf do self:_set(e,"Rate",confRate)end
 self.pool.ImageTransparency=.82-.25*ramp(tL,tL+.4,t)+.1*ramp(tR+.5,tR+1.2,t)
 -- ARENA: lights-on reveal, sweeping shafts, emblem, haze drift, crowd glow and flashes --------------------------------
 local on0,gap=(dropIn and tL-.02 or .15),(dropIn and .06 or .22)
 for _,r in self.rigs do
  local ton=on0+r.order*gap
  local v=t<ton and .82 or .82*(1-ramp(ton,ton+.12,t))
  if not reduced and t>=ton and t<ton+.14 and math.floor(t*30)%2==0 then v=math.max(v,.55)end
  self:_set(r.label,"ImageTransparency",math.floor(v*40+.5)/40)
 end
 for _,sh in self.shafts do
  local ton=on0+sh.order*gap
  local v=ramp(ton,ton+.25,t)*(reduced and .55 or 1)*(t>=tR and 1+.3*math.exp(-(t-tR)*3)or 1)
  local qv=math.floor(v*30+.5)/30
  self:_set(sh.b,"Enabled",qv>0)
  if qv>0 then
   local a=sh.base+.32*math.sin(t*(reduced and .25 or .5)+sh.ph)
   local p=V3(math.sin(a)*sh.R,.2,-math.cos(a)*sh.R*.6+6)
   sh.dst.CFrame=O*CFrame.new(p);sh.poolP.CFrame=O*CFrame.new(p.X,.05,p.Z)
   if sh.q~=qv then sh.q=qv;sh.b.Transparency=NS({kp(0,1-.42*qv),kp(1,1-.12*qv)});sh.pool.ImageTransparency=1-.28*qv end
  end
 end
 local glowV=dropIn and(t<tL and .8 or .8-.45*ramp(tL,tL+.4,t))or .8-.45*ramp(.1,1,t)
 glowV=math.floor(glowV*40+.5)/40
 for _,g in self.glow do self:_set(g,"ImageTransparency",glowV)end
 if self.emblem then
  local e=ramp(tL,tL+.6,t)*.55
  if id=="V4"and t>=tC and t<tR then e=.3+.45*ramp(tC,tR,t)end
  if t>=tR then e=.7+.25*math.exp(-(t-tR)*4)end
  if not reduced and math.floor(t*24)%11==0 then e*=.8 end -- holographic flicker, one frame in eleven
  e*=.6*(reduced and .7 or 1)
  self.emblem.ImageTransparency=1-e
  if self.emblemRing then self.emblemRing.ImageTransparency=1-e*.8;self.emblemRing.Rotation=t*14 end
 end
 for _,h in self.haze do h.l.Position=UDim2.fromScale(-((t*h.speed*h.dir)%.5),0)end -- one tile = half the frame
 local fr=0
 if not reduced then
  fr=(dropIn and(landed and 6 or 0)or 4+12*ramp(0,tR,t))+(t>=tR and 22*math.exp(-(t-tR)*1.5)+6 or 0)
 end
 fr=math.floor(fr+.5)
 for _,e in self.flashes do self:_set(e,"Rate",fr)end
 -- SOUND (Sound135 keys used by 314; missing keys are skipped)
 local function Snd(k,at,v,p)self:_sound(k,at,t,v,p)end
 if id=="V1"then Snd("charge",0,.7);Snd("thunder",tI-.06,.9);Snd("boomDeep",tI,1)
 elseif id=="V2"then Snd("charge",0,.6);Snd("whoosh",.2,.9,.8);Snd("deepBoom",tI,1.1);Snd("quakeDebris",tI+.02,.9);Snd("boomDeep",tR,.8,.8)
 elseif id=="V3"then Snd("whoosh",.05,1,1.2);Snd("thud",tL,1);Snd("softBoom",tL+.01,.7)
 elseif id=="V4"then Snd("thud",tL,.7);Snd("charge",tC,.8);Snd("windBuild",tC+.1,.6);Snd("softBoom",tR,1)
 end
 if id~="V4"then Snd("windBuild",tC,.5)end
 Snd("whooshSlam",tR-.06,.9);Snd("powerUp2",tR,.8)
 Snd("popAiry",tH-.3,.8)
 -- CAMERA: 2-3 shots per variant, all from the hero's front-left (negative yaw), so the camera never crosses the axis ---
 local cam,fov,close
 local hk=H/5.2
 local E1=S.END
 if id=="V1"then -- low wide on the drop -> medium on the look/coil -> low 3/4 hero shot, then one arc
  local c1,c2=tI+hs+.45,tR-.25
  if t<c1 then
   local u=t/c1
   local track=math.max(PT+2*s,torso.Y)*.55+(PT+H*.5)*.45
   cam=shot(O,-22,(16-2.5*smooth(u))*hk,PT+.8*s,V3(0,lerp(track,PT+H*.42,ramp(tI-.2,tI,t)),0));fov=54-4*u
  elseif t<c2 then
   local u=(t-c1)/(c2-c1);local aim=V3(torso.X*.6,torso.Y+.8*s,torso.Z*.6)
   cam=shot(O,-14,(2-.25*smooth(u))*H,aim.Y-.15*s,aim);fov=36-3*u;close=true
  else
   local a=ramp(tH-.3,E1,t);local u=ramp(c2,E1,t)
   cam=shot(O,-32+20*a,(3.25-.2*u)*H,PT+H*(.22+.3*a),V3(0,PT+H*.55,0),-H*.3*(1-.5*a));fov=43-5*u
  end
 elseif id=="V2"then -- worm's-eye wide on the fall and pound -> close on the hunched rise -> low wide for the roar rings
  local c1,c2=tI+hs+.55,tR-.2
  if t<c1 then
   local u=t/c1
   local track=math.max(PT+2*s,torso.Y)*.5+(PT+H*.5)*.5
   cam=shot(O,-28,(19-3*smooth(u))*hk,PT+.45*s,V3(0,lerp(track,PT+H*.4,ramp(tI-.25,tI,t)),0));fov=60-5*u
  elseif t<c2 then
   local u=(t-c1)/(c2-c1);local aim=V3(torso.X*.6,torso.Y+.5*s,torso.Z*.6)
   cam=shot(O,-12,(1.75-.2*smooth(u))*H,aim.Y-.3*s,aim);fov=34-2*u;close=true
  else
   local a=ramp(tH-.3,E1,t);local u=ramp(c2,E1,t)
   cam=shot(O,-26+14*a,(3.7-.45*u)*H,PT+H*(.18+.22*a),V3(0,PT+H*.6,0),-H*.25*(1-.5*a));fov=48-4*u
  end
 elseif id=="V3"then -- side pan that follows the flip arc -> low 3/4 on the perch -> frontal for the point at the lens
  local c1,c2=tL+hs+.5,tR-.3
  if t<c1 then
   local u=t/c1;local aim=V3(torso.X*.8,lerp(torso.Y,PT+H*.45,.35),torso.Z*.8)
   cam=shot(O,-58,(4.3-.3*smooth(u))*H,PT+H*.42,aim);fov=48
  elseif t<c2 then
   local u=(t-c1)/(c2-c1);local aim=V3(torso.X*.6,torso.Y+.3*s,torso.Z*.6)
   cam=shot(O,-30,(2.4-.2*smooth(u))*H,PT+H*.22,aim);fov=40-2*u
  else
   local a=ramp(tH-.3,E1,t);local u=ramp(c2,E1,t)
   cam=shot(O,-10+6*a,(2.9-.25*u)*H,PT+H*(.5+.05*a),V3(0,PT+H*.58,0),-H*.18);fov=42-3*u;close=true
  end
 elseif id=="V4"then -- medium on the touch-down -> close low push-in through the charge -> wide on the shockwave
  local c1,c2=tC+.15,tR-.06
  if t<c1 then
   local u=t/c1;local aim=V3(0,math.max(torso.Y,PT+H*.45),0)
   cam=shot(O,-20,(3.2-.3*smooth(u))*H,PT+H*.35,aim);fov=46-2*u
  elseif t<c2 then
   local u=(t-c1)/(c2-c1);local aim=V3(torso.X*.6,torso.Y+.3*s,torso.Z*.6)
   cam=shot(O,-34,(1.9-.45*smooth(u))*H,PT+H*.28,aim);fov=38-3*u;close=true
  else
   local a=ramp(tH-.3,E1,t);local u=ramp(c2,E1,t)
   cam=shot(O,-16+8*a,(3.8-.35*u)*H,PT+H*(.3+.15*a),V3(0,PT+H*.55,0));fov=50-4*u
  end
 else -- V5: slow low telephoto dolly that travels with the walk -> low 3/4 hero shot, then one arc
  local c1=tR-.3
  if t<c1 then
   local u=ramp(0,c1,t);local aim=V3(torso.X,torso.Y+.2*s,torso.Z)
   cam=shot(O,-16,(6.4-1.2*smooth(u))*H,PT+H*.32,aim);fov=26-2*u;close=true
  else
   local a=ramp(tH-.3,E1,t);local u=ramp(c1,E1,t)
   cam=shot(O,-30+16*a,(3.1-.3*u)*H,PT+H*(.2+.25*a),V3(0,PT+H*.58,0),-H*.25*(1-.5*a));fov=42-4*u
  end
 end
 do -- the ray hub (and the V1 speed-line card) sit behind the hero, facing the live camera; the podium reflection faces it too
  local camPos=cam.Position;local heroPos=(O*CFrame.new(0,PT+H*.6,0)).Position
  local away=(heroPos-camPos)*V3(1,0,1);away=away.Magnitude>.1 and away.Unit or V3(0,0,1)
  self.rayHub.CFrame=CFrame.lookAt(heroPos+away*7,camPos)
  if self.emblemP then local c=heroPos+away*46+V3(0,5,0);self.emblemP.CFrame=CFrame.lookAt(c,c-away)end
  if self.reflectP then
   local feet=(O*CFrame.new(torso.X,PT+.025,torso.Z)).Position
   self.reflectP.CFrame=CFrame.lookAt(feet,feet-away)
   self.reflect.ImageTransparency=1-(.18+.14*ramp(tR,tR+.3,t))*ramp(tL,tL+.4,t)
  end
 end
 self.lastCam=cam
 if self.opts.shake~=false and sig and IMPULSE[id]then -- one decaying impulse on the signature hit only
  local qq=(t-sig)/.35
  if qq>=0 and qq<1 then
   local amp=IMPULSE[id]*(reduced and .3 or 1)*(1-qq)^2*(self.family=="Heavy"and 1.15 or 1)
   cam=cam*CFrame.new(amp*.4*math.sin(qq*23+1),amp*math.sin(qq*28),0)
  end
 end
 if self.dof then
  local on=close==true
  self:_set(self.dof,"Enabled",on)
  if on then
   local d=(cam.Position-(O*CFrame.new(torso)).Position).Magnitude
   self.dof.FocusDistance=d;self.dof.InFocusRadius=math.max(8,H*1.8)
  end
 end
 -- letterbox, fades, banner (unchanged from 314; the wipe lands on the release beat)
 if self.ui then
  local vp=(workspace.CurrentCamera and workspace.CurrentCamera.ViewportSize)or Vector2.new(1280,720)
  local sc=math.clamp(math.min(vp.X/1150,vp.Y/760),.42,1);self.scale.Scale=sc
  local bars=math.floor(vp.Y*.1*ramp(0,.3,t)*(1-ramp(endAt-.3,endAt,t)))
  self.barT.Size=UDim2.new(1,0,0,bars);self.barB.Size=UDim2.new(1,0,0,bars)
  self.fade.BackgroundTransparency=math.min(ramp(0,.18,t),1-ramp(endAt-.25,endAt,t))
  local margin=math.max(16,vp.X*.035)
  self.banner.Position=UDim2.new(0,margin,1,-bars-14)
  local b0=tR+.05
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
  if g>=0 and g<=1 then self.glintBar.BackgroundTransparency=0;self.glintBar.Position=UDim2.fromOffset(-90+680*g,20)else self.glintBar.BackgroundTransparency=1 end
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
 for _,o in {self.folder,self.bloom,self.cc,self.dof,self.ui}do if o then pcall(function()o:Destroy()end)end end
end
return S
