with open("input.txt") as file:
    forest_matrix = [list(line) for line in file.read().strip().splitlines()]

def count_squares_from(row, column, forest):
    spaces = 1
    count = 0
    for char in forest[row][column + 1:]:
        
        new_row = row + spaces
        new_col = column + spaces
        
        if(char == '#'
           and new_row < len(forest)
           and new_col < len(forest)):
            
            if (forest[new_row][column] == '#'
            and forest[new_row][new_col] == '#'):
                count += 1
        
        spaces += 1
    
    return count

def scan_forest(forest):
    
    tree_squares_count = 0
    for row in range(len(forest)):
        for col in range(len(forest)):
            if(forest[row][col] == '#'):
                tree_squares_count += count_squares_from(row, col, forest)
    
    return tree_squares_count

print(scan_forest(forest_matrix))