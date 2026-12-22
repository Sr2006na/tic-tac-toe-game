import random

board=['0','1','2',
      '3','4','5',
      '6','7','8']

symbol ={ 'player':'O' , 'computer':'X' }


def display_board():
    print ('-------------')
    print ('| ' + board[0] + ' | ' + board[1]+ ' | ' +board[2] +' |' )
    print ('-------------')
    print ('| '+ board[3] + ' | ' + board[4]+ ' | ' +board[5] +' |')
    print ('-------------')
    print ('| '+ board[6] + ' | ' + board[7]+ ' | ' +board[8] +' |')
    print ('-------------')


def computer_turn():
    while True:
        position = random.randint(0, 8)
        if board[position] not in ["X", "O"]:
            board[position] = symbol["computer"]
            display_board()   
            break

            
def player_turn():
    try:
        position=int(input(" -> Choose Spot (0-8): "))
        if board[position] not in ["X", "O"]:
            board[position] = symbol["player"]
            display_board()
        else:
            print(" -> position is already occupied!")
            player_turn()
    except (ValueError,IndexError):
        print(" -> Please enter a number between 0 and 8.")
        player_turn()



    
def win_check():
    if board[0]==board[1]==board[2]:
        return True
    if board[3]==board[4]==board[5]:
        return True
    if board[6]==board[7]==board[8]:
        return True
    if board[0]==board[3]==board[6]:
        return True
    if board[1]==board[4]==board[7]:
        return True
    if board[2]==board[5]==board[8]:
        return True
    if board[0]==board[4]==board[8]:
        return True
    if board[2]==board[4]==board[6]:
        return True
    
    return False


def draw_check():
    for position in range(9):
        if board[position]not in["X", "O"]:
            return False
    return True
    
def welcome():
    print("==========================")
    print("        TIC TAC TOE ")
    print("==========================")
    print("Player   :O")
    print("Computer :X")
    print("==========================")

    
welcome()    
display_board()
while True:
    
    print("==========================")
    print("      Computer Turn(X)")
    print("==========================")
    computer_turn()
    if win_check():
        print("====Computer Win====")
        break
    if draw_check():
        print("====Match Draw====")
        break     
    
    
    print("==========================")
    print("       Player Turn(O)")
    print("==========================")
    player_turn()
    if win_check():
        print("====Player Win====")
        break
    
    if draw_check():
        print("====Match Draw====")
        break    
        
        
    