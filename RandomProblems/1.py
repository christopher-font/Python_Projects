def extract_digits(number):
	remaining_number = number
	while remaining_number > 0:
		remaining_number, digit = divmod(remaining_number, 10)
		print(digit, end=' ')
	print()
