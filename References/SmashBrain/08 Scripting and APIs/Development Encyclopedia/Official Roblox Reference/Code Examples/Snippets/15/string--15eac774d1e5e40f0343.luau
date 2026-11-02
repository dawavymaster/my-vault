local result = string.split("\xFF", ",")
print(result[1]) --> "\xFF"

local result = string.split("\xFF,\xFE", ",")
print(result[1], result[2]) --> "\xFF" "\xFE"
