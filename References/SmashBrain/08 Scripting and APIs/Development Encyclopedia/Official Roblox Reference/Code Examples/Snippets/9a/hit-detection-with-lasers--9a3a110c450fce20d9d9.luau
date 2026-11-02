   local UserInputService = game:GetService("UserInputService")
   local Players = game:GetService("Players")
   local ReplicatedStorage = game:GetService("ReplicatedStorage")

   local LaserRenderer = require(Players.LocalPlayer.PlayerScripts.LaserRenderer)

   local tool = script.Parent
   local eventsFolder = ReplicatedStorage.Events

   local MAX_MOUSE_DISTANCE = 1000
   local MAX_LASER_DISTANCE = 500
   