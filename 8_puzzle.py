goal = [[1,2,3],[4,5,6],[7,8,' ']]
puzzle = [[1,2,3],
          [4,' ',6],
          [7,5,8]]

def print_puzzle(p):
    for row in p:
        print(row)

def find_blank(p):
    for i in range(3):
        for j in range(3):
            if p[i][j] == ' ':
                return i, j

def move(p, direction):
    i, j = find_blank(p)
    if direction == "up" and i > 0:
        p[i][j], p[i-1][j] = p[i-1][j], p[i][j]
    elif direction == "down" and i < 2:
        p[i][j], p[i+1][j] = p[i+1][j], p[i][j]
    elif direction == "left" and j > 0:
        p[i][j], p[i][j-1] = p[i][j-1], p[i][j]
    elif direction == "right" and j < 2:
        p[i][j], p[i][j+1] = p[i][j+1], p[i][j]
    else:
        print("Invalid move!")

while puzzle != goal:
    print_puzzle(puzzle)
    d = input("Move (up/down/left/right): ")
    move(puzzle, d)

print_puzzle(puzzle)
print("Puzzle solved!")