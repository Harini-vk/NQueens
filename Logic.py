# N Queens Game - ( A MINI PROJECT)


n = int(input("Preferred 4 or 8: "))

cols = set()
posDiag = set()
negDiag = set()

board = [["."]*n for i in range(n)]
place = []


def display_board(board):
    print("\n 0 1 2 3")
    for i in range(n):
        print(i, end = " ")
        for c in range(n):
            print(board[i][c],end = " ")
        print()
        
def is_safe(r,c):
    if c in cols:
        return False
    elif (r-c) in negDiag:
        return False
    elif (r+c) in posDiag:
        return False
    else:
        return True
        
def queen_placement(r,c):
    if not is_safe(r,c):
        return "\n Invalid Move"
        
    board[r][c] = "Q"
    cols.add(c)
    posDiag.add(r+c)
    negDiag.add(r-c)
    
    place.append((r,c))
    
    if len(place) == n:
        return "DONE!"
    return "Queen Placed"
    
def undo():
    if not place:
        return "\n Invalid Move"
        
    r,c = place.pop()
    board[r][c] = "."
    cols.remove(c)
    posdiag.remove(r+c)
    negDiag.remove(r-c)
    return "Undo operation completed!"
    
while len(place) < n:
    display_board(board)
    r = len(place)
    
    print("\n Current Row: ", r)
    print("1. Place Queen")
    print("2. undo")
    print("3. EXIT ")
    
    print("\n")
    ch = int(input("enter a choice: "))
    if ch == 1:
        c = int(input("Enter the Column (0-3): "))
        if c<0 or c>n:
            print("Invalid column")
            continue
        msg = queen_placement(r,c)
        print(msg)
        
    elif ch == 2:
        print(undo())
        
    elif ch == 3:
        print("THANK YOU!")
        break
    else:
        print("Invalid Choice")
        
else:
    display_board(board)
    print("YOU SOLVED IT !!!")