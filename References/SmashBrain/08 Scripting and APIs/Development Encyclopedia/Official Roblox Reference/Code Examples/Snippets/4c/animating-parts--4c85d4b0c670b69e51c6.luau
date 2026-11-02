   -- Tweens a part back and forth based on a chosen axis
   -- The button has an on/off state which moves the part forwards or backwards

   local TweenService = game:GetService("TweenService")
   local button = script.Parent
   local clickDetector = button:FindFirstChildWhichIsA("ClickDetector")
   local buttonState = -1  -- Determines button direction; -1 means it will press in, 1 means it will pop out
   local inTween = false

   -- Customizable variables
   local TWEEN_TIME = 0.15
   local TWEEN_MOVE_DISTANCE = 1.5

   -- Tween variables
   local buttonTweenInfo = TweenInfo.new(
   	TWEEN_TIME, -- Time
   	Enum.EasingStyle.Quad, -- EasingStyle
   	Enum.EasingDirection.Out -- EasingDirection
   )

   local function buttonPress()
   	-- If the button is tweening, prevent it from being used again
   	if inTween == true then
   		return
   	end

   	-- Calculate new CFrame for button position
   	local offsetCFrame = CFrame.new(0, TWEEN_MOVE_DISTANCE * buttonState, 0)
   	local newCFrame = button.CFrame:ToWorldSpace(offsetCFrame)

   	-- Create a tween and play it
   	local tweenButton = TweenService:Create(button, buttonTweenInfo, {CFrame = newCFrame})
   	tweenButton:Play()
   	inTween = true

   	-- On tween completion, make button usable again
   	tweenButton.Completed:Connect(function()
   		inTween = false
   		-- Invert the button state
   		buttonState *= -1
   	end)

   end

   clickDetector.MouseClick:Connect(buttonPress)
   