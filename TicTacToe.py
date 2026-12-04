#Learning to make TictacToe , Inspire from a student Code in TBL
print("""
■■■■■ ■■■■■ ■■■■■      ■■■■■ ■■■■■ ■■■■■     ■■■■■ ■■■■■ ■■■■■
  ■     ■   ■            ■   ■   ■ ■           ■   ■   ■ ■
  ■     ■   ■     ■■■■   ■   ■■■■■ ■    ■■■■   ■   ■   ■ ■■■■
  ■     ■   ■            ■   ■   ■ ■           ■   ■   ■ ■
  ■   ■■■■■ ■■■■■        ■   ■   ■ ■■■■■       ■   ■■■■■ ■■■■■
  """)
print('''Instructions:
        1>Player 1 use X and Player 2 will use O
        2>Game stop as you put anything else than int:D
        3>you cant put on same box 
        4>use some common sense dude you know how to play
        -----Game Preview-----
              0 | 1 | 2
              --+---+--
              3 | 4 | 5
              --+---+--
              6 | 7 | 8
        ''')
start=int(input("Press 1 to start and 0 to end: "))
if start==1:
    print("Starting...")
else:
    print("Still Starting...")
#declaring boxes and game preview
box=[" "]*9
win=0
game="G"
def tictactoe():
    print(box[0],"|",box[1],"|",box[2])
    print("--+---+--")
    print(box[3],"|",box[4],"|",box[5])
    print("--+---+--")
    print(box[6],"|",box[7],"|",box[8])
#I was writing code but now seeing calling same if-else again again i decide to use function again for checking one for player
def player(): 
    choice=int(input("Player1:enter no from 0 to 8:"))
    if choice<9 and choice>=0:
        if box[choice]==" ":
            box[choice]="X"
        else:
            print("Box is already occupied")
    else:
        print("Invalid number Reenter no")
        player()
def comp(): 
    choice=int(input("Player2:enter no from 0 to 9:"))
    if -1<choice<9:
        if box[choice]==" ":
            box[choice]="O"
        else:
            print("Box is already occupied")
    else:
        print("Invalid number Reenter no")
        player()
def check_1():
    if (box[0]==box[1]==box[2]=="X" or box[3]==box[4]==box[5]=="X" or box[6]==box[7]==box[8]=="X" or
        box[0]==box[3]==box[6]=="X" or box[1]==box[4]==box[7]=="X" or box[2]==box[5]==box[8]=="X" or
        box[0]==box[4]==box[8]=="X" or box[6]==box[4]==box[2]=="X"):
        global game
        global win 
        game="W" 
        win=1
def check_2():
    if (box[0]==box[1]==box[2]=="O" or box[3]==box[4]==box[5]=="O" or box[6]==box[7]==box[8]=="O" or
        box[0]==box[3]==box[6]=="O" or box[1]==box[4]==box[7]=="O" or box[2]==box[5]==box[8]=="O" or
        box[0]==box[4]==box[8]=="O" or box[6]==box[4]==box[2]=="O"):
        global game
        global win 
        game="W" 
        win=2
#for turns:)
for turn in range(1,10):
    if game=="G":
        if turn%2==0:
            comp()
            print("Latest Preview Of Tic-Tac-Toe after turn:", turn)
            tictactoe()
            check_2()
        else:
            player()
            print("Latest Preview Of Tic-Tac-Toe after turn:", turn)
            tictactoe()
            check_1()
    elif game=="W":
        print(f"Player no.:{win} WIN the match")
        break
    else:
        print("IT's A Draw")
        break

    