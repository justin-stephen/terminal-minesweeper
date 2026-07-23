#add a code that places bombs after a slection is made
import math
import random

dif = 1
inp = input("What difficulty do you want? (Easy, 8x8, 'E' - Medium, 12x12, 'M' - Hard, 20x20, 'H'): ")
temp1 = True
while(temp1):
    if(inp == "E" or inp == "e"):
        dif = 8
        temp1 = False
    elif(inp == "M" or inp == "m"):
        dif = 12
        temp1 = False
    elif(inp == "H" or inp == "h"):
        dif = 20
        temp1 = False
    else:
        inp = input("Enter a valid choice (E, M, or H): ")


board = [["-"] * dif for i in range(dif)]
bombBoard = [["-"] * dif for i in range(dif)]
gameOver = False

#for i in range(int((dif**2)/6)):
    #bombBoard[random.randint(0,(dif-1))][random.randint(0,(dif-1))] = "*"

def detectNumBomb(row, col):
    counter = 0
    top = 0 if (row == 0) else row-1
    bottom = dif if (row == (dif - 1)) else row+2
    left = 0 if (col == 0) else col-1
    right = dif if (col == (dif - 1)) else col+2
    for i in range(top, bottom):
        for j in range(left, right):
            if(bombBoard[i][j] == "*"):
                counter = counter + 1
    return(counter)

def printBoard(x):
    print("   ", end = "")
    for i in range(len(x)):
        if len(str(i+1))<2:
            print(i+1, end = " ")
        else:
            print(i+1, end = "")
    print()
    for i in range(len(x)):
        if len(str(i+1))<2:
            print(" ", end = "")
            print((i+1), end=" ")
        else:
            print(i+1, end = " ")
        for j in range(len(x[i])):
            print(x[i][j], end = " ")
        print()

def digSpot(row, col):
    board[row][col] = bombBoard[row][col]
    if(bombBoard[row][col] == 0):
        top = 0 if (row == 0) else row-1
        bottom = dif if (row == (dif - 1)) else row+2
        left = 0 if (col == 0) else col-1
        right = dif if (col == (dif - 1)) else col+2
        for i in range(top, bottom):
            for j in range(left, right):
                if(bombBoard[i][j] == 0 and board[i][j] == "-"):
                    board[i][j] = 0
                    digSpot(i,j)
                else:
                    board[i][j] = bombBoard[i][j]

def checkWin():
    for i in range(dif):
        for j in range(dif):
            if(board[i][j] == "-" or board[i][j] == "F"):
                if(not bombBoard[i][j] == "*"):
                    return False
    return True

#random mine placements
#def genBoard():
#compBoard = genBoard(board)
printBoard(board)
bombBoardMake = True 
while (not gameOver): 
    temp = False
    row = input("What row would you like to select? ")
    while(not temp):
        if(0<int(row)<(dif+1)):
            temp = True
        else:
            row = input("Enter a valid value (1-" + str(dif) + "): ")
    col = input("What column would you like to select? ")
    temp = False
    while(not temp):
        if(0<int(col)<(dif+1)):
            temp = True
        else:
            col = input("Enter a valid value (1-" + str(dif) + "): ")
    dig = input("Would you like to dig ('D') this spot or flag this spot ('F')? ")
    temp = False
    while(not temp):
        if(dig == 'D' or dig == 'd'):
            if(bombBoardMake):
                counter = int((dif**2)/7)
                while(counter > 0):
                    row1 = random.randint(0,(dif-1))
                    col1 = random.randint(0,(dif-1))
                    if(int(math.sqrt((int(row)-row1)**2 + (int(col)-col1)**2)) > (int(dif/(random.randint(4,6))) if not dif == 8 else 2)):
                        bombBoard[row1][col1] = "*"
                        counter = counter - 1
                bombBoardMake = False
                #bombBoard visual
                for i in range(dif):
                    for j in range(dif):
                        if(not(bombBoard[i][j] == "*")):
                            bombBoard[i][j] = detectNumBomb(i, j)
                            
            if(bombBoard[int(row) - 1][int(col) - 1] == "*"):
                printBoard(bombBoard)
                print("You lost!")
                gameOver = True
            digSpot(int(row) - 1, int(col) - 1)
            temp = True
        elif(dig == 'F' or dig == 'f'):
            if(board[int(row) - 1][int(col) - 1] == "-"):
                board[int(row) - 1][int(col) - 1] = "F"
            else:
                board[int(row) - 1][int(col) - 1] = "-"
            temp = True
        else:
            dig = input("Enter a valid action (Dig or Flag): ")
    if(gameOver):
        break
    printBoard(board)
    if(checkWin()):
        print("You win!!!")
        print("Full bomb board:")
        printBoard(bombBoard)
        gameOver = True