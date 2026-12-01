from pathlib import Path
from collections import Counter

def convert(string):
	text = (Path(__file__).parent / string).read_text().strip()
	numbers = [int(i) for i in text.splitlines()]
	return numbers

def topKFrequentProducts(numList):
	freq = Counter(numList)
	bucket = [[] for _ in range(len(numList)+1)]

	for n, f in freq.items():
		bucket[f].append(n)

	product = [0,1]

	for i in range(len(numList), 0, -1):
		for n in bucket[i]:
			product[0] += 1
			product[1] *= n
		if product[0] == 3:	
			return product[1]

print(topKFrequentProducts(convert('Day1Input.txt')))


