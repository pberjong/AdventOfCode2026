with open("input.txt") as file:
    forest_matrix = [list(line) for line in file.read().strip().splitlines()]

def is_a_square(row, column, forest):
    spaces = 1
    count = 0
    for char in forest[row][column + 1:]:
        if(char == '#') and row + spaces < len(forest) and column + spaces < len(forest):
            if forest[row + spaces][column] == '#' and forest[row + spaces][column + spaces] == '#':
                count += 1
        
        spaces += 1
    
    return count

def scan_forest(forest):
    
    tree_squares_count = 0
    for row in range(len(forest)):
        for col in range(len(forest)):
            if(forest[row][col] == '#'):
                tree_squares_count += is_a_square(row, col, forest)
    
    return tree_squares_count

print(scan_forest(forest_matrix))