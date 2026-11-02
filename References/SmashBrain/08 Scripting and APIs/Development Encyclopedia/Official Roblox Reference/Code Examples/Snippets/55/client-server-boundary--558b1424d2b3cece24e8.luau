-- Reject numeric values that are NaN or +/-inf
if not math.isfinite(offeredGold) then
	return false, "Invalid number provided"
end
