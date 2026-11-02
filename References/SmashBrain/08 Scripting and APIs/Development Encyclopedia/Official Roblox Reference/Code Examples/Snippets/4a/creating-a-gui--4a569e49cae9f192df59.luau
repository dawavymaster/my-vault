   local DisplayManager = {}

   -- Services
   local ReplicatedStorage = game:GetService("ReplicatedStorage")

   -- Display Values used to update Player GUI
   local displayValues = ReplicatedStorage:WaitForChild("DisplayValues")
   local status = displayValues:WaitForChild("Status")

   -- Local Functions

   -- Module Functions

   return DisplayManager
   