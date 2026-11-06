--!strict
--[[
	BuildPlots (Studio command bar / one-off, NOT shipped in the game)
	Builds Workspace.Plots with PLOT_COUNT dropper plots that match the layout PlotService expects.
	Paste into the Studio command bar (View > Command Bar) and press Enter. Re-running replaces
	the old Plots folder. Set Game Settings > Places > Max Players to PLOT_COUNT (+ 1–2 visitors).

	Plot (Model, tag "DropperPlot", ModelStreamingMode Atomic)
	  Base         floor
	  DrillSlots   Folder > DrillSlot_1..4 (Model, attribute SlotIndex): Pad, Drill (Body > DropPoint,
	               Pillar, Arm), Rail (slots 2-4: RailStart -> RailEnd at BeltStart)
	  Conveyor     Part with Attachments BeltStart / BeltEnd on its top face
	  CollectZone  glowing pad at the end of the belt = the Splitter Node
	  Forge        box over the belt end (Combiner Forge; faded until bought)
	  PathA / CargoPod           left track -> pays Credits
	  PathB / ResearchTerminal   right track -> pays Research Data
	  Sign         Part > SurfaceGui > TextLabel "Owner"
	  Spawn        where the owner appears
]]

local CollectionService = game:GetService("CollectionService")
local Workspace = game:GetService("Workspace")

local PLOT_COUNT = 4
local PLOT_SPACING = 60 -- studs between plot centres
local ROW_ORIGIN = CFrame.new(-(PLOT_COUNT - 1) * PLOT_SPACING / 2, 0, 70)
local BELT_LENGTH = 24

local function part(parent: Instance, name: string, size: Vector3, cf: CFrame, color: Color3, material: Enum.Material): Part
	local p = Instance.new("Part")
	p.Name = name
	p.Anchored = true
	p.Size = size
	p.CFrame = cf
	p.Color = color
	p.Material = material
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	p.Parent = parent
	return p
end

local function attachment(parent: Instance, name: string, pos: Vector3): Attachment
	local a = Instance.new("Attachment")
	a.Name = name
	a.Position = pos
	a.Parent = parent
	return a
end

local function buildPlot(index: number, origin: CFrame): Model
	local plot = Instance.new("Model")
	plot.Name = `Plot{index}`
	plot.ModelStreamingMode = Enum.ModelStreamingMode.Atomic -- client gets the whole plot or none

	part(plot, "Base", Vector3.new(44, 1, 44), origin * CFrame.new(0, 0.5, 0), Color3.fromRGB(70, 80, 95), Enum.Material.Concrete)

	-- Conveyor runs along local +Z.
	local conveyor = part(
		plot,
		"Conveyor",
		Vector3.new(4, 1, BELT_LENGTH),
		origin * CFrame.new(0, 1.5, 0),
		Color3.fromRGB(40, 40, 45),
		Enum.Material.DiamondPlate
	)
	attachment(conveyor, "BeltStart", Vector3.new(0, 0.5, -BELT_LENGTH / 2 + 1.5))
	attachment(conveyor, "BeltEnd", Vector3.new(0, 0.5, BELT_LENGTH / 2))
	for side = -1, 1, 2 do -- rails
		part(
			plot,
			"Rail",
			Vector3.new(0.4, 1, BELT_LENGTH),
			origin * CFrame.new(side * 2.2, 2, 0),
			Color3.fromRGB(255, 200, 40),
			Enum.Material.Metal
		)
	end

	-- Drill slots: 4 mounting pads under DrillSlots > DrillSlot_1..4 (attribute SlotIndex).
	-- Slot 1 drops straight onto BeltStart. Slots 2-4 drop onto side rails that feed BeltStart.
	-- PlotService reads DropPoint and the Rail's RailStart/RailEnd; DropperService fades unowned drills.
	local beltStartZ = -BELT_LENGTH / 2 + 1.5
	local beltStartLocal = Vector3.new(0, 2, beltStartZ) -- top of the belt
	local SLOT_LANDINGS: { Vector3 } = {
		beltStartLocal, -- 1: main drill over the belt
		Vector3.new(-12, 2, beltStartZ), -- 2: left rail
		Vector3.new(12, 2, beltStartZ), -- 3: right rail
		Vector3.new(-12, 2, beltStartZ - 8.5), -- 4: back-left diagonal rail
	}
	local SLOT_COLORS: { Color3 } = {
		Color3.fromRGB(90, 140, 255),
		Color3.fromRGB(80, 200, 140),
		Color3.fromRGB(255, 160, 60),
		Color3.fromRGB(220, 80, 200),
	}
	local slotsFolder = Instance.new("Folder")
	slotsFolder.Name = "DrillSlots"
	for i, land in SLOT_LANDINGS do
		local slot = Instance.new("Model")
		slot.Name = `DrillSlot_{i}`
		slot:SetAttribute("SlotIndex", i)
		local side = if land.X > 0 then 1 else -1 -- pillar and pad sit on the side away from the belt
		local padX = land.X + side * 4
		part(slot, "Pad", Vector3.new(4, 0.6, 4), origin * CFrame.new(padX, 1.3, land.Z), Color3.fromRGB(55, 58, 70), Enum.Material.DiamondPlate)

		local drill = Instance.new("Model")
		drill.Name = "Drill"
		local body = part(drill, "Body", Vector3.new(5, 4, 5), origin * CFrame.new(land.X, 11, land.Z), SLOT_COLORS[i], Enum.Material.SmoothPlastic)
		attachment(body, "DropPoint", Vector3.new(0, -2.5, 0))
		part(drill, "Pillar", Vector3.new(1.5, 9, 1.5), origin * CFrame.new(padX, 5.5, land.Z), Color3.fromRGB(60, 60, 70), Enum.Material.Metal)
		part(drill, "Arm", Vector3.new(4, 1, 1.5), origin * CFrame.new(land.X + side * 2.5, 10.5, land.Z), Color3.fromRGB(60, 60, 70), Enum.Material.Metal)
		drill.PrimaryPart = body
		if i > 1 then
			for _, d in drill:GetChildren() do
				(d :: BasePart).Transparency = 0.8 -- locked until bought (the server updates this)
			end
		end
		drill.Parent = slot

		if i > 1 then
			-- Side rail from the landing point to BeltStart; lookAt makes -Z face BeltStart.
			local length = (beltStartLocal - land).Magnitude
			local mid = (land + beltStartLocal) / 2
			local rail = part(
				slot,
				"Rail",
				Vector3.new(1.6, 0.4, length),
				origin * CFrame.lookAt(Vector3.new(mid.X, 1.8, mid.Z), Vector3.new(beltStartLocal.X, 1.8, beltStartLocal.Z)),
				Color3.fromRGB(255, 200, 40),
				Enum.Material.DiamondPlate
			)
			attachment(rail, "RailStart", Vector3.new(0, 0.2, length / 2))
			attachment(rail, "RailEnd", Vector3.new(0, 0.2, -length / 2))
		end
		slot.Parent = slotsFolder
	end
	slotsFolder.Parent = plot

	-- Collect zone just past the end of the belt.
	local collect = part(
		plot,
		"CollectZone",
		Vector3.new(6, 1, 5),
		origin * CFrame.new(0, 1.2, BELT_LENGTH / 2 + 2.5),
		Color3.fromRGB(60, 255, 120),
		Enum.Material.Neon
	)
	collect.Transparency = 0.2

	-- Combiner Forge over the belt end (DropperService fades it until the upgrade is bought).
	local forge = part(
		plot,
		"Forge",
		Vector3.new(6, 5, 3),
		origin * CFrame.new(0, 4.5, BELT_LENGTH / 2 - 1),
		Color3.fromRGB(255, 110, 40),
		Enum.Material.CorrodedMetal
	)
	forge.Transparency = 0.75
	forge.CanCollide = false

	-- Splitter tracks: Path A (low tier) left to the Cargo Pod, Path B (high tier) right to the Research Terminal.
	local splitZ = BELT_LENGTH / 2 + 2.5
	part(plot, "PathA", Vector3.new(12, 0.6, 2), origin * CFrame.new(-9, 1.3, splitZ), Color3.fromRGB(255, 200, 40), Enum.Material.DiamondPlate)
	part(plot, "CargoPod", Vector3.new(4, 3, 4), origin * CFrame.new(-17, 2.5, splitZ), Color3.fromRGB(255, 200, 40), Enum.Material.Metal)
	part(plot, "PathB", Vector3.new(12, 0.6, 2), origin * CFrame.new(9, 1.3, splitZ), Color3.fromRGB(90, 220, 255), Enum.Material.DiamondPlate)
	part(plot, "ResearchTerminal", Vector3.new(3, 5, 3), origin * CFrame.new(17, 3.5, splitZ), Color3.fromRGB(90, 220, 255), Enum.Material.Neon)

	-- Owner sign behind the dropper.
	local sign = part(plot, "Sign", Vector3.new(14, 5, 0.6), origin * CFrame.new(0, 6, -20), Color3.fromRGB(30, 30, 40), Enum.Material.SmoothPlastic)
	local surface = Instance.new("SurfaceGui")
	surface.Face = Enum.NormalId.Back -- faces the plot (local +Z)
	surface.CanvasSize = Vector2.new(560, 200)
	surface.Parent = sign
	local owner = Instance.new("TextLabel")
	owner.Name = "Owner"
	owner.Size = UDim2.fromScale(1, 1)
	owner.BackgroundTransparency = 1
	owner.Font = Enum.Font.FredokaOne
	owner.TextScaled = true
	owner.TextColor3 = Color3.fromRGB(255, 230, 80)
	owner.Text = "Free plot"
	owner.Parent = surface

	local spawnPad = part(plot, "Spawn", Vector3.new(5, 1, 5), origin * CFrame.new(10, 1.1, 0), Color3.fromRGB(255, 255, 255), Enum.Material.SmoothPlastic)
	spawnPad.Transparency = 0.5

	CollectionService:AddTag(plot, "DropperPlot")
	return plot
end

local old = Workspace:FindFirstChild("Plots")
if old then
	old:Destroy()
end
local folder = Instance.new("Folder")
folder.Name = "Plots"
for i = 1, PLOT_COUNT do
	local plot = buildPlot(i, ROW_ORIGIN * CFrame.new((i - 1) * PLOT_SPACING, 0, 0))
	plot.Parent = folder
end
folder.Parent = Workspace

-- Drone Pod (Mining Drones gacha) near spawn, in front of the plot row. DroneService adds the
-- ProximityPrompt to anything tagged "DronePod"; this is just the capsule.
local oldPod = Workspace:FindFirstChild("DronePod")
if oldPod then
	oldPod:Destroy()
end
local pod = Instance.new("Model")
pod.Name = "DronePod"
local podBase = part(pod, "Base", Vector3.new(10, 1, 10), CFrame.new(0, 0.5, 30), Color3.fromRGB(40, 40, 55), Enum.Material.Metal)
local capsule = part(pod, "Capsule", Vector3.new(6, 6, 6), CFrame.new(0, 4, 30), Color3.fromRGB(150, 90, 255), Enum.Material.Glass)
capsule.Shape = Enum.PartType.Ball
capsule.Transparency = 0.35
local core = part(pod, "Core", Vector3.new(2.5, 2.5, 2.5), CFrame.new(0, 4, 30), Color3.fromRGB(200, 120, 255), Enum.Material.Neon)
core.Shape = Enum.PartType.Ball
core.CanCollide = false
pod.PrimaryPart = podBase
CollectionService:AddTag(capsule, "DronePod")
pod.Parent = Workspace
print(`[BuildPlots] built {PLOT_COUNT} plots + Drone Pod`)
