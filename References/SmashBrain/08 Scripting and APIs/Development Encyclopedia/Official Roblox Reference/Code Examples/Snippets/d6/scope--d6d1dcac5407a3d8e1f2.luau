local x = 0  -- Local variable "x"

for i = 1, 4 do
	local x = 1  -- Different variable "x", local to this "for" loop
	print("Loop 'x' = " .. x)
end

print("Initial 'x' = " .. x)

--[[ Resulting output:
Loop 'x' = 1
Loop 'x' = 1
Loop 'x' = 1
Loop 'x' = 1
Initial 'x' = 0
]]
