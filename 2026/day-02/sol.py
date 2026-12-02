from collections import Counter

def calculate_distance(instructions):
	rotation = "roygbv"
	res, ptr = 0, 0

	for x in instructions:
		ptr = (ptr + 1) % len(rotation)
		res += 1
		while rotation[ptr] != x:
			ptr = (ptr + 1) % len(rotation)
			res += 1

	return res


def solution(file_name: str):
	input = []

	with open(file_name) as input_file:
		line = input_file.readline()
		while line:
			input.append(line.strip())
			line = input_file.readline()

	instructions = input[0]
	return calculate_distance(instructions)

print("ans: " + str(solution("sample.txt")))
print("ans: " + str(solution("full.txt")))

def solution_part2(file_name: str):
	input = []

	with open(file_name) as input_file:
		line = input_file.readline()
		while line:
			input.append(line.strip())
			line = input_file.readline()

	instructions = input[0]

	order = "rvbgyo"
	counts = Counter(instructions)
	new_instructions = ""
	for letter in order:
		new_instructions += letter * counts[letter]

	return calculate_distance(new_instructions)

print("ans: " + str(solution_part2("sample.txt")))
print("ans: " + str(solution_part2("full.txt")))
