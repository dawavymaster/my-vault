-- 310: points feedback + the end-of-round MVP cutscene (server: ServerScriptService.MatchScore310).
--   Points310 (kind, points) -> a small kit chip "+100 KO" / "+50 ASSIST" that pops in under the crosshair.
--   MVP310 (payload)         -> ReplicatedStorage.SpiderCombat.MVPStage310 plays ~5.6 s (314) on a far stage for everyone the
--                               server sends it to (players in a duel / campaign scene / another cinematic skip it). Scene
--                               time runs at Stage.Speed (314: always 1; the landing uses a hit-stop inside the stage, no slow motion). The camera is saved, every other
--                               ScreenGui is hidden and Cinematic101Active is set (the shoulder camera, HUDs and menus
--                               already stand down for it). Skippable after 1.5 s (click / tap / gamepad A). Everything is
--                               restored at the end, on a skip, on any error, and by a watchdog 3 s after the end.
local Players=game:GetService("Players")
local RS=game:GetService("ReplicatedStorage")
local UIS=game:GetService("UserInputService")
local Run=game:GetService("RunService")
local TS=game:GetService("TweenService")
local player=Players.LocalPlayer
local SC=RS:WaitForChild("SpiderCombat")
local A=require(SC:WaitForChild("Arcade310"))
local Stage=require(SC:WaitForChild("MVPStage310"))
local playerGui=player:WaitForChild("PlayerGui")
-- 314: preload the MVP cutscene's non-mesh VFX textures once per session (cosmetic, never blocks the cutscene)
task.spawn(function()
 local T=Stage.T314;if type(T)~="table"then return end
 local list={}
 for _,v in T do if type(v)=="table"then for _,x in v do table.insert(list,x)end else table.insert(list,v)end end
 pcall(function()game:GetService("ContentProvider"):PreloadAsync(list)end)
end)

-- points popups
local pops=Instance.new("ScreenGui");pops.Name="PointsPopup310";pops.ResetOnSpawn=false;pops.IgnoreGuiInset=true;pops.DisplayOrder=45;pops.Parent=playerGui
local stack={}
local function popup(kind,points)
 local chip=Instance.new("Frame");chip.Name="Popup";chip.AnchorPoint=Vector2.new(.5,.5);chip.Size=UDim2.fromOffset(kind=="KO"and 132 or 168,34)
 chip.Position=UDim2.fromScale(.5,.64);chip.ZIndex=2;chip.Parent=pops
 A.chip(chip,kind=="KO"and A.C.gold or A.C.cyan,{radius=8})
 local label=Instance.new("TextLabel");label.BackgroundTransparency=1;label.Size=UDim2.fromScale(1,1);label.TextSize=20;label.ZIndex=3
 label.Text="+"..points.." "..kind;label.Parent=chip
 A.text(label,2,A.C.white,A.FontTitle or A.Font)
 local scale=Instance.new("UIScale");scale.Scale=.4;scale.Parent=chip
 table.insert(stack,1,chip)
 for i,c in stack do TS:Create(c,TweenInfo.new(.12),{Position=UDim2.new(.5,0,.64,-(i-1)*40)}):Play()end
 TS:Create(scale,TweenInfo.new(.16,Enum.EasingStyle.Back,Enum.EasingDirection.Out),{Scale=1}):Play()
 task.delay(.85,function()
  TS:Create(scale,TweenInfo.new(.16,Enum.EasingStyle.Back,Enum.EasingDirection.In),{Scale=0}):Play()
  task.delay(.17,function()local i=table.find(stack,chip);if i then table.remove(stack,i)end;chip:Destroy()end)
 end)
end
RS:WaitForChild("Points310").OnClientEvent:Connect(function(kind,points)
 if(kind=="KO"or kind=="ASSIST")and type(points)=="number"then popup(kind,math.floor(points))end
end)

-- MVP cutscene
local active
local function play(data)
 if active or type(data)~="table"then return end
 if player:GetAttribute("Duel158")or player:GetAttribute("CampaignScene162")or player:GetAttribute("Cinematic101Active")then return end
 local cam=workspace.CurrentCamera;if not cam then return end
 local state={hidden={},conns={}}
 active=state
 local saved={cf=cam.CFrame,focus=cam.Focus,fov=cam.FieldOfView,type=cam.CameraType,subject=cam.CameraSubject,mouse=UIS.MouseBehavior,icon=UIS.MouseIconEnabled}
 local function restore()
  if state.done then return end;state.done=true
  pcall(Run.UnbindFromRenderStep,Run,"MVP310")
  for _,c in state.conns do c:Disconnect()end
  if state.scene then pcall(state.scene.Destroy,state.scene)end
  if state.gui then state.gui:Destroy()end
  for g,v in state.hidden do if g.Parent then g.Enabled=v end end
  local c=workspace.CurrentCamera
  if c then
   c.FieldOfView=saved.fov;c.CFrame=saved.cf;c.Focus=saved.focus
   -- the server respawns match players during Results: follow the new body if the old one is gone
   local h=player.Character and player.Character:FindFirstChildOfClass("Humanoid")
   if saved.subject and saved.subject.Parent then c.CameraSubject=saved.subject elseif h then c.CameraSubject=h end
   c.CameraType=saved.type
  end
  UIS.MouseBehavior=saved.mouse;UIS.MouseIconEnabled=saved.icon
  player:SetAttribute("Cinematic101Active",false)
  if active==state then active=nil end
 end
 local ok,err=xpcall(function()
  player:SetAttribute("Cinematic101Active",true)
  local gui=Instance.new("ScreenGui");gui.Name="MVP310";gui.ResetOnSpawn=false;gui.IgnoreGuiInset=true;gui.DisplayOrder=210;gui.Parent=playerGui
  state.gui=gui
  local function hide(g)if g:IsA("ScreenGui")and g~=gui and state.hidden[g]==nil then state.hidden[g]=g.Enabled;g.Enabled=false end end
  for _,g in playerGui:GetChildren()do hide(g)end
  table.insert(state.conns,playerGui.ChildAdded:Connect(hide))
  UIS.MouseBehavior=Enum.MouseBehavior.Default;UIS.MouseIconEnabled=false
  state.scene=Stage.new(data,{gui=gui,reduced=player:GetAttribute("ReducedFlashes")==true,low=player:GetAttribute("EffectsQuality")=="Low",
   shake=player:GetAttribute("CameraShake")~=false})
  local start=os.clock();local tau=0
  table.insert(state.conns,UIS.InputBegan:Connect(function(input)
   local kind=input.UserInputType
   if not state.endAt and os.clock()-start>=Stage.SKIP_AFTER and(kind==Enum.UserInputType.MouseButton1 or kind==Enum.UserInputType.Touch or input.KeyCode==Enum.KeyCode.ButtonA)then
    state.endAt=tau+.3 -- quick fade (scene time), then restore
   end
  end))
  Run:BindToRenderStep("MVP310",Enum.RenderPriority.Camera.Value+2,function(dt)
   tau+=math.min(dt,.1)*(Stage.Speed and Stage.Speed(tau,state.scene.ev and state.scene.ev.impact)or 1)
   local t=tau
   local endAt=math.min(state.endAt or Stage.END,Stage.END)
   if state.scene.hint then state.scene.hint.Visible=os.clock()-start>=Stage.SKIP_AFTER and not state.endAt and t<endAt-.3 end
   local fine,why=pcall(function()
    local cf,fov=state.scene:Update(t,endAt)
    local c=workspace.CurrentCamera
    c.CameraType=Enum.CameraType.Scriptable;c.CFrame=cf;c.FieldOfView=fov;c.Focus=cf*CFrame.new(0,0,-12)
   end)
   if not fine then warn("MVP310: "..tostring(why))end
   if not fine or t>=endAt then restore()end
  end)
 end,debug.traceback)
 if not ok then warn("MVP310: "..tostring(err));restore();return end
 task.delay((Stage.REAL_END or Stage.END)+3,restore) -- watchdog
end
RS:WaitForChild("MVP310").OnClientEvent:Connect(play)
