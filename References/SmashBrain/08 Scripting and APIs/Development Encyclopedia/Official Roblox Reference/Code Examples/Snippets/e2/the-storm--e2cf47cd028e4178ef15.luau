storm = {
	radius = 6000,
	time_before_start = 120,
	debug_time_scale = 1,
	number_of_stages = 10,

	-- stage 0 (show starting circle with no transition)
	{ transition_length = 0,
		wait_length = 150,
		damage = 1,
		move_scale = 0,
		shrinkage_factor = 0 },
