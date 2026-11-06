-- 310: POINTS decide FFA and 2v2 rounds (owner: "points based rather than most kills, so that assists can aid winning"),
-- plus the end-of-round MVP broadcast (owner: "a MVP cutscene animation for whoever wins the match").
--   Damage: Combat.Hit -> ScoreboardService.RecordHit -> M.Hit records what each fighter dealt to each victim LIFE (the
--           victim's character) and pays 1 point per DAMAGE_STEP dealt, at most DAMAGE_CAP per attacker per victim life.
--   KOs:    every place that credits a KO (UniverseRounds for players, ArenaBotService for bots) calls M.KO(killer, victim):
--           KO points to the killer, assist points to everyone else who dealt ASSIST_DAMAGE in the last ASSIST_WINDOW s.
--   Store:  players = attributes RoundPoints310 / RoundAssists310 / RoundDamage310 (server-written; RoundKOs is unchanged);
--           arena bots = M.Stat("b_<id>"). 2v2: every point a player earns is also added to their team score
--           (TeamMatches091; the team target is CONFIG.TEAM_GOAL).
--   Reset:  a player's three attributes reset when UniverseRounds stamps RoundJoinedAt (round start / late join);
--           bot stats and the damage ledger reset when RoundPhase becomes "Round".
local Players=game:GetService("Players")
local RS=game:GetService("ReplicatedStorage")
local Debris=game:GetService("Debris")
local Teams=require(script.Parent:WaitForChild("TeamMatches091"))
local M={}
-- Every tunable number lives here.
M.CONFIG={
 KO=100,             -- points for a KO
 ASSIST=50,          -- points for an assist
 DAMAGE_STEP=10,     -- 1 point per this much damage dealt...
 DAMAGE_CAP=30,      -- ...capped at this many points per attacker per victim life
 ASSIST_DAMAGE=15,   -- an assist = anyone but the killer who dealt at least this much damage...
 ASSIST_WINDOW=8,    -- ...to the victim in the last N seconds before the KO
 ASSIST_CREDITS=10,  -- credits per assist (a KO still pays 25 in UniverseRounds)
 TEAM_GOAL=1000,     -- 2v2 ends when a team reaches this many points (was "first to 10 KOs"; 10 KOs = 1000)
}
local C=M.CONFIG
Teams.Goal=C.TEAM_GOAL;Teams.Publish()
local ATTR={points="RoundPoints310",assists="RoundAssists310",damage="RoundDamage310"}
M.Attributes=ATTR
local function now()return workspace:GetServerTimeNow()end
local function remote(name)
 local r=RS:FindFirstChild(name)
 if not r then r=Instance.new("RemoteEvent");r.Name=name;r.Parent=RS end
 return r
end
local popup=remote("Points310") -- (kind "KO"/"ASSIST", points) to the scoring player
local mvpRemote=remote("MVP310")  -- MVP payload to everyone (StarterPlayerScripts.MatchScoreClient310)
local bots={}                       -- "b_<id>" -> {points, assists, damage}
local ledger=require(game:GetService("ServerScriptService"):WaitForChild("InstanceMap315"))() -- victim character -> {[key]={total, paid, hits={{at, amount}}}} -- 315: InstanceMap (weak keys dropped live characters)
-- "p_<UserId>" for a player in a match, "b_<id>" for an arena bot, nil for anyone else (lobby, test, duel, zombies)
function M.Identity(c)
 if not c or not c.Parent or c:GetAttribute("InLobby")or c:GetAttribute("ArenaBotRetired")then return end
 local p=Players:GetPlayerFromCharacter(c)
 if p then
  if not p:GetAttribute("InMatch")or p:GetAttribute("TestPlaying")or p:GetAttribute("Duel158")then return end
  return "p_"..p.UserId
 end
 if c:GetAttribute("ArenaBot")then return "b_"..tostring(c:GetAttribute("ArenaBotId"))end
end
local function playerOf(key)return key:sub(1,2)=="p_"and Players:GetPlayerByUserId(tonumber(key:sub(3))or 0)or nil end
local function keyOf(x)
 if type(x)=="string"then return x end
 if typeof(x)=="Instance"and x:IsA("Player")then return "p_"..x.UserId end
end
local function add(key,field,n)
 local p=playerOf(key)
 if p then p:SetAttribute(ATTR[field],(p:GetAttribute(ATTR[field])or 0)+n);return end
 if key:sub(1,2)=="b_"then local s=bots[key]or{points=0,assists=0,damage=0};bots[key]=s;s[field]+=n end
end
local function award(key,n,kind)
 add(key,"points",n)
 local p=playerOf(key);if not p then return end
 local side=Teams.Mode=="2v2"and Teams.Members[p]
 if side then Teams.Score[side]+=n;Teams.Publish()end
 if kind then popup:FireClient(p,kind,n)end
end
function M.Stat(x)
 local key=keyOf(x);local p=key and playerOf(key)
 if p then return{points=p:GetAttribute(ATTR.points)or 0,assists=p:GetAttribute(ATTR.assists)or 0,damage=p:GetAttribute(ATTR.damage)or 0}end
 return bots[key or ""]or{points=0,assists=0,damage=0}
end
-- every confirmed damaging hit (Combat.Hit passes the health actually removed)
function M.Hit(attacker,target,dealt)
 if workspace:GetAttribute("RoundPhase")~="Round"or type(dealt)~="number"or not(dealt>0)or dealt==math.huge then return end
 local key,victim=M.Identity(attacker),M.Identity(target)
 if not key or not victim or key==victim then return end
 local life=ledger[target]or{};ledger[target]=life
 local e=life[key]or{total=0,paid=0,hits={}};life[key]=e
 local t=now()
 e.total+=dealt;table.insert(e.hits,{t,dealt})
 while e.hits[1]and t-e.hits[1][1]>C.ASSIST_WINDOW do table.remove(e.hits,1)end
 add(key,"damage",dealt)
 local due=math.min(C.DAMAGE_CAP,math.floor(e.total/C.DAMAGE_STEP))-e.paid
 if due>0 then e.paid+=due;award(key,due)end
end
-- a credited KO: killer = Player or "b_<id>"; victim = the KO'd character. Returns the assisting keys.
M.OnAssist=nil -- function(player, victimCharacter): UniverseRounds pays the assist credits
function M.KO(killer,victim)
 local key=keyOf(killer);if not key then return {}end
 award(key,C.KO,"KO")
 local life=victim and ledger[victim];if victim then ledger[victim]=nil end -- a life pays its assists once
 local assisted={}
 if not life then return assisted end
 local t=now()
 for k,e in life do
  if k~=key then
   local recent=0;for _,h in e.hits do if t-h[1]<=C.ASSIST_WINDOW then recent+=h[2]end end
   local p=playerOf(k)
   local active=p and p:GetAttribute("InMatch")and not p:GetAttribute("TestPlaying")or(not p and k:sub(1,2)=="b_")
   if recent>=C.ASSIST_DAMAGE and active then
    add(k,"assists",1);award(k,C.ASSIST,"ASSIST");table.insert(assisted,k)
    if p and M.OnAssist then task.spawn(M.OnAssist,p,victim)end
   end
  end
 end
 return assisted
end
-- ranking: points, then KOs, then damage (then name, for a stable order)
function M.Better(a,b)
 if a.points~=b.points then return a.points>b.points end
 if a.kos~=b.kos then return a.kos>b.kos end
 local da,db=math.floor(a.damage or 0),math.floor(b.damage or 0)
 if da~=db then return da>db end
 return tostring(a.name):lower()<tostring(b.name):lower()
end
function M.Tied(a,b)return a.points==b.points and a.kos==b.kos and math.floor(a.damage or 0)==math.floor(b.damage or 0)end
-- a player's results row (ArenaBotService.Scores() builds the same fields for bots)
function M.Entry(p)
 local s=M.Stat(p);local c=p.Character
 return{name=p.DisplayName,username=p.Name,player=p,character=c,hero=c and c:GetAttribute("Hero")or p:GetAttribute("SelectedHero")or "SpiderMan",
  kos=p:GetAttribute("RoundKOs")or 0,points=s.points,assists=s.assists,damage=s.damage}
end
-- MVP: an inert copy of the winner's character (or, if dead/gone, the dressed roster preview of their hero + skin) is
-- parked in ReplicatedStorage for ~20 s and sent to every client, which plays the cutscene locally. Must run BEFORE the
-- Results respawn replaces the character. audience = list of players to show it to (nil = everyone).
function M.MVP(e,audience)
 local c=e.character
 local h=c and c.Parent and c:FindFirstChildOfClass("Humanoid")
 local hero=e.hero or(c and c:GetAttribute("Hero"))or "SpiderMan"
 local skin=c and c:GetAttribute("SkinId")or(e.player and e.player:GetAttribute("EquippedSkin_"..hero))or "Default"
 local source=(h and h.Health>0 and c:FindFirstChild("HumanoidRootPart")and c:FindFirstChild("Torso"))and c or nil
 if not source then
  local round=RS:FindFirstChild("UniverseRound");local previews=round and round:FindFirstChild("Previews")
  source=previews and(previews:FindFirstChild(skin)or previews:FindFirstChild(hero))
 end
 local model
 if source then
  local was=source.Archivable;source.Archivable=true
  local ok,clone=pcall(source.Clone,source);source.Archivable=was
  if ok and clone and clone:FindFirstChild("HumanoidRootPart")then
   model=clone
   for _,d in model:GetDescendants()do
    if d:IsA("LuaSourceContainer")or d:IsA("Sound")or d:IsA("ForceField")or d:IsA("BillboardGui")or d:IsA("Highlight")then d:Destroy()
    elseif d:IsA("BasePart")then d.Anchored=true;d.CanCollide=false;d.CanTouch=false;d.CanQuery=false end
   end
   local old=RS:FindFirstChild("MVP310Actor");if old then old:Destroy()end
   model.Name="MVP310Actor";model.Parent=RS;Debris:AddItem(model,20)
  elseif ok and clone then clone:Destroy()end
 end
 local vfx=c and c:GetAttribute("SkinVFXColor")
 local payload={model=model,name=e.name,username=e.username,hero=hero,skin=skin,points=math.floor(e.points),kos=e.kos or 0,assists=e.assists or 0,
  color=typeof(vfx)=="Color3"and vfx or nil,
  bot=e.bot==true,userId=e.player and e.player.UserId or nil,team=e.player and Teams.Members[e.player]or nil}
 if audience then for _,p in audience do if p.Parent then mvpRemote:FireClient(p,payload)end end else mvpRemote:FireAllClients(payload)end
end
local function resetPlayer(p)for _,a in ATTR do p:SetAttribute(a,0)end end
local function watch(p)
 resetPlayer(p)
 p:GetAttributeChangedSignal("RoundJoinedAt"):Connect(function()resetPlayer(p)end)
end
Players.PlayerAdded:Connect(watch)
for _,p in Players:GetPlayers()do watch(p)end
workspace:GetAttributeChangedSignal("RoundPhase"):Connect(function()
 if workspace:GetAttribute("RoundPhase")=="Round"then table.clear(bots);table.clear(ledger)end
end)
return M
