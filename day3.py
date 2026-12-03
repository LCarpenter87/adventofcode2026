def is_hash(r, c):
    return 0 <= r < len(grid) and 0 <= c < len(grid[0]) and grid[r][c] == "#"
     
grid = open('grid.txt').read().split()
## part one
squares = 0
for row_number, row in enumerate(grid):
  for column_number, cell in enumerate(row):
    if cell == "#":
      for next_cell_number, next_cell in enumerate(row[column_number+1:], start=column_number +1):
        if next_cell == "#":
          distance = next_cell_number - column_number
          if is_hash(row_number + distance, column_number) and is_hash(row_number + distance, column_number + distance):
            squares += 1

print(squares)


## part two

all_hashes = set()
for row_number, row in enumerate(grid):
  for column_number, cell in enumerate(row):
    if cell == "#":
      all_hashes.add((row_number, column_number))

complete_squares = set()

for top_left in all_hashes: 
  for top_right in all_hashes:
    row_dist = top_right[0] - top_left[0]   
    col_dist = top_right[1] - top_left[1]

    corner_3 = (top_right[0] + col_dist, top_right[1] - row_dist)
    corner_4 = (top_left[0] + col_dist, top_left[1] - row_dist)

    if row_dist >= 0 and col_dist > 0 and corner_3 in all_hashes and corner_4 in all_hashes:
      complete_squares.add((top_left, top_right, corner_3, corner_4))

print(len(complete_squares))
