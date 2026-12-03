from pathlib import Path

def convert(string):
	text = (Path(__file__).parent / string).read_text().strip()
	return text

def roboTravel(directions):
	rD = 'roygbv'
	n = len(rD)
	total_travel = 0
	curr_pos = 0 

	for d in directions:
		target = rD.index(d)
		dist = (target - curr_pos) % n
		if dist == 0:
			dist = n
		total_travel += dist
		curr_pos = target

	return total_travel

print(roboTravel(convert('Day2Input.txt')))
