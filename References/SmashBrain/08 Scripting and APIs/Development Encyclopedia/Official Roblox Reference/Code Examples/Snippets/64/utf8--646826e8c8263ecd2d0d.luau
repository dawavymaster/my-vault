local str = "héllo"
for position, codepoint in utf8.codes(str) do
	print(position, codepoint)
end
