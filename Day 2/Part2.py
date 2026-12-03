from pathlib import Path
from collections import Counter

def convert(string):
	text = (Path(__file__).parent / string).read_text().strip()
	return text

def roboTravel(directions):
	rD = 'roygbv'
	n = len(rD)
	freq = Counter(directions)
	total_travel = 0
	curr_pos = 0 

	while freq:
		best_dist = 0
		best_color = None
		for color, count in freq.items():
			target = rD.index(color)
			dist = (target - curr_pos) % n or n
			if dist > best_dist:
				best_dist = dist
				best_color = color

		count = freq.pop(best_color)
		total_travel += best_dist + n * (count - 1)
		curr_pos = rD.index(best_color)

	return total_travel

print(roboTravel(convert('Day2Input.txt')))
