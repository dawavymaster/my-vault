--!strict
--[[
	FakePlayer (ServerStorage.Tests.mocks)
	Plain-table stand-in for Player in unit tests (Testing/TDD-Standards §5.6).
	Only the fields/methods Services actually read; extend as needed, keeping names identical to the real API.
]]

export type FakePlayer = {
	UserId: number,
	Name: string,
	DisplayName: string,
	Parent: Instance?,
	_attributes: { [string]: any },
	SetAttribute: (self: FakePlayer, name: string, value: any) -> (),
	GetAttribute: (self: FakePlayer, name: string) -> any,
}

local FakePlayer = {}

function FakePlayer.new(userId: number, name: string?): FakePlayer
	local playerName = name or `Player{userId}`
	local fake: FakePlayer = {
		UserId = userId,
		Name = playerName,
		DisplayName = playerName,
		Parent = nil,
		_attributes = {},
		SetAttribute = function(self: FakePlayer, key: string, value: any)
			self._attributes[key] = value
		end,
		GetAttribute = function(self: FakePlayer, key: string): any
			return self._attributes[key]
		end,
	}
	return fake
end

return FakePlayer
