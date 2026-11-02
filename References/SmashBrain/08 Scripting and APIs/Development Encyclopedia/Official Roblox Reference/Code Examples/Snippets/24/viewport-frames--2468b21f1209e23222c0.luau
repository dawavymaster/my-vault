	local RunService = game:GetService("RunService")

	local viewportFrame = script.Parent

	-- Parameters to experiment with
	local cameraDistance = 10
	local cameraFieldOfView = 50
	local objectPitchAngle = 40
	local objectRotationSpeed = 50

	-- Viewport camera initialization
	local viewportCamera = Instance.new("Camera")
	viewportCamera.FieldOfView = cameraFieldOfView
	viewportFrame.CurrentCamera = viewportCamera
	viewportCamera.Parent = viewportFrame

	-- Viewport object initialization
	local object = viewportFrame:FindFirstChildWhichIsA("BasePart")
	if object then
		object.CFrame = CFrame.new(0, 0, 0) * CFrame.Angles(math.rad(objectPitchAngle), 0, 0)

		-- Update loop
		local t = 0
		RunService.PostSimulation:Connect(function(delta)
			t += delta
			viewportCamera.CFrame = CFrame.Angles(0, math.rad(t * objectRotationSpeed), 0) * CFrame.new(0, 0, cameraDistance)
		end)
	else
		warn("3D object not found as child of viewport frame")
	end
	