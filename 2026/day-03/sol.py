from collections import Counter

def solution(file_name: str):
	input = []

	with open(file_name) as input_file:
		line = input_file.readline()
		while line:
			input.append(line.strip())
			line = input_file.readline()

	rows, cols = len(input), len(input[0])

	def num_squares_from_corner(x, y):
		res = 0
		len_to_check = min(rows - x, cols - y)

		for d in range(1, len_to_check):
			if input[x + d][y] == '#' and input[x][y + d] == "#" and input[x + d][y + d] == '#':
				res += 1

		return res

	ans = 0
	for x in range(rows):
		for y in range(cols):
			if input[x][y] == "#":
				ans += num_squares_from_corner(x, y)

	return ans



# print("ans: " + str(solution("sample.txt")))
# print("ans: " + str(solution("full.txt")))

def solution_part2(file_name: str):
	input = []

	with open(file_name) as input_file:
		line = input_file.readline()
		while line:
			input.append(line.strip())
			line = input_file.readline()

	side_len = len(input)

	def num_squares_from_corner(x, y):
		res = 0

		for new_side_len in range(1, side_len+1):
			if y + new_side_len >= side_len:
				for rot_diff in range(1, y + new_side_len - side_len + 1):
					# print(x, y, x + dx, side_len-1)
					bottom = (x + new_side_len - rot_diff, y)
					right = (x + rot_diff, side_len - 1)
					bottom_right = (x + new_side_len, side_len - 1 - rot_diff)
			else:
				
		return res

	ans = 0
	for x in range(side_len):
		for y in range(side_len):
			if input[x][y] == "#":
				ans += num_squares_from_corner(x, y)

	return ans


print("ans: " + str(solution_part2("sample.txt")))
# print("ans: " + str(solution_part2("full.txt")))
