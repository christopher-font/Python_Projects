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

def is_prime(potentially_prime):
	for i in range(2, potentially_prime // 2 + 1):
		if potentially_prime % i == 0:
			return False
	return True

def sieve_of_eratosthenes(number):
	array_of_nums = list(range(2, number))
	for i in array_of_nums:
		counter = i + i
		while counter < number:
			try:
				array_of_nums.remove(counter)
			except ValueError:
				pass
			counter += i
	return array_of_nums
