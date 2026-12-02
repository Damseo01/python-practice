matrix = [[2, 4, 6], [1, 3, 5], [10, 20, 30]]

row_number = 1

for row in matrix:
    row_total = 0
    
    
    for number in row:
        row_total = row_total + number
        
    print(f"Row {row_number} total: {row_total}")
    row_number += 1