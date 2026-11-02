local t = {10, 20, 30, 40, 50}
print(unpack(t)) --> 10  20  30  40  50
print(unpack(t, 2, 4)) --> 20  30  40

-- Common pattern: forwarding a stored argument list
local args = {1, "hello", true}
someFunction(unpack(args))
