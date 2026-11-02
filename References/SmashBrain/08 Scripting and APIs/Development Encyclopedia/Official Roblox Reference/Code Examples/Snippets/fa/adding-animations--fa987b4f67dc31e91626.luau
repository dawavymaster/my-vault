   -- Used with "TouchPartRegister" script to play animations for a player
   local PlayerAnimationFeedback = {}

   local feedbackAnimationTrack
   local ANIMATION_FADE = 0.3
   local ANIMATION_ID = "rbxassetid://YOUR_ANIMATION"

   -- Function to load animation onto player's character
   function PlayerAnimationFeedback:LoadAnimation(humanoid)
   	local feedbackAnimation = Instance.new("Animation")
   	feedbackAnimation.AnimationId = ANIMATION_ID
   	feedbackAnimationTrack = humanoid.Animator:LoadAnimation(feedbackAnimation)
   	feedbackAnimationTrack.Priority = Enum.AnimationPriority.Action
   	feedbackAnimationTrack.Looped = false
   end

   -- Function to play the animation
   function PlayerAnimationFeedback:PlayAnimation()
   	feedbackAnimationTrack:Play(ANIMATION_FADE)
   	task.wait(feedbackAnimationTrack.Length)
   end

   return PlayerAnimationFeedback
   