from collections import Counter


def solution(file_name: str):
	input = []

	with open(file_name) as input_file:
		line = input_file.readline()
		while line:
			input.append(line.strip())
			line = input_file.readline()

	ints = [int(x) for x in input]
	counts = Counter(ints)
	res = 1
	for val, _ in counts.most_common(3): res *= val
	return res

print("ans: " + str(solution("sample.txt")))
print("ans: " + str(solution("full.txt")))

def solution_part2(file_name: str):
	input = []

	with open(file_name) as input_file:
		line = input_file.readline()
		while line:
			input.append(line.strip())
			line = input_file.readline()

	ints = [int(x) for x in input]
	counts = Counter(ints)
	counts_list = []

	for x, x_count in counts.items():
		counts_list.append((x_count, x))
	counts_list.sort()

	return counts_list[0][1] * counts_list[1][1] * counts_list[2][1]


print("ans: " + str(solution_part2("sample.txt")))
print("ans: " + str(solution_part2("full.txt")))
