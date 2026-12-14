def extract_digits(number):
	remaining_number = number
	while remaining_number > 0:
		remaining_number, digit = divmod(remaining_number, 10)
		print(digit, end=' ')
	print()

def count_digits(number):
	remaining_number = number
	count = 0
	while remaining_number > 0:
		remaining_number = remaining_number // 10
		count += 1
	return count

def find_proper_divisor(value):
	divisors = [1]
	for i in range(2, (value // 2) + 1):
		if value % i == 0:
			divisors.append(i)
	return divisors
