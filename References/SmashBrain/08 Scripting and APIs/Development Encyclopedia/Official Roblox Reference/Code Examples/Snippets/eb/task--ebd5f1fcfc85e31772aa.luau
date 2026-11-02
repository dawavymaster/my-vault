local thread = task.delay(5, function()
	print("Hello world!")
end)

task.cancel(thread)
