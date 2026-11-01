--!strict
-- Spec: src/shared/Maid.luau (Testing/TDD-Standards §4: 80% public methods; System/Memory-Management)
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local JestGlobals = require(game:GetService("ServerStorage"):WaitForChild("DevPackages"):WaitForChild("JestGlobals")) :: any
local describe, it, expect = JestGlobals.describe, JestGlobals.it, JestGlobals.expect

local Maid = require(ReplicatedStorage:WaitForChild("Maid"))

describe("Maid", function()
	describe("Give", function()
		it("returns the item unchanged", function()
			local maid = Maid.new()
			local fn = function() end
			expect(maid:Give(fn)).toBe(fn)
			maid:Clean()
		end)
	end)

	describe("Clean", function()
		it("calls functions in reverse order", function()
			local maid = Maid.new()
			local order: { number } = {}
			maid:Give(function()
				table.insert(order, 1)
			end)
			maid:Give(function()
				table.insert(order, 2)
			end)
			maid:Clean()
			expect(order).toEqual({ 2, 1 })
		end)

		it("disconnects connections", function()
			local maid = Maid.new()
			local event = Instance.new("BindableEvent")
			local conn = maid:Give(event.Event:Connect(function() end))
			maid:Clean()
			expect(conn.Connected).toBe(false)
			event:Destroy()
		end)

		it("destroys instances", function()
			local maid = Maid.new()
			local folder = Instance.new("Folder")
			folder.Parent = ReplicatedStorage
			maid:Give(folder)
			maid:Clean()
			expect(folder.Parent).toBeNil()
		end)

		it("cancels suspended threads and skips dead ones", function()
			local maid = Maid.new()
			local ran = false
			local suspended = maid:Give(task.delay(60, function()
				ran = true
			end))
			local dead = coroutine.create(function() end)
			coroutine.resume(dead)
			maid:Give(dead)
			expect(function()
				maid:Clean()
			end).never.toThrow()
			expect(coroutine.status(suspended)).toBe("dead")
			expect(ran).toBe(false)
		end)

		it("can be reused after cleaning", function()
			local maid = Maid.new()
			local count = 0
			maid:Give(function()
				count += 1
			end)
			maid:Clean()
			maid:Clean()
			expect(count).toBe(1)
		end)
	end)

	describe("Destroy", function()
		it("is an alias of Clean", function()
			expect(Maid.Destroy).toBe(Maid.Clean)
		end)
	end)
end)
