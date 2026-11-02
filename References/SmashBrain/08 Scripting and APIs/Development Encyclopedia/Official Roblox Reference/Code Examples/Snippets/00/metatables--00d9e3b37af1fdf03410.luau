local child = {}
local parent = {Child = child}
child = nil

print(parent.Child) --> table: [hexadecimal memory address]
