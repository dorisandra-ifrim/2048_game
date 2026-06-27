import random

def start_game():
    #initial matrix
    mat = [
        [0, 0, 0, 0],
        [0, 0, 0, 0],   
        [0, 0, 0, 0],
        [0, 0, 0, 0]
    ]
    return mat

def print_mat(mat):
    #helper function to print the matrix
    for row in mat:
        print(row)
    print("-" * 20)

#function to add a new tile in the matrix
def add_new_tile(mat):
    #list of empty cells
    empty_cells = []

    #find empty cells in the matrix
    for i in range(4):  
        for j in range(4):
            if mat[i][j] == 0:
                empty_cells.append((i, j)) #append the empty cell coordinates to the list as a tuple
    
    if not empty_cells:
        return mat  #no empty cells, return the matrix as is
    
    #randomly select an empty cell from the list
    row, col = random.choice(empty_cells)

    #select a value for the new tile (90% chance of 2, 10% chance of 4)
    if random.randint(1, 10) == 1:
        mat[row][col] = 4
    else:
        mat[row][col] = 2
    
    return mat

#the first shift [2, 0, 2, 0] => [2, 2, 0, 0]

def shift(mat):
    #helper function to shift the numbers so that all non-zero numbers are moved to the left
    new_mat = [
        [0, 0, 0, 0],
        [0, 0, 0, 0],   
        [0, 0, 0, 0],
        [0, 0, 0, 0]
    ]

    for i in range(4):
        pos = 0 #position to place the next non-zero number
        for j in range(4):
            if mat[i][j] != 0:
                new_mat[i][pos] = mat[i][j]
                pos += 1

    return new_mat

def merge(mat):
    #helper function to merge the numbers that are the same and adjacent
    for i in range(4):
        for j in range(3):
            if mat[i][j] == mat[i][j + 1] and mat[i][j] != 0:
                mat[i][j] *= 2
                mat[i][j + 1] = 0

def reverse(mat):
    #helper function to reverse the rows of the matrix
    new_mat = []
    for i in range(4):
        new_mat.append(mat[i][::-1])  #append the reversed row to the new matrix
    return new_mat

def transpose(mat):
    #helper function to transpose the matrix (swap rows and columns)
    new_mat = [
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [0, 0, 0, 0]
    ]
    for i in range(4):
        for j in range(4):
            new_mat[i][j] = mat[j][i]  #swap the row and column indices
    return new_mat

def move_left(mat):
    #function to move the numbers to the left
    mat = shift(mat)  #first shift the numbers to the left
    merge(mat)        #then merge the numbers that are the same and adjacent
    mat = shift(mat)  #finally shift again to fill in any gaps created by merging
    return mat

def move_right(mat):
    #function to move the numbers to the right
    mat = reverse(mat)  #first reverse the rows of the matrix
    mat = move_left(mat)  #then move the numbers to the left (which is now effectively moving them to the right)
    mat = reverse(mat)  #finally reverse the rows again to restore the original order
    return mat

def move_up(mat):
    #function to move the numbers to the up
    mat = transpose(mat)  #first transpose the matrix
    mat = move_left(mat)  #then move the numbers to the left
    mat = transpose(mat)  #finally transpose the matrix again to restore the original order
    return mat

def move_down(mat):
    #function to move the numbers to the down
    mat = transpose(mat)  #first transpose the matrix
    mat = move_right(mat)  #then move the numbers to the right
    mat = transpose(mat)  #finally transpose the matrix again to restore the original order
    return mat

def check_game_over(mat):
    #function to check if the game is over (no more valid moves)
    for i in range(4):
        for j in range(4):
            if mat[i][j] == 0:  #if there is an empty cell, the game is not over
                return False
    
    for i in range(4):
        for j in range(3):
            if mat[i][j] == mat[i][j + 1]:  #if there are two adjacent cells with the same value, the game is not over
                return False
    
    for i in range(3):
        for j in range(4):
            if mat[i][j] == mat[i + 1][j]:  #if there are two adjacent cells with the same value, the game is not over
                return False
            
    return True  #if none of the above conditions are met, the game is over

def check_win(mat):
    #function to check if the player has won (if there is a tile with value 2048)
    for i in range(4):
        for j in range(4):
            if mat[i][j] == 2048:
                return True
    return False
