from collections import Counter 

numbers = []
with open('numbers.txt') as f:
  for line in f:
    numbers.append(int(line.strip()))

counts = Counter(numbers)

biggest_total = 1 
for i in counts.most_common(3):
  biggest_total *= i[0]

lowest_total = 1 
for i in counts.most_common()[:-4:-1]:
  lowest_total *= i[0]
  
print(f"biggest total: {biggest_total}")
print(f"lowest total: {lowest_total}")
