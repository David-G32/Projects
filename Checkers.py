##
#####CURRENT ISSUE######
# players inputing their next move
###################
# game_state will be a tuple with the size of the board as one variable, and an array of the currently layout as the other
# one player will be 1s and the other 2s, with 0s filling out the remainder of the array
def main():
    size = 0
    while size < 8:
        size = int(input("give board size (8 or larger) "))
    layout = []
    for y in range(size):
        layout.append([])
        for x in range(size):
            if y < 3 and ((y % 2 == 0) == (x % 2 == 0)): layout[y].append(2)
            elif y > (size - 4) and ((y % 2 == 0) == (x % 2 == 0)): layout[y].append(1)
            else: layout[y].append(0)
    no_pieces_left = False
    board_Draw(layout)
    while not(no_pieces_left):
        next_piece = (-2,3)
        while len(possible_moves(layout[next_piece[1]][next_piece[0]], layout)) == 0: 
            next_piece = (int(input("select x coord of piece to move"))+1, int(input("select y coord of piece to move"))+1)
        while not(move in (possible_moves(layout[move[0][1]][move[0][0]], layout))):
            move = (next_piece,input("choose new position"))

def board_Draw(game_state):
    for size in range(len(game_state)):
        print("+", end=str(size+1))
    print("+")
    for y in game_state:
        for x in y:
            print("|", end="")
            match x:
                case(0):
                    print("_", end="")
                case(1):
                    print("R", end="")
                case(2):
                    print("B", end="")
            
        print("|")

def possible_moves(player, game_state):
    possibilities = []
    if player == 1:
        other_player = 2
    else:
        other_player = 1
    for y in game_state:
        for x in game_state:
            if x == player:
         #move
                if game_state[y-1][x-1] == 0:
                    possibilities.append(((x,y),(x-1,y-1)))
                if game_state[y+1][x-1] == 0:
                    possibilities.append(((x,y),(x+1,y-1)))
                if game_state[y+1][x+1] == 0:
                    possibilities.append(((x,y),(x+1,y+1)))
                if game_state[y+1][x-1] == 0:
                    possibilities.append(((x,y),(x-1,y+1)))
        #jump
                if (game_state[y-1][x-1] == other_player) and (game_state[y-2][x-2] == 0):
                    possibilities.append(((x,y),(x-2,y-2)))
                if (game_state[y+1][x-1] == other_player) and (game_state[y+2][x-2] == 0):
                    possibilities.append(((x,y),(x-2,y+2)))
                if (game_state[y+1][x+1] == other_player) and (game_state[y+2][x+2] == 0):
                    possibilities.append(((x,y),(x+2,y+2)))
                if (game_state[y-1][x+1] == other_player) and (game_state[y-2][x+2] == 0):
                    possibilities.append(((x,y),(x+2,y-2)))
    return possibilities

def execute_move(game_state, move):
    new_state = game_state[:]
    if abs(move[1][0] - move[0][0]) == 2:
        if (move[1][0] - move[0][0]) < 0:
            if (move[1][1] - move[0][1]) < 0:
                new_state[move[1][0]+1][move[1][1]+1] = 0
            else: 
                new_state[move[1][0]+1][move[1][1]-1] = 0
        else:
            if (move[1][1] - move[0][1]) < 0:
                new_state[move[1][0]-1][move[1][1]+1] = 0
            else:
                new_state[move[1][0]-1][move[1][1]-1] = 0
    new_state[move[0][0]][move[0][1]] = 0
    new_state[move[1][0]][move[1][1]] = game_state[move[0][0]][move[0][1]]
    return new_state