local x = 0xF0
assert(bit32.bnot(x) == (-1 - x) % 2^32)
